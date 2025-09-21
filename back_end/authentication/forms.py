# authentication/forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser  # Use your custom user model

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
   
    class Meta:
        model = CustomUser  # Changed from User to CustomUser
        fields = ("username", "email", "password1", "password2")
   
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
        return user