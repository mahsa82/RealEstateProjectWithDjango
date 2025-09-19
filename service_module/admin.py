from django.contrib import admin
from service_module.models import Service,ServiceFeature,ContactFormServices

class ServiceAdmin(admin.ModelAdmin):
    list_display = ['title',]

class ServiceFeatureAdmin(admin.ModelAdmin):
    list_display = ['feature',]

class ContactFormServiceAdmin(admin.ModelAdmin):
    list_display = ['name','property_type','address']
admin.site.register(Service,ServiceAdmin)
admin.site.register(ServiceFeature,ServiceFeatureAdmin)
admin.site.register(ContactFormServices,ContactFormServiceAdmin)