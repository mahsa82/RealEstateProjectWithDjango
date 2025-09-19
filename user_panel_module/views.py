from django.contrib.auth import logout
from django.http import HttpRequest
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.views import View
from django.views.generic import TemplateView
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from account_module.models import User
from user_panel_module.forms import EditProfileForm, ChangePasswordForm
from property_module.models import Property, FavoriteProperty

class Userpaneldashboardpage(TemplateView):
    template_name = 'user_panel_module/user_panel_dashboard_page.html'

def user_panel_menu_component(request: HttpRequest):
    return render(request, 'user_panel_module/components/user_panel_menu_componenets.html')

class Edituserprofilepage(View):
    def get(self, request: HttpRequest):
        current_user = User.objects.filter(id=request.user.id).first()
        edit_form = EditProfileForm(instance=current_user)
        context = {
            'form': edit_form,
            'current_user': current_user,
        }
        return render(request, 'user_panel_module/edit_profile_page.html', context)

    def post(self, request: HttpRequest):
        current_user = User.objects.filter(id=request.user.id).first()
        edit_form = EditProfileForm(request.POST, request.FILES, instance=current_user)
        if edit_form.is_valid():
            edit_form.save(commit=True)
        context = {
            'form': edit_form,
            'current_user': current_user,
        }
        return render(request, 'user_panel_module/edit_profile_page.html', context)

class ChangePasswordPage(View):
    def get(self, request: HttpRequest):
        context = {
            'form': ChangePasswordForm(),
        }
        return render(request, 'user_panel_module/change_password_page.html', context)

    def post(self, request: HttpRequest):
        form = ChangePasswordForm(request.POST)
        if form.is_valid():
            current_user = User.objects.filter(id=request.user.id).first()
            if current_user.check_password(form.cleaned_data['current_password']):
                current_user.set_password(form.cleaned_data['new_password'])
                current_user.save()
                logout(request)
                return redirect(reverse('login_page'))
            else:
                form.add_error('new_password', 'کلمه عبور شما اشتباه است')
        context = {
            'form': form,
        }
        return render(request, 'user_panel_module/change_password_page.html', context)

@login_required
def toggle_favorite_property(request: HttpRequest, slug):
    if request.method == 'POST':
        property_obj = get_object_or_404(Property, slug=slug)
        favorite, created = FavoriteProperty.objects.get_or_create(user=request.user, property=property_obj)

        if not created:
            favorite.delete()
            messages.success(request, 'ملک از علاقه‌مندی‌ها حذف شد.')
            return redirect(reverse('favorite_properties_page'))
        else:
            messages.success(request, 'ملک به علاقه‌مندی‌ها اضافه شد.')
            return redirect(reverse('property_module:property_detail', kwargs={'slug': slug}))

    messages.error(request, 'درخواست نامعتبر است.')
    return redirect(reverse('favorite_properties_page'))

class FavoritePropertiesPage(View):
    def get(self, request: HttpRequest):
        favorite_properties = FavoriteProperty.objects.filter(user=request.user).select_related('property')
        context = {
            'favorite_properties': favorite_properties,
        }
        return render(request, 'user_panel_module/favorite_properties_page.html', context)