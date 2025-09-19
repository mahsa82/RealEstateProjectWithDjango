from django.http import Http404, HttpRequest
from django.shortcuts import render, redirect
from django.urls import reverse
from django.utils.crypto import get_random_string
from django.views.generic import View
from account_module.forms import RegisterForm ,LoginForm,ForgetPasswordForm ,ResetPasswordForm
from account_module.models import User
from django.contrib.auth import login,logout
from site_module.models import SiteSettings
from utils.email_service import send_email
from django.views.generic.base import TemplateResponseMixin


class BaseView(View, TemplateResponseMixin):
    def get_context_data(self, **kwargs):
        context = kwargs
        setting = SiteSettings.objects.filter(is_main_setting=True).first()
        context['site_setting'] = setting
        return context


class RegisterView(BaseView):

    def get(self, request):
        register_form = RegisterForm()
        context = self.get_context_data(register_form=register_form)
        return render(request, 'account_module/register.html', context)

    def post(self, request):
        register_form = RegisterForm(request.POST)
        if register_form.is_valid():
            user_email = register_form.cleaned_data['email']
            user_password = register_form.cleaned_data.get('password')
            user = User.objects.filter(email__iexact=user_email).exists()
            if user:
                register_form.add_error('email', 'ایمیل وارد شده تکراری است')
            else:
                new_user = User(
                    email=user_email,
                    mobile="",
                    avatar="",
                    email_is_active=get_random_string(72),
                    is_active=False,
                    username=user_email,
                )
                new_user.set_password(user_password)
                new_user.save()
                send_email('فعالسازی حساب کاربری', new_user.email, {'user': new_user}, 'emails/activate_account.html')
                return redirect('login_page')
        context = {
            'register_form': register_form
        }
        return render(request, 'account_module/register.html', context)

class ActiveAccountView(BaseView):
    def get(self, request, email_is_active):
        user: User = User.objects.filter(email_is_active__iexact= email_is_active).first()
        if user is not None:
            if not user.is_active:
                user.is_active=True
                user.email_is_active=get_random_string(72)
                user.save()
                return redirect(reverse('login_page'))
            else:
                pass
        raise Http404()
    def post(self, request):
        pass

class LoginView(BaseView):
    def get(self, request):
        login_form =LoginForm()
        context = self.get_context_data(login_form=login_form)
        return render(request, 'account_module/login.html', context)

    def post(self, request: HttpRequest):
        login_form = LoginForm(request.POST)
        if login_form.is_valid():
            user_email = login_form.cleaned_data['email']
            user_password = login_form.cleaned_data['password']
            user: User = User.objects.filter(email__iexact=user_email).first()
            if user is not None:
                if not user.is_active:
                    login_form.add_error('email', 'حساب کاربری شما فعال نیست!')
                else:
                    if user.check_password(user_password):
                        login(request, user)
                        return redirect(reverse('index_page'))
                    else:
                        login_form.add_error('password', 'کلمه عبور شما نادرست است!')
            else:
                login_form.add_error('email', 'کاربری با مشخصات وارد شده یافت نشد!')

        # اگر فرم نامعتبر بود یا خطا داشت، دوباره فرم را با خطاها نمایش بده
        context = {
            'login_form': login_form
        }
        return render(request, 'account_module/login.html', context)


class LogoutView(BaseView):
    def get(self, request):
        logout(request)
        return redirect(reverse('login_page'))
    def post(self, request):
        pass

class ForgetPasswordView(BaseView):
    def get(self, request:HttpRequest):
        forget_pass_form = ForgetPasswordForm()
        context = self.get_context_data(forget_pass_form=forget_pass_form)
        return render(request,'account_module/forget_password.html',context)

    def post(self, request):
        forget_form = ForgetPasswordForm(request.POST)
        if forget_form.is_valid():
            user: User = User.objects.filter(email__iexact=forget_form.cleaned_data['email']).first()
        if user is not None:
            send_email('بازیابی رمز عبور', user.email, {'user': user}, 'emails/forget_password.html')
            return redirect(reverse('index_page'))

class ResetPasswordView(BaseView):
    def get(self, request:HttpRequest,active_code):
        user: User = User.objects.filter(email_is_active__iexact=active_code).first()
        if  user is None:
            return redirect(reverse('login_page'))
        reset_pass_form = ResetPasswordForm()
        context = self.get_context_data(reset_pass_form=reset_pass_form, user=user)
        return  render(request,'account_module/reset_password.html',context)

    def post(self, request: HttpRequest, active_code):
        reset_pass_form = ResetPasswordForm(request.POST)
        user: User = User.objects.filter(email_is_active__iexact=active_code).first()

        if user is None:
            return redirect(reverse('login_page'))

        if reset_pass_form.is_valid():
            user_new_pass = reset_pass_form.cleaned_data['password']
            user.set_password(user_new_pass)
            user.email_is_active = get_random_string(72)  # جلوگیری از استفاده مجدد
            user.is_active = True
            user.save()
            return redirect(reverse('login_page'))

        context = {
            'reset_pass_form': reset_pass_form,
            'user': user,
        }
        return render(request, 'account_module/reset_password.html', context)

