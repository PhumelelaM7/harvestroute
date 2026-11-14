from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.landing, name="landing"),
    path("guides/", views.index, name="index"),
    path("api/articles/", views.articles_api, name="articles_api"),
    path("api/leads/", views.leads_api, name="leads_api"),
    path("api/leads/create/", views.create_lead_api, name="create_lead_api"),
    path("api/leads/step2/", views.lead_step2_api, name="lead_step2_api"),
    path("api/buyers-pack/", views.buyers_pack_api, name="buyers_pack_api"),
]
