from django.contrib import admin
from .models import SiteSettings, FooterLinkBox, FooterLink

admin.site.register(SiteSettings)

class FooterLinkAdmin(admin.ModelAdmin):
    list_display = ['title', 'url']

admin.site.register(FooterLinkBox)
admin.site.register(FooterLink, FooterLinkAdmin)