from django.urls import path
from . import views

urlpatterns = [
    path('',views.ContactusView.as_view() ,name='contact_page'),
]