from django import forms

from .models import ContactMessage


class ContactMessageForm(forms.Form):
    name = forms.CharField(max_length=100, widget=forms.TextInput(attrs={"autocomplete": "name", "maxlength": 100}))
    email = forms.EmailField(max_length=254, widget=forms.EmailInput(attrs={"autocomplete": "email", "maxlength": 254}))
    subject = forms.CharField(max_length=150, widget=forms.TextInput(attrs={"maxlength": 150}))
    message = forms.CharField(max_length=5000, widget=forms.Textarea(attrs={"rows": 6, "maxlength": 5000}))
    # Honeypot: ordinary visitors never see or fill this field.
    website = forms.CharField(required=False, label="Leave this field empty")

    def clean_website(self):
        value = self.cleaned_data.get("website", "")
        if value:
            raise forms.ValidationError("This submission could not be accepted.")
        return value

    def save(self):
        return ContactMessage.objects.create(
            name=self.cleaned_data["name"],
            email=self.cleaned_data["email"],
            subject=self.cleaned_data["subject"],
            message=self.cleaned_data["message"],
        )
