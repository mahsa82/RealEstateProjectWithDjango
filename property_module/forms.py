from django import forms
from .models import FormContactProperty


class FormContactPropertyForm(forms.ModelForm):
    class Meta:
        model = FormContactProperty
        fields = ['name', 'email', 'phone', 'interest', 'text']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'نام کامل', 'required': 'required'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'style': 'text-align:right; direction:rtl;','placeholder': 'آدرس ایمیل', 'required': 'required'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'شماره تلفن'}),
            'interest': forms.Select(attrs={'class': 'form-select', 'required': 'required'}),
            'text': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'سوالات اضافی یا زمان‌های بازدید ترجیحی...'}),
        }
        labels = {
            'name': 'نام کامل',
            'email': 'آدرس ایمیل',
            'phone': 'شماره تلفن',
            'interest': 'علاقه‌مندی',
            'text': 'سوالات اضافی',
        }


