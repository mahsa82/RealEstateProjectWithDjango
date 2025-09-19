from django.db import models
from django.utils.text import slugify


class Specialization(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        verbose_name = 'عنوان تخصص'
        verbose_name_plural = 'عناوین تخصص ها'

    def __str__(self):
        return self.name

class Feature(models.Model):
    title = models.CharField(verbose_name='عنوان ویژگی',max_length=100)

    class Meta:
        verbose_name='ویژگی'
        verbose_name_plural = 'ویژگی ها'

    def __str__(self):
        return self.title

class Achievement(models.Model):
    title = models.CharField(max_length=200,verbose_name='عنوان دستاوردها')
    class Meta:
        verbose_name='دستاورد'
        verbose_name_plural = 'دستاورد ها'

    def __str__(self):
        return self.title

class Agent(models.Model):
    name = models.CharField(max_length=100, verbose_name='نام و نام خانوادگی')
    title = models.CharField(max_length=100, verbose_name='عنوان')
    tagline = models.CharField(max_length=200, blank=True, verbose_name='شعار')
    phone = models.CharField(max_length=20, default='000-000-0000', verbose_name='تلفن')
    email = models.EmailField(verbose_name='ایمیل',default='example@example.com')
    location = models.CharField(max_length=300, default='مکان پیش‌فرض',verbose_name='آدرس')
    bio = models.TextField(verbose_name='بیوگرافی')
    slug = models.SlugField(verbose_name='شناسه یکتا', max_length=250, unique=True, allow_unicode=True,blank=True)
    specialization = models.ManyToManyField(Specialization,verbose_name='تخصص ها',blank=True)
    whatsapp = models.URLField(verbose_name='واتساپ',blank=True)
    instagram = models.URLField(verbose_name='اینستاگرام', blank=True)
    facebook = models.URLField(verbose_name='فیسبوک', blank=True)
    linkedin = models.URLField(verbose_name='لینکدین', blank=True)
    approaches = models.TextField(blank=True, verbose_name='رویکرد')
    achievements = models.ManyToManyField(Achievement,verbose_name='دستاوردها',blank=True)
    feature = models.ForeignKey(Feature,verbose_name='ویژگی ها',blank=True,null=True,on_delete=models.CASCADE)
    image = models.ImageField(verbose_name='تصویر',upload_to='agents/',blank=True,null=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='ایجاد شده در')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='به روز شده در')
    has_crs = models.BooleanField(default=False, verbose_name="مدرک املاکی")
    has_gri = models.CharField(max_length=200, verbose_name="فارغ‌التحصیل")
    has_cert = models.CharField(max_length=200, verbose_name="متخصص")
    is_senior_agent = models.BooleanField(default=False,verbose_name='مشاور املاک ارشد')
    class Meta:
        verbose_name = "مشاور"
        verbose_name_plural = "مشاوران"

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title, allow_unicode=True)
            slug = base_slug
            counter = 1
            while Agent.objects.filter(slug=slug).exclude(id=self.id).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        self.clean()
        super().save(*args, **kwargs)

class ContactMessage(models.Model):
    agent = models.ForeignKey(Agent, on_delete=models.CASCADE, verbose_name='مشاور')
    name = models.CharField(max_length=100, verbose_name='نام و نام خانوادگی')
    email = models.EmailField(verbose_name='ایمیل')
    phone = models.CharField(max_length=20, blank=True, verbose_name='تلفن')
    service = models.CharField(max_length=200, verbose_name='نوع خدمات')
    message = models.TextField(verbose_name='پیام')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='ایجاد شده در')

    class Meta:
        verbose_name = "پیام مشتری"
        verbose_name_plural = "پیام های مشتریان"

    def __str__(self):
        return f"Message from {self.name} to {self.agent.name}"
