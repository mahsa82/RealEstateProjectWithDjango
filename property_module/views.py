import logging
import random
from datetime import date, timedelta
import json
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from site_module.models import SiteSettings
from .forms import FormContactPropertyForm
from .models import Property, PropertyType, Availability, ViewingRequest
from django.urls import reverse

logger = logging.getLogger(__name__)

def property_list(request):
    properties = Property.objects.filter(is_sold=False)
    city = request.GET.get('city', '').strip()
    property_type = request.GET.get('type', '').strip()
    max_price = request.GET.get('max_price', '').strip()
    bedrooms = request.GET.get('bedrooms', '').strip()
    sort = request.GET.get('sort', '-price')

    logger.debug(f"Received parameters: city={city}, type={property_type}, max_price={max_price}, bedrooms={bedrooms}, sort={sort}")

    if city:
        properties = properties.filter(city__icontains=city)

    if property_type:
        properties = properties.filter(property_type__name=property_type)

    if max_price:
        try:
            price_limit = int(max_price)
            if price_limit == 500000000:
                properties = properties.filter(price__lte=price_limit)
            elif price_limit == 1000000000:
                properties = properties.filter(price__gte=500000000, price__lte=price_limit)
            elif price_limit == 1000000001:
                properties = properties.filter(price__gte=1000000000)
        except ValueError:
            logger.warning(f"Invalid max_price value: {max_price}")

    if bedrooms:
        try:
            bedrooms_num = int(bedrooms)
            if bedrooms_num == 4:
                properties = properties.filter(bedrooms__gte=bedrooms_num)
            else:
                properties = properties.filter(bedrooms=bedrooms_num)
        except ValueError:
            logger.warning(f"Invalid bedrooms value: {bedrooms}")

    paginator = Paginator(properties, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    property_types = PropertyType.objects.all()
    setting = SiteSettings.objects.filter(is_main_setting=True).first()  # افزودن تنظیمات سایت

    context = {
        'properties': page_obj,
        'property_types': property_types,
        'request': request,
        'number_of_properties': paginator.count,
        'site_setting': setting  # افزودن تنظیمات به context
    }

    return render(request, 'property_module/properties_list.html', context)


def property_detail(request, slug):
    property = get_object_or_404(Property, slug=slug)

    if request.method == 'POST':
        form = FormContactPropertyForm(request.POST)
        if form.is_valid():
            contact = form.save(commit=False)
            contact.property = property
            contact.save()
            setting = SiteSettings.objects.filter(is_main_setting=True).first()  # افزودن تنظیمات سایت
            context = {
                'property': property,
                'form': FormContactPropertyForm(),
                'success': True,
                'site_setting': setting  # افزودن تنظیمات به context
            }
            return render(request, 'property_module/property_detail.html', context)
    else:
        form = FormContactPropertyForm()

    similar_properties = Property.objects.filter(
        bedrooms=property.bedrooms,
        bathrooms=property.bathrooms,
        area__range=(property.area - 10, property.area + 10),
        city=property.city
    ).exclude(slug=property.slug)

    similar_properties = list(similar_properties)
    similar_properties = random.sample(similar_properties, min(2, len(similar_properties)))

    setting = SiteSettings.objects.filter(is_main_setting=True).first()  # افزودن تنظیمات سایت
    context = {
        'property': property,
        'form': form,
        'similar_properties': similar_properties,
        'site_setting': setting  # افزودن تنظیمات به context
    }
    return render(request, 'property_module/property_detail.html', context)


def rental_list(request):
    properties = Property.objects.filter(is_rental=True)

    city = request.GET.get('city', '')
    property_type = request.GET.get('type', '')
    min_price = request.GET.get('min_price', '')
    max_price = request.GET.get('max_price', '')
    bedrooms = request.GET.get('bedrooms', '')
    sort = request.GET.get('sort', '-price')

    if city:
        properties = properties.filter(city__icontains=city)
    if property_type:
        properties = properties.filter(property_type__name=property_type)
    if min_price:
        properties = properties.filter(price__gte=min_price)
    if max_price:
        properties = properties.filter(price__lte=max_price)
    if bedrooms:
        properties = properties.filter(bedrooms__gte=bedrooms)

    properties = properties.order_by(sort)

    paginator = Paginator(properties, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    setting = SiteSettings.objects.filter(is_main_setting=True).first()  # افزودن تنظیمات سایت
    context = {
        'properties': page_obj,
        'number_of_properties': properties.count(),
        'property_types': PropertyType.objects.all(),
        'site_setting': setting  # افزودن تنظیمات به context
    }
    return render(request, 'property_module/properties_list.html', context)

@login_required(login_url='login_page')
def schedule_viewing(request, slug):
    property_obj = get_object_or_404(Property, slug=slug)
    setting = SiteSettings.objects.filter(is_main_setting=True).first()

    # روزهای هفته
    day_offsets = {
        'شنبه': 0,
        'یکشنبه': 1,
        'دوشنبه': 2,
        'سه شنبه': 3,
        'چهارشنبه': 4,
        'پنجشنبه': 5,
        'جمعه': 6,
    }

    today = date.today()
    available_slots = Availability.objects.filter(
        is_available=True,
        agent=property_obj.agent
    ).order_by('week_start', 'day', 'time_slot')

    days_times = {}
    for slot in available_slots:
        offset = day_offsets.get(slot.day, 0)
        slot_date = slot.week_start + timedelta(days=offset)
        if slot_date < today:
            continue
        date_str = slot_date.strftime('%Y-%m-%d')
        if date_str not in days_times:
            days_times[date_str] = {
                'day_name': slot.day,
                'week_start': slot.week_start.strftime('%Y-%m-%d'),
                'times': []
            }
        days_times[date_str]['times'].append({
            'id': slot.id,
            'time_slot': slot.time_slot
        })

    days_times = {k: v for k, v in days_times.items() if v['times']}
    sorted_days = sorted(days_times.keys())

    logger.debug(f"days_times: {days_times}")
    logger.debug(f"sorted_days: {sorted_days}")

    if request.method == 'POST':
        selected_date_str = request.POST.get('selected_day')
        selected_time = request.POST.get('selected_time')

        if selected_date_str and selected_time and selected_date_str in days_times:
            day_info = days_times[selected_date_str]
            matching_slot = next((t for t in day_info['times'] if t['time_slot'] == selected_time), None)
            if matching_slot:
                try:
                    availability = Availability.objects.get(
                        id=matching_slot['id'],
                        agent=property_obj.agent
                    )
                    if not availability.is_available:
                        messages.error(request, 'این زمان قبلاً رزرو شده است.')
                        return redirect('property_module:schedule_viewing', slug=slug)

                    ViewingRequest.objects.create(
                        availability=availability,
                        user=request.user,
                        property=property_obj
                    )
                    availability.is_available = False
                    availability.save()
                    messages.success(request, 'درخواست بازدید با موفقیت ثبت شد.')
                    return redirect('property_module:property_detail', slug=slug)
                except Availability.DoesNotExist:
                    messages.error(request, 'زمان انتخاب‌شده معتبر نیست.')
            else:
                messages.error(request, 'زمان انتخاب‌شده معتبر نیست.')
        else:
            messages.error(request, 'لطفاً روز و زمان معتبر انتخاب کنید.')

    context = {
        'property': property_obj,
        'days_times_json': json.dumps(days_times, ensure_ascii=False),
        'days_times': days_times,
        'sorted_days': sorted_days,
        'site_setting': setting,
    }
    return render(request, 'property_module/schedule_viewing.html', context)