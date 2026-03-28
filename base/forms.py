from django import forms
from .models import Tweet

class CreateTweet(forms.ModelForm):
    class Meta:
        model = Tweet
        fields = ['twt', 'image']
        widgets={
            'twt': forms.Textarea(attrs={'class': 'form-control'}),
            'image':forms.FileInput(attrs={'class':'form-control'}),
                            }
