from django.db import models

from property_module.models import PropertyType


class ServiceFeature(models.Model):
    feature = models.CharField(max_length=200 , verbose_name='ویژگی')

    def __str__(self):
        return self.feature

    class Meta:
        verbose_name = 'ویژگی خدمات'
        verbose_name_plural = ' ویژگی های خدمات '


class Service(models.Model):
    title = models.CharField(max_length=200,verbose_name='عنوان')
    short_description = models.TextField(verbose_name='توضیحات کوتاه')
    service_feature = models.ManyToManyField(ServiceFeature,verbose_name='ویژگی های خدمات',related_name='service_feature')
    image = models.ImageField(upload_to='services/',verbose_name='تصویر')
    title_button = models.CharField(max_length=200,verbose_name='عنوان دکمه')
    url_button = models.URLField(verbose_name='لینک دکمه')
    #url_title = models.CharField(max_length=200,verbose_name='عنوان لینک')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'خدمت'
        verbose_name_plural = 'خدمات'

class ContactFormServices(models.Model):
    name = models.CharField(max_length=100,verbose_name='نام و نام خانوادگی')
    email = models.EmailField(verbose_name='ایمیل')
    phone = models.CharField(max_length=20, verbose_name='تلفن')
    property_type = models.ForeignKey('property_module.PropertyType', verbose_name='نوع ملک', on_delete=models.SET_NULL, null=True, blank=True)
    address = models.CharField(max_length=100,verbose_name='آدرس')
    message = models.TextField(verbose_name='پیام')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='ایجاد شده در')

    def __str__(self):
        return self.name
    class Meta:
        verbose_name = 'فرم تماس با ما خدمات'
        verbose_name_plural = 'فرم های تماس با ما خدمات'