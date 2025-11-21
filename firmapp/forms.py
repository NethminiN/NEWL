from django import forms
from .models import Investment, Member

class InvestmentForm(forms.ModelForm):
    member = forms.ModelChoiceField(queryset=Member.objects.all(), label="Member Name")

    class Meta:
        model = Investment
        fields = ['member', 'amount']
        labels = {
            'amount': 'Investment',
        }
        widgets = {
            'amount': forms.NumberInput(attrs={'step': '0.01', 'min': '0'}),
        }
