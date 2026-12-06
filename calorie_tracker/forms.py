from django import forms
from django.core.exceptions import ValidationError
from .models import FoodEntry
import re

class FoodEntryForm(forms.ModelForm):
    class Meta:
        model = FoodEntry
        fields = ['name', 'calories']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-amber-500',
                'placeholder': 'e.g. Chicken Breast'
            }),
            'calories': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-amber-500',
                'placeholder': 'e.g. 250'
            }),
        }

    def clean_name(self):
        name = self.cleaned_data.get('name', '').strip()
        if not name:
            raise ValidationError("Food name cannot be empty.")
        if not re.search(r'[a-zA-Z]', name):
            raise ValidationError("Food name must contain letters.")
        return name