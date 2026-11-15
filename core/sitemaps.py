from urllib.parse import urlparse

from django.conf import settings
from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from .guides import GUIDES


class SiteDomainMixin:
    """Always list URLs on the public domain from settings.SITE_URL."""

    @property
    def protocol(self):
        return urlparse(settings.SITE_URL).scheme or "https"

    def get_domain(self, site=None):
        return urlparse(settings.SITE_URL).netloc


class StaticPagesSitemap(SiteDomainMixin, Sitemap):
    changefreq = "monthly"

    def items(self):
        return ["landing", "guides_hub", "finance", "buyers_pack", "credits"]

    def location(self, item):
        return reverse(item)

    def priority(self, item):
        return {"landing": 1.0, "guides_hub": 0.9, "finance": 0.8}.get(item, 0.4)


class GuideSitemap(SiteDomainMixin, Sitemap):
    changefreq = "monthly"
    priority = 0.9

    def items(self):
        return GUIDES

    def location(self, item):
        return reverse("guide_detail", args=[item["slug"]])

    def lastmod(self, item):
        return item["updated"]


SITEMAPS = {"pages": StaticPagesSitemap, "guides": GuideSitemap}
