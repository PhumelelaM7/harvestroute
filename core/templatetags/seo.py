import json

from django import template
from django.conf import settings
from django.templatetags.static import static
from django.utils.safestring import mark_safe

register = template.Library()

ORG_DESCRIPTION = (
    "Practical guides for South African buyers sourcing used farm machinery and construction plant "
    "from the UK, with equipment finance introductions."
)


def _ld(data):
    # Escape characters that could close the <script> tag early.
    text = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
    return mark_safe(f'<script type="application/ld+json">{text}</script>')


def _organization():
    return {
        "@type": "Organization",
        "name": settings.SITE_NAME,
        "url": settings.SITE_URL + "/",
    }


@register.simple_tag
def absolute_static(path):
    """Full https URL for a static file (for Open Graph and JSON-LD)."""
    url = static(path)
    return url if url.startswith("http") else settings.SITE_URL + url


@register.simple_tag(takes_context=True)
def canonical_url(context):
    request = context.get("request")
    path = request.path if request else "/"
    return settings.SITE_URL + path


@register.simple_tag
def organization_jsonld():
    data = {"@context": "https://schema.org", **_organization(), "description": ORG_DESCRIPTION}
    return _ld(data)


@register.simple_tag(takes_context=True)
def article_jsonld(context, guide):
    url = canonical_url(context)
    data = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": guide["title"],
        "description": guide["description"],
        "image": [absolute_static(guide["image"])],
        "datePublished": guide["published"].isoformat(),
        "dateModified": guide["updated"].isoformat(),
        "inLanguage": "en-ZA",
        "author": _organization(),
        "publisher": _organization(),
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
    }
    return _ld(data)
