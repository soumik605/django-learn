from django import forms
from django.contrib.auth import authenticate

class CustomLoginForm(forms.Form):
    email = forms.EmailField(
        label="Email", required=True,
        widget=forms.TextInput(attrs={
            "class": "bg-gray-50 border border-gray-300 text-gray-900 text-sm rounded-lg focus:ring-blue-500 focus:border-blue-500 block w-full p-2.5 dark:bg-gray-700 dark:border-gray-600 dark:placeholder-gray-400 dark:text-white dark:focus:ring-blue-500 dark:focus:border-blue-500",
            "placeholder": "Enter your email"
        })
    )
    password = forms.CharField(
        label="Password", required=True,
        widget=forms.PasswordInput(attrs={
            "class": "bg-gray-50 border border-gray-300 text-gray-900 text-sm rounded-lg focus:ring-blue-500 focus:border-blue-500 block w-full p-2.5 dark:bg-gray-700 dark:border-gray-600 dark:placeholder-gray-400 dark:text-white dark:focus:ring-blue-500 dark:focus:border-blue-500",
            "placeholder": "Enter your password"
        })
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.user = None


    def clean(self):
        email = self.cleaned_data.get("email")
        password = self.cleaned_data.get("password")

        if email and password:
            # Authenticate with email instead of username
            from fb.models import User  # your custom user model
            try:
                user_obj = User.objects.get(email=email)
                self.user = authenticate(username=user_obj.username, password=password)
            except User.DoesNotExist:
                raise forms.ValidationError("Invalid email or password")

            if self.user is None:
                raise forms.ValidationError("Invalid email or password")

        return self.cleaned_data

    def get_user(self):
        return self.user


class OtpForm(forms.Form):
    otp = forms.IntegerField(
        widget=forms.TextInput(attrs={
            "class": "bg-gray-50 border border-gray-300 text-gray-900 text-sm rounded-lg focus:ring-blue-500 focus:border-blue-500 block w-full p-2.5 dark:bg-gray-700 dark:border-gray-600 dark:placeholder-gray-400 dark:text-white dark:focus:ring-blue-500 dark:focus:border-blue-500",
            "placeholder": "Enter OTP"
        })
    )