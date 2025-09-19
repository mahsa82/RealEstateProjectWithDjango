from django import forms
from django.core import validators


class RegisterForm(forms.Form):
    email = forms.EmailField(
        label="ایمیل",
        widget=forms.EmailInput(attrs={"class": "form-control"}),
        validators=[validators.MaxLengthValidator(100), validators.EmailValidator()],
    )
    password = forms.CharField(
        label='رمز عبور',
        widget=forms.PasswordInput(attrs={"class": "form-control"}),
    )
    confirm_password = forms.CharField(
        label='تکرار کلمه عبور',
        widget=forms.PasswordInput(attrs={"class": "form-control"}),
    )

class LoginForm(forms.Form):
    email = forms.EmailField(
        label="ایمیل",
        widget=forms.EmailInput(attrs={"class": "form-control"}),
        validators=[validators.MaxLengthValidator(100), validators.EmailValidator()],
    )
    password = forms.CharField(
        label='رمز عبور',
        widget=forms.PasswordInput(attrs={"class": "form-control"}),
    )

class ForgetPasswordForm(forms.Form):
    email = forms.EmailField(
        label="ایمیل",
        widget=forms.EmailInput(attrs={"class": "form-control"}),
        validators=[validators.MaxLengthValidator(100), validators.EmailValidator()],
    )

class ResetPasswordForm(forms.Form):
    password = forms.CharField(
        label='رمز عبور',
        widget=forms.PasswordInput(attrs={"class": "form-control"}),
    )
    confirm_password = forms.CharField(
        label='تکرار کلمه عبور',
        widget=forms.PasswordInput(attrs={"class": "form-control"}),
    )