from django.urls import path, re_path
from . import views

app_name = 'property_module'

urlpatterns = [
    path('', views.property_list, name='property_list'),
    re_path(r'^properties/(?P<slug>[-\w\u0600-\u06FF]+)/$', views.property_detail, name='property_detail'),
    path('rental/', views.rental_list, name='rental_list'),
    re_path(r'^properties/(?P<slug>[-\w\u0600-\u06FF]+)/schedule/$', views.schedule_viewing, name='schedule_viewing'),
]