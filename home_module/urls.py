from django.urls import path
from home_module import views


urlpatterns = [
    path('', views.home, name='index_page'),
    path('about_us/',views.AboutView.as_view(), name='about_page'),
]