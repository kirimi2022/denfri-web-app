from django import forms
from django.contrib.auth.models import User
from .models import ImportRequest, CustomerProfile


class ImportRequestForm(forms.ModelForm):
    """Form for submitting import requests with validation"""
    
    class Meta:
        model = ImportRequest
        fields = [
            'full_name', 'phone', 'location', 'vehicle_type',
            'make', 'model', 'min_year', 'max_year',
            'budget_kes', 'fuel_type', 'notes'
        ]
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Your name',
                'required': True
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': '+254...',
                'required': True,
                'pattern': r'^(\+254|0)[0-9]{9}$'
            }),
            'location': forms.Select(attrs={
                'class': 'form-input',
                'required': True
            }),
            'vehicle_type': forms.Select(attrs={
                'class': 'form-input',
                'required': True
            }),
            'make': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'e.g., Toyota, Honda',
                'required': True
            }),
            'model': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'e.g., Harrier, Civic',
                'required': True
            }),
            'min_year': forms.NumberInput(attrs={
                'class': 'form-input',
                'placeholder': '2015',
                'min': '2000',
                'max': '2025',
                'required': True
            }),
            'max_year': forms.NumberInput(attrs={
                'class': 'form-input',
                'placeholder': '2024',
                'min': '2000',
                'max': '2025',
                'required': True
            }),
            'budget_kes': forms.NumberInput(attrs={
                'class': 'form-input',
                'placeholder': '5,000,000',
                'min': '0',
                'step': '100000',
                'required': True
            }),
            'fuel_type': forms.Select(attrs={
                'class': 'form-input'
            }),
            'notes': forms.Textarea(attrs={
                'class': 'form-input',
                'placeholder': 'Describe what you\'re looking for...',
                'rows': 4,
                'style': 'resize: none;'
            }),
        }
    
    def clean(self):
        cleaned_data = super().clean()
        min_year = cleaned_data.get('min_year')
        max_year = cleaned_data.get('max_year')
        budget = cleaned_data.get('budget_kes')
        
        # Validate year range
        if min_year and max_year:
            if min_year > max_year:
                raise forms.ValidationError(
                    "Minimum year cannot be greater than maximum year."
                )
        
        # Validate budget is positive
        if budget is not None and budget <= 0:
            raise forms.ValidationError(
                "Budget must be a positive number."
            )
        
        return cleaned_data


class RegisterForm(forms.ModelForm):
    """Custom user registration form"""
    
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-input',
            'placeholder': 'your@email.com',
            'required': True
        })
    )
    password = forms.CharField(
        min_length=8,
        widget=forms.PasswordInput(attrs={
            'class': 'form-input',
            'placeholder': '••••••••',
            'required': True
        })
    )
    password_confirm = forms.CharField(
        min_length=8,
        widget=forms.PasswordInput(attrs={
            'class': 'form-input',
            'placeholder': '••••••••',
            'required': True
        })
    )
    
    class Meta:
        model = User
        fields = ('username', 'email', 'first_name')
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Choose a username',
                'required': True
            }),
            'first_name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Your name',
                'required': True
            }),
        }
    
    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        password_confirm = cleaned_data.get('password_confirm')
        
        if password and password_confirm:
            if password != password_confirm:
                raise forms.ValidationError(
                    "Passwords do not match."
                )
        
        return cleaned_data
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user


class CustomerProfileForm(forms.ModelForm):
    """Form for customer profile and contact preferences"""
    
    class Meta:
        model = CustomerProfile
        fields = [
            'full_name', 'phone_number', 'email', 
            'instagram_handle', 'tiktok_handle',
            'preferred_contact_method', 'message'
        ]
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Your full name',
                'required': True
            }),
            'phone_number': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': '+254... or 0...',
                'required': True
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-input',
                'placeholder': 'your@email.com',
                'required': True
            }),
            'instagram_handle': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': '@instagram_handle (optional)'
            }),
            'tiktok_handle': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': '@tiktok_handle (optional)'
            }),
            'preferred_contact_method': forms.Select(attrs={
                'class': 'form-select',
                'required': True
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-input',
                'placeholder': 'Tell us more about yourself and what you\'re looking for...',
                'rows': 5,
                'style': 'resize: none;'
            }),
        }
