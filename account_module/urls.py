from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.RegisterView.as_view() , name='register_page'),
    path('active_account/<email_is_active>/', views.ActiveAccountView.as_view() , name='active_account'),
    path('login/', views.LoginView.as_view() , name='login_page'),
    path('forget_password/', views.ForgetPasswordView.as_view() , name='forget_password_page'),
    path('reset_password/<active_code>/', views.ResetPasswordView.as_view() , name='reset_password_page'),
    path('logout/', views.LogoutView.as_view() , name='logout_page'),
    ]