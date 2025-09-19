from django import forms
from . import models

class ContactUsModelForm(forms.ModelForm):
    name = forms.CharField(
        max_length=100,
        error_messages={
            'required':'نام و نام خاوادگی باید وارد شود',
            'max_length':'نام و نام خانوادگی نباید بیشتر از 100 کاراکتر باشد.'
        },
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'نام و نام خانوادگی شما'})
    )
    email = forms.EmailField(
        error_messages={
            'required': 'آدرس ایمیل باید وارد شود',
            'invalid': 'لطفاً یک آدرس ایمیل معتبر وارد کنید'
        },
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder':'آدرس ایمیل'})
    )
    subject = forms.CharField(
        max_length=100,
        error_messages={
            'required': 'موضوع باید وارد شود',
            'max_length': 'موضوع نباید بیشتر از ۱۰۰ کاراکتر باشد.'
        },
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder':'موضوع'})
    )
    message = forms.CharField(
        error_messages={
            'required': 'پیام باید وارد شود'
        },
        widget=forms.Textarea(attrs={'class': 'form-control', 'placeholder':'پیغام شما'})
    )

    class Meta:
        model = models.ContactMessage
        fields = ('name', 'email', 'subject', 'message')