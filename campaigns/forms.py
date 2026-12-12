from django import forms
from .models import Campaign
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class CampaignForm(forms.ModelForm):
    class Meta:
        model = Campaign
        fields = ['title', 'description', 'goal_amount', 'end_date', 'image_url', 'category', 'location']


class SimpleUserCreationForm(UserCreationForm):
    password1 = forms.CharField(label='Password', widget=forms.PasswordInput, strip=False)
    password2 = forms.CharField(label='Password confirmation', widget=forms.PasswordInput, strip=False)

    class Meta:
        model = User
        fields = ("username", "password1", "password2")

    def clean_password2(self):
        pass1 = self.cleaned_data.get("password1")
        pass2 = self.cleaned_data.get("password2")
        if pass1 and pass2 and pass1 != pass2:
            raise forms.ValidationError("Passwords don't match.")
        return pass2
