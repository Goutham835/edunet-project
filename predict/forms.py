from django.forms import ModelForm
from django.core.exceptions import ValidationError
from .models import Report
from django.contrib.auth.models import User
from django import forms
import re
class ReportForm(ModelForm):
    class Meta:
        model = Report
        fields = ['name', 'age', 'gender', 'height', 'weight', 'symptom1', 'symptom2',
                  'symptom3','symptom4','symptom5', 'disease', 'consultDoctor']
def validate_password(password):
    if len(password) < 8:
        raise ValidationError("Password must be at least 8 characters long.")
    if not any(char.isdigit() for char in password):
        raise ValidationError("Password must contain at least one digit.")
    if not any(char.isupper() for char in password):
        raise ValidationError("Password must contain at least one uppercase letter.")
    if not any(char.islower() for char in password):
        raise ValidationError("Password must contain at least one lowercase letter.")
    if not re.search(r'[!@#$%^&*()_+\-=\[\]{};\':\"|,.<>\/?]', password):
        raise ValidationError("Password must contain at least one special character (!@#$%^&*).")
    return True
class SignupForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput,
        validators=[validate_password],
        help_text="Min 8 chars: uppercase, lowercase, digit, special char"
    )
    password2 = forms.CharField(
        widget=forms.PasswordInput,
        label="Confirm Password"
    )
    
    class Meta:
        model = User
        fields = ['username', 'email']
    
    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        password2 = cleaned_data.get('password2')
        
        if password and password2 and password != password2:
            raise ValidationError("Passwords do not match.")
        
        return cleaned_data
