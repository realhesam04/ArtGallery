
import re

from django import forms
from .models import CommissionRequest


class CommissionRequestForm(forms.ModelForm):

    class Meta:
        model = CommissionRequest

        fields = [
            'customer_name',
            'phone',
            'email',
            'address',
            'description',
            'reference_image',
            'budget',
        ]

        widgets = {
            'customer_name': forms.TextInput(attrs={
                'placeholder': 'نام و نام خانوادگی'
            }),

            'phone': forms.TextInput(attrs={
                'placeholder': 'شماره تماس',
                'inputmode': 'numeric',
                'maxlength': '11',
            }),

            'email': forms.EmailInput(attrs={
                'placeholder': 'ایمیل (اختیاری)'
            }),

            'address': forms.Textarea(attrs={
                'placeholder': 'آدرس (اختیاری)',
                'rows': 3
            }),

            'description': forms.Textarea(attrs={
                'placeholder': 'توضیحات سفارش و جزئیات طرح موردنظر',
                'rows': 5
            }),

            'reference_image': forms.ClearableFileInput(attrs={
                'accept': 'image/*'
            }),

            'budget': forms.NumberInput(attrs={
                'placeholder': 'بودجه پیشنهادی به تومان',
                'min': 0
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'form-control'
            })


    
    def clean_reference_image(self):
        image = self.cleaned_data.get('reference_image')

        if image:
            max_size = 5 * 1024 * 1024

            if image.size > max_size:
                raise forms.ValidationError(
                    'حجم تصویر نباید بیشتر از 5 مگابایت باشد.'
                )

            allowed_formats = ['JPEG', 'PNG', 'WEBP']

            if image.image.format not in allowed_formats:
                raise forms.ValidationError(
                    'فرمت تصویر باید JPG، PNG یا WEBP باشد.'
                )

        return image



    def clean_phone(self):
        phone = self.cleaned_data['phone'].strip()

        translation = str.maketrans(
            '۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩',
            '01234567890123456789'
        )

        phone = phone.translate(translation)

        if not re.fullmatch(r'09\d{9}', phone):
            raise forms.ValidationError(
                'شماره موبایل باید با 09 شروع شود و دقیقاً 11 رقم باشد.'
            )

        return phone
