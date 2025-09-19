from django import forms
from . import models

class ContactMessageModelForm(forms.ModelForm):
    name = forms.CharField(
        label='نام و نام خانوادگی',
        max_length=100,
        error_messages={
            'required':'نام و نام خاوادگی باید وارد شود',
            'max_length':'نام و نام خانوادگی نباید بیشتر از 100 کاراکتر باشد.'
        },
        widget=forms.TextInput(attrs={'class': 'form-control',})
    )
    email = forms.EmailField(
        label='آدرس ایمیل',
        error_messages={
            'required': 'آدرس ایمیل باید وارد شود',
            'invalid': 'لطفاً یک آدرس ایمیل معتبر وارد کنید'
        },
        widget=forms.EmailInput(attrs={'class': 'form-control',})
    )
    service = forms.CharField(
        label='موضوع',
        max_length=100,
        error_messages={
            'required': 'موضوع باید وارد شود',
            'max_length': 'موضوع نباید بیشتر از ۱۰۰ کاراکتر باشد.'
        },
        widget=forms.TextInput(attrs={'class': 'form-control', })
    )
    phone = forms.CharField(
        label='تلفن',
        max_length=20,
        error_messages={
            'required': 'تلفن باید وارد شود',
            'max_length': 'تلفن نباید بیشتر از 11 تا عدد باشد.'
        },
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    message = forms.CharField(
        label='پیام',
        error_messages={
            'required': 'پیام باید وارد شود'
        },
        widget=forms.Textarea(attrs={'class': 'form-control','placeholder':'درباره نیاز ها و ترجیحات املاک خود بگویید'})
    )

    class Meta:
        model = models.ContactMessage
        fields = ('name', 'email', 'service', 'message', 'phone')