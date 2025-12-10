from django import forms
from .models import Document
class DocumentForm(forms.ModelForm):
    class Meta:
        model = Document
        fields = ['direction','doc_number','date','sender','recipient','subject','category','file']
        widgets = {
            'date': forms.DateInput(attrs={'type':'date'}),
        }