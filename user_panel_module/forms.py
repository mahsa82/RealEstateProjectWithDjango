from django import forms
from django.core.exceptions import ValidationError
from account_module.models import User


class EditProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name','username', 'avatar', 'mobile','address', 'about_user']
        widgets = {
            'first_name': forms.TextInput(attrs={'class':'form-control'}),
            'last_name': forms.TextInput(attrs={'class':'form-control'}),
            'username': forms.TextInput(attrs={'class':'form-control'}),
            'mobile': forms.TextInput(attrs={'class':'form-control'}),
            'address': forms.TextInput(attrs={'class':'form-control'}),
            'about_user': forms.Textarea(attrs={'class':'form-control'}),
        }
        labels = {
            'first_name': 'نام',
            'last_name': 'نام خانوادگی',
            'username': 'نام کاربری',
            'avatar' : 'تصویر ',
            'phone' : 'شماره همراه',
            'address' : 'آدرس',
            'about_user' : 'درباره شخص'
        }


class ChangePasswordForm(forms.Form):
    current_password = forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control'}),label='رمز عبور فعلی')
    new_password = forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control'}),label='رمز عبور جدید')
    confirm_password = forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control'}),label='تکرار رمز عبور جدید')

    def clean_confirm_password(self):
        password = self.cleaned_data.get("new_password")
        confirm_password = self.cleaned_data.get("confirm_password")
        if password == confirm_password:
            return confirm_password
        raise ValidationError('رمز عبور با تکرار آن مغایرت دارد')

