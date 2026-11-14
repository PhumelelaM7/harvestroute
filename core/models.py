from django.db import models
from django.utils import timezone


class Article(models.Model):
    code = models.CharField(max_length=16, unique=True)
    priority_badge = models.CharField(max_length=32, default="★1 Priority")
    priority_rank = models.IntegerField(default=1)
    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True)
    category = models.CharField(max_length=64)
    reader = models.CharField(max_length=120, blank=True)
    intent = models.CharField(max_length=64, blank=True)
    read_time = models.CharField(max_length=32, default="6 min read")
    default_machine_type = models.CharField(max_length=64, default="Tractor")
    default_origin = models.CharField(max_length=64, default="Used in SA")
    last_checked = models.CharField(max_length=64, default="20 October 2026")
    summary = models.TextField()
    models_mentioned = models.JSONField(default=list)
    key_takeaways = models.JSONField(default=list)
    body_html = models.TextField()

    class Meta:
        ordering = ["priority_rank", "id"]

    def __str__(self):
        return f"[{self.code}] {self.title}"


class FinanceLead(models.Model):
    lead_ref = models.CharField(max_length=32, unique=True)
    created_at_display = models.CharField(max_length=64)
    name = models.CharField(max_length=180)
    mobile = models.CharField(max_length=40)
    whatsapp_ok = models.BooleanField(default=True)
    email = models.EmailField()
    province = models.CharField(max_length=64)
    equipment_type = models.CharField(max_length=64)
    machine_details = models.CharField(max_length=255, blank=True)
    origin = models.CharField(max_length=64)
    price_band = models.CharField(max_length=64)
    timeline = models.CharField(max_length=64)
    entity_type = models.CharField(max_length=64)
    consent_share = models.BooleanField(default=False)
    consent_marketing = models.BooleanField(default=False)
    consent_text_version = models.CharField(max_length=32, default="v1.0-2026-10")
    consent_timestamp = models.CharField(max_length=64)
    years_trading = models.CharField(max_length=64, blank=True)
    turnover_band = models.CharField(max_length=64, blank=True)
    deposit_available = models.CharField(max_length=32, blank=True)
    specific_quote_link = models.CharField(max_length=255, blank=True)
    statements_ready = models.CharField(max_length=32, blank=True)
    grade = models.CharField(max_length=16, default="Warm")
    status = models.CharField(max_length=32, default="new")
    source = models.CharField(max_length=120, default="direct")
    created_at = models.DateTimeField(default=timezone.now, editable=False)
    updated_at = models.DateTimeField(auto_now=True)
    step2_completed = models.BooleanField(default=False)

    class Meta:
        ordering = ["-id"]

    def __str__(self):
        return f"{self.lead_ref} — {self.name} ({self.grade})"


class BuyersPackSignup(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    interest = models.CharField(max_length=64, blank=True)
    consent_marketing = models.BooleanField(default=False)
    consent_text_version = models.CharField(max_length=32, default="v1.0-2026-10")
    consent_timestamp = models.DateTimeField(default=timezone.now)
    source = models.CharField(max_length=120, default="buyers_pack_tab")
    created_at = models.DateTimeField(default=timezone.now, editable=False)

    class Meta:
        ordering = ["-id"]
        verbose_name = "Buyer's Pack signup"
        verbose_name_plural = "Buyer's Pack signups"

    def __str__(self):
        return f"{self.name} <{self.email}> ({self.interest})"
