from django.db import models
from django.utils.text import slugify
from account_module.models import User
from agent_module.models import Agent


class BlogCategory(models.Model):
    title = models.CharField(max_length=200,verbose_name='عنوان دسته بندی')
    slug = models.SlugField(max_length=200, unique=True, editable=False, verbose_name='شناسه یکتا')
    is_active = models.BooleanField(default=False,verbose_name='فعال/غیرفعال')

    def save(self, *args, **kwargs):
        self.slug = slugify(self.title, allow_unicode=True)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name='دسته بندی مقالات'
        verbose_name_plural ='دسته بندی های مقالات'

class Blog(models.Model):
    title = models.CharField(max_length=300,verbose_name='عنوان مقاله')
    slug = models.SlugField(max_length=200, unique=True, db_index=True , editable=False, verbose_name='شناسه یکتا')
    image = models.ImageField(upload_to='blog/',verbose_name='تصویر مقاله')
    short_description = models.TextField(verbose_name='توضیحات کوتاه')
    content = models.TextField(null=True,blank=True,verbose_name='محتوای وبلاگ')
    read_time = models.IntegerField(default=5,verbose_name='زمان مطالعه (دقیقه)')
    is_active = models.BooleanField(default=True,verbose_name='فعال/غیرفعال')
    selected_categories = models.ManyToManyField(BlogCategory,verbose_name='دسته بندی ها')
    author = models.ForeignKey(Agent,on_delete=models.CASCADE,null=True,verbose_name='نویسنده')
    is_special = models.BooleanField(default=False,verbose_name='مقاله ویژه')
    create_date = models.DateTimeField(auto_now_add=True,editable=False,verbose_name='تاریخ ایجاد')

    def save(self, *args, **kwargs):
        self.slug = slugify(self.title, allow_unicode=True)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
    class Meta:
        verbose_name = 'مقاله'
        verbose_name_plural = 'مقالات'

class BlogVisit(models.Model):
    blog = models.ForeignKey(Blog,on_delete=models.CASCADE,verbose_name='وبلاگ')
    ip = models.CharField(max_length=100,verbose_name='کاربر IP')
    user = models.ForeignKey(User,on_delete=models.CASCADE,null=True,blank=True,verbose_name='کاربر')
    def __str__(self):
        return f'{self.blog.title} - {self.ip}'
    class Meta:
        verbose_name = 'بازدید وبلاگ ها'
        verbose_name_plural = 'بازدید های وبلاگ ها'

class BlogComment(models.Model):
    blog = models.ForeignKey(Blog,on_delete=models.CASCADE,verbose_name='مقاله')
    parent = models.ForeignKey('BlogComment',on_delete=models.CASCADE,null=True,blank=True,verbose_name='پاسخ نظر')
    user = models.ForeignKey(User,on_delete=models.CASCADE,verbose_name='کاربر')
    create_date = models.DateTimeField(auto_now_add=True,editable=False,verbose_name='تاریخ ایجاد')
    text = models.TextField(verbose_name='متن نظر')
    is_satisfied = models.BooleanField(default=False,verbose_name='کامنت رضایت')
    likes = models.ManyToManyField(User, related_name='liked_comments', blank=True, verbose_name='لایک‌ها')

    def __str__(self):
        return self.blog.title
    class Meta:
        verbose_name = 'نظر مقاله'
        verbose_name_plural = 'نظرات مقاله'

    def get_likes_count(self):
        return self.likes.count()
