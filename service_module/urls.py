from django.urls import path
from . import views

urlpatterns = [
    path('',views.ServiceListView.as_view(),name='service_list'),
    path('service-detail/<pk>/',views.ServiceDetailView.as_view(),name='service_detail'),

]