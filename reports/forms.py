from django import forms
from .models import RecoveryReport


class PublicReportForm(forms.ModelForm):
    class Meta:
        model = RecoveryReport
        fields = ('finder_name', 'finder_contact', 'object_category', 'description', 'message')
        widgets = {
            'finder_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Votre nom (facultatif)',
            }),
            'finder_contact': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Téléphone ou email (facultatif)',
            }),
            'object_category': forms.Select(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': "Décrivez l'objet retrouvé (couleur, marque, particularités…)",
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Message pour le propriétaire (où et quand avez-vous trouvé l\'objet ?)',
            }),
        }
        labels = {
            'finder_name': 'Votre nom',
            'finder_contact': 'Votre contact',
            'object_category': "Type d'objet retrouvé",
            'description': "Description de l'objet",
            'message': 'Message au propriétaire',
        }