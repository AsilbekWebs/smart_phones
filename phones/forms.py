from django import forms
from .models import Phone


class PhoneForm(forms.ModelForm):
    class Meta:
        model = Phone
        fields = ['name', 'brand', 'price', 'image', 'description']

        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masalan: iPhone 15 Pro'}),
            'brand': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masalan: Apple'}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Narxini kiriting ($)'}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(
                attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Telefon haqida batafsil...'}),
        }
