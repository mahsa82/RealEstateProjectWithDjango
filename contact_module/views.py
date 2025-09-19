from django.contrib import messages
from django.views.generic.edit import FormView

from site_module.models import SiteSettings
from .forms import ContactUsModelForm

class ContactusView(FormView):
    template_name = 'contact_module/contact_page.html'
    form_class = ContactUsModelForm
    success_url = '/contact_us/'

    def form_valid(self, form):
        form.save()
        messages.success(self.request, 'پیام شما با موفقیت ارسال شد.')
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        setting: SiteSettings = SiteSettings.objects.filter(is_main_setting=True).first()
        context['site_setting'] = setting
        return context
