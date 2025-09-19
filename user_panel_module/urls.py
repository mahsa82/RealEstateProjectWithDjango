from django.urls import path
from . import views

urlpatterns = [
    path('', views.Userpaneldashboardpage.as_view(), name='user_panel_dashboard'),
    path('edit_profile', views.Edituserprofilepage.as_view(), name='edit_profile_page'),
    path('change_password', views.ChangePasswordPage.as_view(), name='change_pass'),
    path('favorite_properties', views.FavoritePropertiesPage.as_view(), name='favorite_properties_page'),  # URL برای صفحه املاک مورد علاقه
    path('toggle_favorite/<str:slug>/', views.toggle_favorite_property, name='toggle_favorite_property'),  # URL برای افزودن/حذف علاقه‌مندی
]