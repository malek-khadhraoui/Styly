from django import forms
from .models import Order

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['full_name', 'phone', 'wilaya', 'address', 'note']
        widgets = {
            'full_name': forms.TextInput(attrs={
                'placeholder': 'Votre nom complet'
            }),
            'phone': forms.TextInput(attrs={
                'placeholder': 'Votre numéro de téléphone'
            }),
            'wilaya': forms.TextInput(attrs={
                'placeholder': 'Votre wilaya'
            }),
            'address': forms.Textarea(attrs={
                'placeholder': 'Votre adresse complète',
                'rows': 3
            }),
            'note': forms.Textarea(attrs={
                'placeholder': 'Note pour la commande (optionnel)',
                'rows': 2
            }),
        }