from core.company import COMPANY, SERVICES


def company(request):
    """Make company details and the service list available in every template."""
    return {
        "company": COMPANY,
        "nav_services": SERVICES,
    }
