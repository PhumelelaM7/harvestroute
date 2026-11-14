from django.contrib import admin
from .models import Article, BuyersPackSignup, FinanceLead


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ("code", "title", "category", "priority_badge", "default_machine_type", "last_checked")
    list_filter = ("category", "priority_badge")
    search_fields = ("code", "title", "summary")


@admin.register(FinanceLead)
class FinanceLeadAdmin(admin.ModelAdmin):
    list_display = (
        "lead_ref", "created_at", "name", "province", "equipment_type", "origin",
        "price_band", "timeline", "grade", "status", "step2_completed", "consent_share", "source"
    )
    list_filter = ("grade", "status", "step2_completed", "province", "equipment_type", "origin", "consent_share", "consent_marketing")
    search_fields = ("lead_ref", "name", "email", "mobile", "machine_details")
    readonly_fields = ("lead_ref", "created_at", "updated_at", "consent_share", "consent_marketing",
                       "consent_text_version", "consent_timestamp")
    date_hierarchy = "created_at"


@admin.register(BuyersPackSignup)
class BuyersPackSignupAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "interest", "consent_marketing", "created_at", "source")
    list_filter = ("interest", "consent_marketing")
    search_fields = ("name", "email")
    readonly_fields = ("created_at", "consent_marketing", "consent_text_version", "consent_timestamp")
    date_hierarchy = "created_at"
