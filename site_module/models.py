from django.db import models

class SiteSettings(models.Model):
    site_name = models.CharField(max_length=200,verbose_name='نام')
    site_url = models.URLField(max_length=200,verbose_name='دامنه')
    address = models.CharField(max_length=200, verbose_name='آدرس')
    phone = models.CharField(max_length=200, verbose_name='تلفن')
    email = models.CharField(max_length=200, verbose_name='ایمیل')
    copy_right = models.TextField(max_length=200, verbose_name='متن کپی رایت')
    footer_description = models.TextField(max_length=200, verbose_name='توضیحات فوتر')
    title_aboutus = models.TextField(max_length=200, verbose_name='عنوان درباره ما')
    description_aboutus = models.TextField(max_length=600, verbose_name='توضیحات درباره ما')
    short_description = models.TextField(max_length=600, null=True,blank=True,verbose_name='توضیحات کوتاه درباره ما')
    years_experiences = models.PositiveIntegerField(verbose_name='تعداد سال های تجربه',default=15)
    prices = models.PositiveIntegerField(default=8,verbose_name='تعداد جوایز')
    whatsapp = models.URLField(verbose_name='واتساپ', blank=True)
    instagram = models.URLField(verbose_name='اینستاگرام', blank=True)
    facebook = models.URLField(verbose_name='فیسبوک', blank=True)
    linkedin = models.URLField(verbose_name='لینکدین', blank=True)
    image_inside = models.ImageField(upload_to='estate/',verbose_name='تصویر املاکی از درون', blank=True)
    image_outside = models.ImageField(upload_to='estate/',verbose_name='تصویر املاکی از بیرون', blank=True)
    is_main_setting = models.BooleanField(default=False, verbose_name='تنظیمات اصلی سایت')

    class Meta:
        verbose_name ='تنظیمات سایت'
        verbose_name_plural='تنظیمات'

    def __str__(self):
        return self.site_name
class FooterLinkBox (models.Model):
    title = models.CharField(max_length=200,verbose_name='عنوان')
    class Meta:
        verbose_name ='دسته بند لینک های فوتر'
        verbose_name_plural='دسته بندی ها لینک های فوتر'
    def __str__(self):
        return self.title

class FooterLink(models.Model):
    title = models.CharField(max_length=200,verbose_name='عنوان')
    url = models.URLField(max_length=200, verbose_name='لینک')
    footer_linkbox = models.ForeignKey(to=FooterLinkBox,on_delete=models.CASCADE,verbose_name='دسته بندی')
    class Meta:
        verbose_name ='لینک فوتر'
        verbose_name_plural='لینک های فوتر'

    def __str__(self):
        return self.title

