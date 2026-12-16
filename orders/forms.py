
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
                'placeholder': 'شماره تماس'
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
