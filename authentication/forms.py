
from django import forms
from django.contrib.auth.forms import (
    AuthenticationForm,
    UsernameField
)
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

User = get_user_model()
class LoginForm(AuthenticationForm):

    username = UsernameField(
        widget=forms.TextInput(attrs={
            "autofocus": True,
            "placeholder": "Your username"
        })
    )

    password = forms.CharField(
        strip=False,
        widget=forms.PasswordInput(attrs={
            "placeholder": "Your password"
        })
    )

    error_messages = {
        **AuthenticationForm.error_messages,
        "invalid_login": "Incorrect username or password.",
    }

class SignUpForm(UserCreationForm):

    email = forms.EmailField(
        help_text="Used to recover your account."
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email")

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "This email is already used."
            )

        return email

class ProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["first_name", "last_name", "email"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["email"].required = True

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        others = User.objects.filter(
            email__iexact=email
        ).exclude(pk=self.instance.pk)

        if others.exists():
            raise forms.ValidationError("This email is already used.")
        return email