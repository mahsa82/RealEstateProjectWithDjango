from django.contrib import admin
from . import models
from .models import BlogVisit


class BlogCategoryAdmin(admin.ModelAdmin):
    list_display = ['title','is_active']
    list_editable = ['is_active']

class BlogAdmin(admin.ModelAdmin):
    list_display = ['title','is_active','slug',]
    list_editable = ['is_active']

class BlogCommentAdmin(admin.ModelAdmin):
    list_display = ['user','create_date','parent']

admin.site.register(models.BlogCategory,BlogCategoryAdmin)
admin.site.register(models.Blog,BlogAdmin)
admin.site.register(models.BlogComment,BlogCommentAdmin)
admin.site.register(BlogVisit)