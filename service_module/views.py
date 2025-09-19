from django.shortcuts import render
from django.views.generic import ListView,DetailView
from .forms import ContactFormServicesModelForm
from service_module.models import Service
from site_module.models import SiteSettings


class ServiceListView(ListView):
    model = Service
    template_name = 'service_module/services_list.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        setting: SiteSettings = SiteSettings.objects.filter(is_main_setting=True).first()
        context['site_setting'] = setting
        return context

class ServiceDetailView(DetailView):
    model = Service
    template_name = 'service_module/service_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        setting: SiteSettings = SiteSettings.objects.filter(is_main_setting=True).first()
        context['site_setting'] = setting
        context['related_services'] = Service.objects.all()
        if 'form' not in context:
            context['form'] = ContactFormServicesModelForm()
        return context

    def post(self, request, *args, **kwargs):
        # 👈 شیء اصلی (service) رو ست می‌کنیم
        self.object = self.get_object()

        form = ContactFormServicesModelForm(request.POST)
        if form.is_valid():
            form.save()
            context = self.get_context_data()
            context['form'] = ContactFormServicesModelForm()
            context['message'] = 'فرم با موفقیت ارسال شد!'
            return render(request, self.template_name, context)
        else:
            context = self.get_context_data()
            context['form'] = form
            return render(request, self.template_name, context)
