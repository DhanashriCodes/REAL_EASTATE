from django import forms
from .models import Profile
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm, PasswordResetForm, SetPasswordForm

class UserRegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    password2 = forms.CharField(widget=forms.PasswordInput,label="Confirm Password")

    class Meta:
        model  = Profile 
        fields = ['phone','role','profile_picture']

    def validate_password(self):
        password = self.cleaned_data.get('password')
        if len(password)<8:
            raise ValidationError("Password too short(min 8 chars)")
        return password
    def validate_password2(self):
        password = self.cleaned_data.get('password')
        password2 = self.cleaned_data.get('password2')
        if password and password2 and password != password2:
            raise forms.ValidationError("Password don't match")
        return password2
    
    def save(self,commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user
    

    def save(self, commit=True):
        # Create User first
        user = User.objects.create_user(
            username=self.cleaned_data['username'],
            email=self.cleaned_data['email'],
            password=self.cleaned_data['password']
        )
        # Create Profile linked to User
        profile = Profile(
            user=user,
            phone=self.cleaned_data['phone'],
            role=self.cleaned_data['role'],
            profile_picture=self.cleaned_data.get('profile_picture')
        )
        if commit:
            profile.save()
        return profile

class UserLoginForm(AuthenticationForm):
    username = forms.EmailField(label='Email')
    password = forms.CharField(widget=forms.PasswordInput)  

class UserPasswordResetForm(PasswordResetForm):
    def reset_email(self):
        email = self.cleaned_data['email']
        if not Profile.objects.filter(email__iexact=email).exists():
            raise ValidationError("Acount not found")
        return email


class UserProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['user','phone','role','profile_picture']


class UsersSetPasswordForm(SetPasswordForm):
    new_password1 = forms.CharField(label='New password',widget=forms.PasswordInput)
    new_password2 = forms.CharField(label='Confirm new password',widget=forms.PasswordInput) 