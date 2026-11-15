from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import path

from core import views
from core.sitemaps import SITEMAPS

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.landing, name="landing"),
    path("guides/", views.guides_hub, name="guides_hub"),
    path("guides/<slug:slug>/", views.guide_detail, name="guide_detail"),
    path("finance/", views.finance_page, name="finance"),
    path("buyers-pack/", views.buyers_pack_page, name="buyers_pack"),
    path("credits/", views.credits_page, name="credits"),
    path("robots.txt", views.robots_txt, name="robots_txt"),
    path("sitemap.xml", sitemap, {"sitemaps": SITEMAPS}, name="sitemap"),
    path("api/articles/", views.articles_api, name="articles_api"),
    path("api/leads/", views.leads_api, name="leads_api"),
    path("api/leads/create/", views.create_lead_api, name="create_lead_api"),
    path("api/leads/step2/", views.lead_step2_api, name="lead_step2_api"),
    path("api/buyers-pack/", views.buyers_pack_api, name="buyers_pack_api"),
]
