from django import forms

from property_module.models import PropertyType
from . import models

class ContactFormServicesModelForm(forms.ModelForm):
    name = forms.CharField(
        max_length=100,
        error_messages={
            'required':'نام خاوادگی باید وارد شود',
            'max_length':'نام خانوادگی نباید بیشتر از 100 کاراکتر باشد.'
        },
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'نام خانوادگی شما'})
    )
    email = forms.EmailField(
        error_messages={
            'required': 'آدرس ایمیل باید وارد شود',
            'invalid': 'لطفاً یک آدرس ایمیل معتبر وارد کنید'
        },
        widget=forms.EmailInput(attrs={'class': 'form-control', 'type': 'email', 'style': 'text-align:right; direction:rtl;','placeholder':'ایمیل شما'})
    )
    phone = forms.CharField(
        max_length=20,
        error_messages={
            'required': 'موضوع باید وارد شود',
        },
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder':'تلفن شما'})
    )
    property_type = forms.ModelChoiceField(
        queryset=PropertyType.objects.all(),
        required=False,
        empty_label="نوع ملک را انتخاب کنید",
        widget=forms.Select(attrs={'class': 'form-control'}),
        error_messages={
            'required': 'نوع ملک باید انتخاب شود'
        }
    )
    address = forms.CharField(
        max_length=100,
        error_messages={
            'required': 'آدرس باید وارد شود',
            'max_length': 'آدرس نباید بیشتر از ۱۰۰ کاراکتر باشد.'
        },
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder':'آدرس شما'})
    )
    message = forms.CharField(
        error_messages={
            'required': 'پیام باید وارد شود'
        },
        widget=forms.Textarea(attrs={'class': 'form-control', 'placeholder':'اطلاعات ملک خود را بگویید(متراژ، تعداد اتاق خواب،تعداد حمام و...)'})
    )

    class Meta:
        model = models.ContactFormServices
        fields = ['name', 'email', 'phone', 'property_type', 'address', 'message']