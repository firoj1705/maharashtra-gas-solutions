from django import forms

from core.models import Enquiry


class EnquiryForm(forms.ModelForm):
    class Meta:
        model = Enquiry
        fields = ["name", "company", "email", "phone", "city", "service", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Your name"}),
            "company": forms.TextInput(attrs={"placeholder": "Company / organisation"}),
            "email": forms.EmailInput(attrs={"placeholder": "you@company.com"}),
            "phone": forms.TextInput(attrs={"placeholder": "10-digit mobile number"}),
            "city": forms.TextInput(attrs={"placeholder": "e.g. Pune, Sangli, Kolhapur"}),
            "message": forms.Textarea(
                attrs={
                    "rows": 5,
                    "placeholder": (
                        "Tell us about the site, the fuel you use today and the "
                        "capacity you need."
                    ),
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["service"].empty_label = "Select a service"
        for name, field in self.fields.items():
            css = "form-control"
            if isinstance(field.widget, forms.Select):
                css = "form-select"
            field.widget.attrs["class"] = css
            if name not in ("company", "city", "service"):
                field.required = True

    def clean_phone(self):
        phone = self.cleaned_data["phone"]
        digits = "".join(ch for ch in phone if ch.isdigit())
        if len(digits) < 10:
            raise forms.ValidationError("Please enter a valid phone number.")
        return phone
