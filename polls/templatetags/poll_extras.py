from django import template
from jalali_date import date2jalali, datetime2jalali

register = template.Library()

MONTH_NAMES = {
    1: 'فروردین',
    2: 'اردیبهشت',
    3: 'خرداد',
    4: 'تیر',
    5: 'مرداد',
    6: 'شهریور',
    7: 'مهر',
    8: 'آبان',
    9: 'آذر',
    10: 'دی',
    11: 'بهمن',
    12: 'اسفند',
}

@register.filter(name='show_my_jalali_date')
def show_my_jalali_date(value):
    if value is None:
        return "-"
    jalali_date = date2jalali(value)
    day = jalali_date.day
    month = MONTH_NAMES.get(jalali_date.month)
    year = jalali_date.year
    return f"{day} {month} {year}"

@register.filter(name='show_jalali_date')
def show_jalali_date(value):
    if value is None:
        return "-"
    return date2jalali(value).strftime('%Y/%m/%d')

@register.filter(name='show_jalali_date_time')
def show_jalali_date_time(value):
    if value is None:
        return "-"
    return datetime2jalali(value).strftime('%Y/%m/%d %H:%M')

@register.filter(name='lookup')
def lookup(dictionary, key):
    return dictionary.get(key)

@register.filter(name='three_digits_currency')
def three_digits_currency(value):
    try:
        value = int(float(value))
    except (ValueError, TypeError):
        return value
    return '{:,}'.format(value) + ' تومان'