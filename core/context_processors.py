from django.conf import settings


def site(request):
    """Site-wide values for templates: canonical domain and site name."""
    return {
        "SITE_URL": settings.SITE_URL,
        "SITE_NAME": settings.SITE_NAME,
    }
