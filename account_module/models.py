from django.contrib.auth.models import AbstractUser
from django.db import models

class User (AbstractUser):
    mobile = models.CharField(max_length=11,null=True,verbose_name='شماره همراه')
    email_is_active = models.CharField(max_length=100,verbose_name='کد فعالسازی ایمیل')
    avatar = models.ImageField(upload_to='users_images/' , null=True , blank=True ,verbose_name='تصویر آواتار')
    about_user = models.TextField(null=True,blank=True,verbose_name='درباره کاربر')
    address = models.TextField(null=True,blank=True,verbose_name='آدرس')

    class Meta:
        verbose_name = 'کاربر'
        verbose_name_plural = 'کاربران'

    def __str__(self):
        return self.get_full_name()


