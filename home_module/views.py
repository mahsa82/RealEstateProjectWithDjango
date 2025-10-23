import random
from django.shortcuts import render
from django.views.generic import TemplateView
from agent_module.models import Agent
from blog_module.models import Blog, BlogComment
from property_module.models import PropertyType, Property, PropertyStatus
from service_module.models import Service
from site_module.models import SiteSettings, FooterLinkBox


def error_404_view(request, exception):
    return render(request,'home_module/404.html')

def home(request):
    property_types = PropertyType.objects.all()
    numbers_of_properties = Property.objects.filter(is_sold=False).count()
    numbers_of_solds = Property.objects.filter(is_sold=True).count()
    numbers_of_agents = Agent.objects.count()
    total_properties = Property.objects.count()
    successful_properties = Property.objects.filter(is_sold=True).count()
    success_rate = (successful_properties / total_properties * 100) if total_properties > 0 else 0
    success_rate = round(success_rate, 1)
    special_property = Property.objects.filter(special_property=True).order_by('-created_at').first()
    new_property = Property.objects.all().order_by('-created_at')[:2]
    queryset = (Property.objects.filter(special_property=False).exclude(id__in=new_property.values_list('id', flat=True)).prefetch_related("status"))
    random_properties = (queryset.exclude(featured_image='')  .order_by('?')[:2])
    non_special_blogs = Blog.objects.filter(is_special=False)
    random_blogs = random.sample(list(non_special_blogs), min(4, non_special_blogs.count()))

    random_images = []
    if special_property:
        images = list(special_property.images.all())
        if len(images) >= 2:
            random_images = random.sample(images, 2)
        elif images:
            random_images = [images[0]]

    about_us = SiteSettings.objects.filter(is_main_setting=True).first()
    total_comments = BlogComment.objects.count()
    customer_satisfaction = BlogComment.objects.filter(is_satisfied=True).count()
    satisfied = (customer_satisfaction / total_comments * 100) if total_comments > 0 else 0
    services = Service.objects.all()
    agents = Agent.objects.all()[:4]
    special_blogs = Blog.objects.filter(is_special=True , is_active=True).order_by('-create_date')[:2]
    satisfied_comments = BlogComment.objects.filter(is_satisfied=True).order_by('-create_date')[:4]

    context = {
        'property_types': property_types,
        'numbers_of_properties': numbers_of_properties,
        'numbers_of_solds': numbers_of_solds,
        'numbers_of_agents': numbers_of_agents,
        'success_rate': success_rate,
        'special_property': special_property,
        'random_images': random_images,
        'about_us': about_us,
        'successful_properties': successful_properties,
        'satisfied': satisfied,
        'services': services,
        'agents': agents,
        'new_property': new_property,
        'random_properties': random_properties,
        'special_blogs': special_blogs,
        'random_blogs': random_blogs,
        'satisfied_comments': satisfied_comments,
    }
    return render(request,'home_module/index_page.html',context)

def site_header_component(request):
    setting: SiteSettings = SiteSettings.objects.filter(is_main_setting=True).first()
    context = {'site_setting': setting,
               }
    return render(request, 'shared/site_header_component.html',context)
def site_footer_component(request):
    setting: SiteSettings = SiteSettings.objects.filter(is_main_setting=True).first()
    footer_link_box =FooterLinkBox.objects.all()
    for item in footer_link_box:
        item.footerlink_set.all()
    context = {'site_setting': setting,
               'footer_link_box': footer_link_box,
               }
    return render(request, 'shared/site_footer_component.html',context)

class AboutView(TemplateView):
    template_name = 'home_module/about_page.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        setting: SiteSettings = SiteSettings.objects.filter(is_main_setting=True).first()
        context['site_setting'] = setting
        context['comment'] = BlogComment.objects.filter(is_satisfied=True).order_by('-create_date').first()
        senior_agent = Agent.objects.filter(is_senior_agent=True).first()
        context['senior_agent'] = senior_agent
        context['numbers_of_solds'] = Property.objects.filter(is_sold=True).count()
        total_comments = BlogComment.objects.count()
        customer_satisfaction = BlogComment.objects.filter(is_satisfied=True).count()
        satisfied = (customer_satisfaction / total_comments * 100) if total_comments > 0 else 0
        context['satisfied'] = satisfied
        return context
