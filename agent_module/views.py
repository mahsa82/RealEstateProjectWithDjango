from django.core.paginator import Paginator
from django.shortcuts import render, get_object_or_404, redirect

from property_module.models import PropertyType, Property
from site_module.models import SiteSettings
from .models import Agent
from .forms import ContactMessageModelForm
from django.contrib import messages
from django.views import View
class AgentListView(View):
    def get_context_data(self, **kwargs):
        setting = SiteSettings.objects.filter(is_main_setting=True).first()
        context = kwargs
        context['site_setting'] = setting
        return context

    def get(self, request):
        agents = Agent.objects.all()
        context = self.get_context_data(agents=agents)
        return render(request, 'agent_module/agents_list.html', context)

class AgentProfileView(View):
    def get_context_data(self, **kwargs):
        setting = SiteSettings.objects.filter(is_main_setting=True).first()
        context = kwargs
        context['site_setting'] = setting
        return context

    def get(self, request, slug):
        agent = get_object_or_404(Agent, slug=slug)
        form = ContactMessageModelForm()
        context = self.get_context_data(agent=agent, form=form)
        return render(request, 'agent_module/agent_profile.html', context)

    def post(self, request, slug):
        agent = get_object_or_404(Agent, slug=slug)
        form = ContactMessageModelForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.agent = agent
            message.save()
            messages.success(request, 'پیام شما با موفقیت ارسال شد.')
            return redirect('agent_profile', slug=agent.slug)
        else:
            print("فرم نامعتبر بود:", form.errors)
        context = self.get_context_data(agent=agent, form=form)
        return render(request, 'agent_module/agent_profile.html', context)

def agent_property_list(request, slug):
    # دریافت مشاور با استفاده از slug
    agent = get_object_or_404(Agent, slug=slug)
    # فیلتر املاک مرتبط با مشاور
    properties = Property.objects.filter(agent=agent)

    # دریافت پارامترهای فیلتر از درخواست
    city = request.GET.get('city', '')
    property_type = request.GET.get('type', '')
    min_price = request.GET.get('min_price', '')
    max_price = request.GET.get('max_price', '')
    bedrooms = request.GET.get('bedrooms', '')
    sort = request.GET.get('sort', '-price')

    # اعمال فیلترها
    if city:
        properties = properties.filter(city__icontains=city)
    if property_type:
        properties = properties.filter(property_type__name=property_type)
    if min_price and min_price.isdigit():
        properties = properties.filter(price__gte=int(min_price))
    if max_price and max_price.isdigit():
        properties = properties.filter(price__lte=int(max_price))
    if bedrooms and bedrooms.isdigit():
        properties = properties.filter(bedrooms__gte=int(bedrooms))

    # مرتب‌سازی
    valid_sort_fields = ['price', '-price', 'created_at', '-created_at']
    if sort in valid_sort_fields:
        properties = properties.order_by(sort)
    else:
        properties = properties.order_by('-price')

    # صفحه‌بندی
    paginator = Paginator(properties, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # دریافت تنظیمات سایت
    setting = SiteSettings.objects.filter(is_main_setting=True).first()

    # ایجاد context
    context = {
        'agent': agent,
        'properties': page_obj,
        'number_of_properties': properties.count(),
        'property_types': PropertyType.objects.all(),
        'current_filters': {
            'city': city,
            'type': property_type,
            'min_price': min_price,
            'max_price': max_price,
            'bedrooms': bedrooms,
            'sort': sort,
        },
        'site_setting': setting  # افزودن تنظیمات سایت به context
    }
    return render(request, 'property_module/properties_list.html', context)