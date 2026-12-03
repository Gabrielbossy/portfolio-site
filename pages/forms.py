from django import forms
from django.core.exceptions import ValidationError

from .models import ContactMessage


class ContactMessageForm(forms.ModelForm):
    honeypot = forms.CharField(
        required=False,
        widget=forms.HiddenInput,
    )

    class Meta:
        model = ContactMessage
        fields = ("name", "email", "message")
        widgets = {
            "message": forms.Textarea(attrs={"rows": 5}),
        }

    def clean_message(self):
        message = self.cleaned_data["message"]
        if len(message.strip()) < 10:
            raise ValidationError("Please enter a message of at least 10 characters.")
        return message

    def clean_honeypot(self):
        value = self.cleaned_data["honeypot"]
        if value:
            raise ValidationError("Invalid submission.")
        return value
