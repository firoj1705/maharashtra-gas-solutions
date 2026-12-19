from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.http import Http404
from django.shortcuts import redirect, render

from core.company import (
    ADVANTAGES,
    EXECUTED_PROJECTS,
    GALLERY,
    PARTNERS,
    PROCESS,
    SECTORS,
    SERVICES,
    SERVICES_BY_SLUG,
    SOLUTIONS,
    STRENGTHS,
)
from core.forms import EnquiryForm


def home(request):
    return render(
        request,
        "core/home.html",
        {
            "partners": PARTNERS,
            "solutions": SOLUTIONS,
            "advantages": ADVANTAGES,
            "services": SERVICES,
            "executed_projects": EXECUTED_PROJECTS,
            "gallery": GALLERY[:6],
            "sectors": SECTORS,
            "strengths": STRENGTHS,
            "page_title": "LPG & PNG Pipeline EPC Contractor, Pune",
        },
    )


def about(request):
    return render(
        request,
        "core/about.html",
        {
            "partners": PARTNERS,
            "advantages": ADVANTAGES,
            "strengths": STRENGTHS,
            "sectors": SECTORS,
            "page_title": "About Us",
        },
    )


def services(request):
    return render(
        request,
        "core/services.html",
        {
            "solutions": SOLUTIONS,
            "advantages": ADVANTAGES,
            "services": SERVICES,
            "process": PROCESS,
            "page_title": "Products & Services",
        },
    )


def projects(request):
    return render(
        request,
        "core/projects.html",
        {
            "executed_projects": EXECUTED_PROJECTS,
            "gallery": GALLERY,
            "partners": PARTNERS,
            "page_title": "Executed Projects",
        },
    )


def service_detail(request, slug):
    service = SERVICES_BY_SLUG.get(slug)
    if service is None:
        raise Http404("No such service")
    others = [s for s in SERVICES if s["slug"] != slug]
    return render(
        request,
        "core/service_detail.html",
        {"service": service, "others": others, "page_title": service["title"]},
    )


def contact(request):
    if request.method == "POST":
        form = EnquiryForm(request.POST)
        if form.is_valid():
            enquiry = form.save()
            _notify(enquiry)
            messages.success(
                request,
                "Thank you — your enquiry has reached us. "
                "We will get back to you within one working day.",
            )
            return redirect("contact")
        messages.error(request, "Please correct the highlighted fields and try again.")
    else:
        form = EnquiryForm(initial={"service": request.GET.get("service", "")})

    return render(
        request,
        "core/contact.html",
        {"form": form, "page_title": "Contact Us"},
    )


def _notify(enquiry):
    """Email the office about a new enquiry. Failures must not break the form."""
    body = "\n".join(
        [
            "New website enquiry",
            "",
            f"Name     : {enquiry.name}",
            f"Company  : {enquiry.company or '-'}",
            f"Email    : {enquiry.email}",
            f"Phone    : {enquiry.phone}",
            f"City     : {enquiry.city or '-'}",
            f"Service  : {enquiry.get_service_display() or '-'}",
            "",
            "Requirement:",
            enquiry.message,
        ]
    )
    send_mail(
        subject=f"Website enquiry — {enquiry.name}",
        message=body,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[settings.ENQUIRY_NOTIFY_EMAIL],
        fail_silently=True,
    )
