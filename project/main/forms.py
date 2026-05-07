from django import forms
from django.core.validators import ValidationError
from .models import Comment

from .models import Ad, Category

class AdForm(forms.ModelForm):
    class Meta:
        model = Ad
        fields = '__all__'

        widgets = {
            'Title': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'created_at': forms.DateInput(attrs={
                'class': 'form-control',
            }),

            'ad_price': forms.NumberInput(attrs={
                'class': 'form-control',

            }),

            'ad_color': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'ad_description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5
            }),
        }


    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price <= 0:
            raise ValidationError('Narx 0 dan katta bolishi kerak!!!')
        return price

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text',]