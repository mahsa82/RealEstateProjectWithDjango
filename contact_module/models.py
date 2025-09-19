from django.db import models

class ContactMessage(models.Model):
    name = models.CharField(max_length=100,verbose_name='نام و نام خانوادگی')
    email = models.EmailField(verbose_name='آدرس ایمیل')
    subject = models.CharField(max_length=100,verbose_name='موضوع')
    message = models.TextField(verbose_name='پیام')
    created_at = models.DateTimeField(auto_now_add=True,verbose_name='ایجاد شده در')
    is_read = models.BooleanField(default=False,verbose_name='خوانده شده')

    class Meta:
        verbose_name ='پیام مشتری'
        verbose_name_plural='پیام های مشتری'

    def __str__(self):
        return f'{self.name}-{self.subject}'
