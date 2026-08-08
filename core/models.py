from django.db import models

from core.company import SERVICES


class Enquiry(models.Model):
    """An enquiry submitted through the contact form."""

    SERVICE_CHOICES = [(s["slug"], s["title"]) for s in SERVICES] + [
        ("other", "Something else"),
    ]

    name = models.CharField("Full name", max_length=120)
    company = models.CharField("Company", max_length=160, blank=True)
    email = models.EmailField("Email")
    phone = models.CharField("Phone", max_length=20)
    city = models.CharField("City / site location", max_length=120, blank=True)
    service = models.CharField(
        "Service required", max_length=60, choices=SERVICE_CHOICES, blank=True
    )
    message = models.TextField("Requirement")
    created_at = models.DateTimeField(auto_now_add=True)
    handled = models.BooleanField("Followed up", default=False)

    class Meta:
        verbose_name_plural = "Enquiries"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} — {self.get_service_display() or 'General'}"
