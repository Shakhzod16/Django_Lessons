from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms



class RegisterForm(UserCreationForm):
    username = forms.CharField(label = "Username", required = True, 
    widget = forms.TextInput(attrs={'class': 'form-control'}))

    password1 = forms.CharField(label = "Password", required = True,
    widget = forms.PasswordInput(attrs={'class': 'form-control'}))

    password2 = forms.CharField(label = "Confirm Password", required = True, 
    widget = forms.PasswordInput(attrs={'class': 'form-control'}))

    email = forms.EmailField(label = "Email", required = True,
    widget = forms.EmailInput(attrs={'class': 'form-control'}))



    class Meta:
        model = User

        fields = ['username', 'email', 'password1', 'password2']

    def save(self, commit = True):
        user = super(RegisterForm, self).save(commit = False)
        user.email = self.cleaned_data['email']
        user.username = self.cleaned_data['username']

        if commit:
            user.save()

        return user
    

