from django.contrib import admin
from .models import Agent, PropertyStatus, PropertyType, Property, PropertyImage, FormContactProperty, FavoriteProperty, \
    Availability, ViewingRequest


class PropertyTypeAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

class PropertyStatusAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

class PropertyAdmin(admin.ModelAdmin):
    list_display = ('title','slug','property_type','price','city','agent')
    list_filter = ('property_type','status','is_rental')
    search_fields = ('title','address','city')
    readonly_fields = ('slug',)

class PropertyImageAdmin(admin.ModelAdmin):
    list_display = ('property','order')
    list_filter = ('property',)
    search_fields = ('property__title',)

class FormContactPropertyAdmin(admin.ModelAdmin):
    list_display = ('name','property','is_read')

class FavoritePropertyAdmin(admin.ModelAdmin):
    list_display = ('user','property')

class AvailabilityAdmin(admin.ModelAdmin):
    list_display = ('day','is_available')

class ViewingRequestAdmin(admin.ModelAdmin):
    list_display = ('user','property')

admin.site.register(PropertyType,PropertyTypeAdmin)
admin.site.register(PropertyStatus,PropertyStatusAdmin)
admin.site.register(Property,PropertyAdmin)
admin.site.register(PropertyImage,PropertyImageAdmin)
admin.site.register(FormContactProperty,FormContactPropertyAdmin)
admin.site.register(FavoriteProperty,FavoritePropertyAdmin)
admin.site.register(Availability,AvailabilityAdmin)
admin.site.register(ViewingRequest,ViewingRequestAdmin)