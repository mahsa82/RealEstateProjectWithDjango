from django.db import models
from django.utils.text import slugify
from account_module.models import User
from agent_module.models import Agent
from ckeditor.fields import RichTextField

DAYS_OF_WEEK = [
    ('شنبه', 'شنبه'),
    ('یکشنبه', 'یکشنبه'),
    ('دوشنبه', 'دوشنبه'),
    ('سه شنبه', 'سه شنبه'),
    ('چهارشنبه', 'چهارشنبه'),
    ('پنجشنبه', 'پنجشنبه'),
    ('جمعه', 'جمعه'),
]

class PropertyType(models.Model):
    name = models.CharField(verbose_name='نام نوع ملک', max_length=100, unique=True)

    class Meta:
        verbose_name = 'نوع ملک'
        verbose_name_plural = 'انواع ملک'

    def __str__(self):
        return self.name


class PropertyStatus(models.Model):
    name = models.CharField(verbose_name='نام وضعیت', max_length=100, unique=True)

    class Meta:
        verbose_name = 'وضعیت ملک'
        verbose_name_plural = 'وضعیت‌های ملک'

    def __str__(self):
        return self.name


class Property(models.Model):
    title = models.CharField(verbose_name='عنوان', max_length=200)
    description = RichTextField(verbose_name='توضیحات', blank=True, null=True)
    short_description = models.TextField(null=True, blank=True, verbose_name='توضیحات کوتاه')
    slug = models.SlugField(max_length=200, unique=True, db_index=True, editable=False, verbose_name='شناسه یکتا')
    property_type = models.ForeignKey('property_module.PropertyType', on_delete=models.SET_NULL, null=True)
    status = models.ManyToManyField(PropertyStatus, blank=True, verbose_name='وضعیت')
    is_rental = models.BooleanField(verbose_name='اجاره‌ای', default=False)
    price = models.DecimalField(verbose_name='قیمت', max_digits=15, decimal_places=2)
    price_in_month = models.DecimalField(verbose_name='قیمت اجاره در ماه', max_digits=15, null=True, blank=True, decimal_places=2)
    monthly_cost = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True, verbose_name='هزینه ماهانه')
    discount_price = models.DecimalField(verbose_name='قیمت با تخفیف', max_digits=15, decimal_places=2, blank=True, null=True)
    parking_price = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True, verbose_name='هزینه پارکینگ')
    parking_number = models.PositiveIntegerField(verbose_name='تعداد پارکینگ', default=0)
    floor_number = models.PositiveIntegerField(verbose_name='تعداد طبقه', default=1)
    deposite = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True, verbose_name='بیعانه')
    address = models.CharField(verbose_name='آدرس', max_length=500)
    city = models.CharField(verbose_name='شهر', max_length=200)
    zip_code = models.CharField(verbose_name='کدپستی', max_length=20, blank=True)
    bedrooms = models.PositiveIntegerField(verbose_name='تعداد اتاق خواب', default=0)
    bathrooms = models.PositiveIntegerField(verbose_name='تعداد حمام', default=0)
    area = models.PositiveIntegerField(verbose_name='متراژ (متر مربع)', default=0)
    agent = models.ForeignKey(Agent, on_delete=models.CASCADE, verbose_name='مشاور')
    featured_image = models.ImageField(verbose_name='تصویر', upload_to='properties/', blank=True, null=True)
    map_embed_url = models.URLField(max_length=500, blank=True, verbose_name="لینک نقشه گوگل")
    special_property = models.BooleanField(default=False, verbose_name='ملک ویژه')
    is_sold = models.BooleanField(default=False, verbose_name='فروخته شده/اجاره شده')
    created_at = models.DateTimeField(verbose_name='ایجاد شده در', auto_now_add=True)
    updated_at = models.DateTimeField(verbose_name='به‌روزرسانی در', auto_now=True)

    def get_total_monthly_cost(self):
        return (self.price_in_month or 0) + (self.monthly_cost or 0) + (self.parking_price or 0)

    class Meta:
        verbose_name = 'ملک'
        verbose_name_plural = 'املاک'

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        self.slug = slugify(self.title, allow_unicode=True)
        super().save(*args, **kwargs)


class PropertyImage(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='images', verbose_name='ملک')
    image = models.ImageField(verbose_name='تصویر', upload_to='property_images/')
    caption = models.CharField(verbose_name='توضیح تصویر', max_length=200, blank=True)
    order = models.PositiveIntegerField(verbose_name='ترتیب نمایش', default=0)

    class Meta:
        verbose_name = 'تصویر ملک'
        verbose_name_plural = 'تصاویر ملک'
        ordering = ['order']

    def __str__(self):
        return f"تصویر برای {self.property.title}"


class FormContactProperty(models.Model):
    INTEREST_CHOICES = [
        ('SCHEDULE_VIEWING', 'برنامه‌ریزی بازدید'),
        ('MORE_INFO', 'دریافت اطلاعات بیشتر'),
        ('SUBMIT_APPLICATION', 'ارسال درخواست'),
    ]
    property = models.ForeignKey(Property, on_delete=models.CASCADE, verbose_name='ملک')
    name = models.CharField(max_length=100, verbose_name='نام کامل')
    email = models.EmailField(verbose_name='آدرس ایمیل')
    phone = models.CharField(max_length=20, verbose_name='شماره تلفن')
    interest = models.CharField(max_length=100, choices=INTEREST_CHOICES, verbose_name='علاقه‌مندی')
    text = models.TextField(null=True, blank=True, verbose_name='سوالات اضافی')
    is_read = models.BooleanField(verbose_name='خوانده شده', default=False)

    class Meta:
        verbose_name = 'فرم تماس با ما املاک'
        verbose_name_plural = 'فرم‌های تماس با ما املاک'

    def __str__(self):
        return self.name


class Availability(models.Model):
    week_start = models.DateField(verbose_name='تاریخ شروع هفته')
    day = models.CharField(max_length=20, choices=DAYS_OF_WEEK, verbose_name='روز هفته')
    time_slot = models.CharField(max_length=20, verbose_name='بازه زمانی')
    is_available = models.BooleanField(default=True)
    agent = models.ForeignKey(Agent, null=True ,on_delete=models.CASCADE, verbose_name='مشاور')

    class Meta:
        unique_together = ['week_start', 'day', 'time_slot', 'agent']
        verbose_name = "اضافه کردن زمان بازدید"
        verbose_name_plural = "اضافه کردن زمان های بازدید"


class ViewingRequest(models.Model):
    availability = models.OneToOneField(Availability, null=True,on_delete=models.CASCADE, verbose_name="تاریخ و زمان بازدید")
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="کاربر")
    property = models.ForeignKey(Property, on_delete=models.CASCADE, verbose_name="ملک")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ درخواست")

    def __str__(self):
        return f"درخواست بازدید برای {self.property.title} توسط {self.user.username}"

    class Meta:
        verbose_name = "درخواست بازدید"
        verbose_name_plural = "درخواست‌های بازدید"


class SavedProperty(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="کاربر")
    property = models.ForeignKey(Property, on_delete=models.CASCADE, verbose_name="ملک")
    saved_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ذخیره")

    class Meta:
        verbose_name = "ملک ذخیره‌شده"
        verbose_name_plural = "املاک ذخیره‌شده"
        unique_together = ('user', 'property')


class FavoriteProperty(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='کاربر')
    property = models.ForeignKey(Property, on_delete=models.CASCADE, verbose_name='ملک')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ افزودن')

    class Meta:
        unique_together = ('user', 'property')
        verbose_name = 'ملک مورد علاقه'
        verbose_name_plural = 'املاک مورد علاقه'

    def __str__(self):
        return f"{self.user.username} - {self.property.title}"
