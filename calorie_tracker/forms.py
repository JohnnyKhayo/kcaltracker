from django import forms
from .models import FoodEntry

class FoodEntryForm(forms.ModelForm):
    """
    Form for adding a new food entry.
    """
    class Meta:
        model = FoodEntry
        fields = ['name', 'calories']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'e.g. Chicken Breast'
            }),
            'calories': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'e.g. 250'
            }),
        }
