import json
import logging
import re
import secrets
from urllib.parse import urlencode

from django.conf import settings
from django.contrib.admin.views.decorators import staff_member_required
from django.core.exceptions import ValidationError
from django.core.mail import send_mail
from django.core.validators import validate_email
from django.db import IntegrityError
from django.http import Http404, HttpResponse, HttpResponsePermanentRedirect, JsonResponse
from django.shortcuts import render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_GET, require_POST

from .credits import IMAGE_CREDITS
from .guides import GUIDES, GUIDES_BY_SLUG, LEGACY_ARTICLE_REDIRECTS, other_guides, search_guides
from .models import Article, BuyersPackSignup, FinanceLead

logger = logging.getLogger(__name__)

CONSENT_TEXT_VERSION = "v1.0-2026-10"
SESSION_LEAD_KEY = "hr_step1_lead_id"

# Allowed values mirror the <select> options in templates/finance.html and buyers_pack.html.
PROVINCES = [
    "Free State", "Western Cape", "Gauteng", "KwaZulu-Natal", "Mpumalanga",
    "Limpopo", "North West", "Eastern Cape", "Northern Cape",
]
EQUIPMENT_TYPES = [
    "Tractor", "TLB / Earthmoving", "Combine / Harvester", "Implements & Sprayers",
    "Agro-Processing", "Truck / Trailer",
]
ORIGINS = ["Used in SA", "New in SA", "Imported from UK", "Not sure yet"]
PRICE_BANDS = ["R250k to R750k", "R750k to R2m", "Over R2m", "Under R250k"]
TIMELINES = ["Within 1 month", "1 to 3 months", "3 to 6 months", "Just researching"]
ENTITY_TYPES = ["Company or CC", "Trust", "Sole Proprietor / Individual"]
YEARS_TRADING = ["5+ years", "2 to 5 years", "Under 2 years"]
TURNOVER_BANDS = ["Over R5m", "R1m to R5m", "Under R1m"]
DEPOSIT_OPTIONS = ["Yes", "Not sure", "No"]
STATEMENTS_OPTIONS = ["Yes", "Within a week", "No"]
BP_INTERESTS = [
    "Tractors (75–150 hp)", "TLBs & Earthmoving", "UK Used Tractor Imports", "Agro-Processing Equipment",
]

MOBILE_RE = re.compile(r"^\+?[0-9]{9,15}$")
SOURCE_RE = re.compile(r"[^A-Za-z0-9_\-]")


def landing(request):
    return render(request, "landing.html", {"guides": GUIDES})


# Old /guides/?tab=... links from the previous single-page site.
LEGACY_TABS = {
    "finance": "finance",
    "buyers-pack": "buyers_pack",
}


def guides_hub(request):
    """Guides index. Also keeps old links working:
    ?article=C2 -> the tractor guide, ?tab=finance -> /finance/, etc."""
    code = (request.GET.get("article") or "").strip().upper()[:10]
    if code:
        slug = LEGACY_ARTICLE_REDIRECTS.get(code)
        if slug:
            return HttpResponsePermanentRedirect(reverse("guide_detail", args=[slug]))
        return HttpResponsePermanentRedirect(reverse("guides_hub"))

    tab = (request.GET.get("tab") or "").strip().lower()[:30]
    if tab:
        target = LEGACY_TABS.get(tab, "guides_hub")
        return HttpResponsePermanentRedirect(reverse(target))

    query = (request.GET.get("q") or "").strip()[:120]
    guides, words = search_guides(query) if query else (list(GUIDES), [])
    wants_finance = any(w in ("finance", "loan", "repayment", "credit", "lease") for w in words)
    return render(request, "guides/hub.html", {
        "guides": guides,
        "all_guides": GUIDES,
        "query": query,
        "wants_finance": wants_finance,
    })


def guide_detail(request, slug):
    guide = GUIDES_BY_SLUG.get(slug)
    if guide is None:
        raise Http404("Guide not found")
    return render(request, "guides/detail.html", {
        "guide": guide,
        "body_template": f"guides/body_{guide['slug']}.html",
        "next_guides": other_guides(slug),
        "finance_query": urlencode({
            "equipment": guide["finance_equipment"],
            "origin": guide.get("finance_origin", "Imported from UK"),
            "source": "guide_" + guide["code"].lower(),
        }),
    })


def _prefill(request, key, allowed):
    value = (request.GET.get(key) or "").strip()
    return value if value in allowed else ""


@ensure_csrf_cookie
def finance_page(request):
    """Request Finance: calculator plus the two-step lead form (posts to the JSON APIs)."""
    return render(request, "finance.html", {
        "provinces": PROVINCES,
        "equipment_types": EQUIPMENT_TYPES,
        "prefill_equipment": _prefill(request, "equipment", EQUIPMENT_TYPES),
        "prefill_origin": _prefill(request, "origin", ORIGINS),
        "prefill_source": SOURCE_RE.sub("", (request.GET.get("source") or "")[:60]) or "finance_page",
        "guides_for_finance": GUIDES,
    })


@ensure_csrf_cookie
def buyers_pack_page(request):
    return render(request, "buyers_pack.html", {"guides": GUIDES})


def credits_page(request):
    return render(request, "credits.html", {"credits": IMAGE_CREDITS})


@require_GET
def robots_txt(request):
    lines = [
        "User-agent: *",
        "Disallow: /admin/",
        "Disallow: /api/",
        "",
        f"Sitemap: {settings.SITE_URL}{reverse('sitemap')}",
        "",
    ]
    return HttpResponse("\n".join(lines), content_type="text/plain; charset=utf-8")


def articles_api(request):
    articles = list(Article.objects.values())
    return JsonResponse({"count": len(articles), "articles": articles})


@staff_member_required
@require_GET
def leads_api(request):
    """Lead data is personal information (POPIA): staff only."""
    leads = list(FinanceLead.objects.values())
    return JsonResponse({"count": len(leads), "leads": leads})


# --- helpers ---------------------------------------------------------------

def _parse_json(request):
    try:
        data = json.loads(request.body.decode("utf-8") or "{}")
    except (UnicodeDecodeError, json.JSONDecodeError):
        return None
    return data if isinstance(data, dict) else None


def _text(data, key, max_len):
    value = data.get(key, "")
    if not isinstance(value, str):
        value = "" if value is None else str(value)
    return value.strip()[:max_len]


def _choice(data, key, allowed, errors, label, required=True):
    value = _text(data, key, 64)
    if not value and not required:
        return ""
    if value not in allowed:
        errors[key] = f"Please choose a valid {label}."
    return value


def _strict_true(data, key):
    return data.get(key) is True


def _clean_source(data, default):
    value = SOURCE_RE.sub("", _text(data, "source", 120))
    return value or default


def _bad(errors, status=400):
    return JsonResponse({"ok": False, "errors": errors}, status=status)


def _is_spam(data):
    # Hidden honeypot field: real visitors never fill it in.
    return bool(_text(data, "website", 200))


def compute_lead_grade(lead):
    """Lead grade used to prioritise enquiries (Hot / Warm / Cold)."""
    score = 0
    if lead.price_band in ("R750k to R2m", "Over R2m"):
        score += 2
    elif lead.price_band == "R250k to R750k":
        score += 1
    if lead.timeline in ("Within 1 month", "1 to 3 months"):
        score += 2
    elif lead.timeline == "3 to 6 months":
        score += 1
    if lead.entity_type in ("Company or CC", "Trust"):
        score += 1
    if lead.deposit_available == "Yes":
        score += 2
    if lead.statements_ready == "Yes":
        score += 1
    if lead.years_trading in ("5+ years", "2 to 5 years"):
        score += 1
    if score >= 6:
        return "Hot"
    if score >= 3:
        return "Warm"
    return "Cold"


def _new_lead_ref():
    return f"HR-{timezone.localdate():%Y}-{secrets.token_hex(3).upper()}"


def _admin_change_url(obj):
    path = reverse(
        f"admin:{obj._meta.app_label}_{obj._meta.model_name}_change",
        args=[obj.pk],
    )
    return f"{settings.SITE_URL.rstrip('/')}{path}"


def _notify_owner(subject, lines, log_ref):
    """Email the site owner. A failed send is logged and never raised."""
    recipients = list(settings.LEAD_ALERT_TO)
    if not recipients:
        return
    try:
        send_mail(subject, "\n".join(lines), settings.DEFAULT_FROM_EMAIL, recipients)
    except Exception:
        logger.exception("Could not send lead alert (%s)", log_ref)


def _notify_new_finance_lead(lead):
    # POPIA: name, equipment, province, price band, timeline, and the admin link only.
    if not settings.LEAD_ALERT_TO:
        return
    try:
        lines = [
            f"Name: {lead.name}",
            f"Equipment: {lead.equipment_type}",
            f"Province: {lead.province}",
            f"Price band: {lead.price_band}",
            f"Timeline: {lead.timeline}",
            "",
            _admin_change_url(lead),
        ]
    except Exception:
        logger.exception("Could not build finance lead alert (%s)", lead.lead_ref)
        return
    _notify_owner(f"New finance enquiry {lead.lead_ref}", lines, lead.lead_ref)


def _notify_new_buyers_pack_signup(signup):
    # POPIA: name, equipment interest, and the admin link only.
    if not settings.LEAD_ALERT_TO:
        return
    try:
        lines = [
            f"Name: {signup.name}",
            f"Equipment: {signup.interest}",
            "",
            _admin_change_url(signup),
        ]
    except Exception:
        logger.exception("Could not build Buyer's Pack alert (%s)", signup.pk)
        return
    _notify_owner("New Buyer's Pack signup", lines, f"buyers-pack:{signup.pk}")


def _lead_payload(lead):
    return {
        "id": lead.lead_ref,
        "created_at": lead.created_at_display,
        "name": lead.name,
        "mobile": lead.mobile,
        "whatsapp_ok": lead.whatsapp_ok,
        "email": lead.email,
        "province": lead.province,
        "equipment_type": lead.equipment_type,
        "machine_details": lead.machine_details,
        "origin": lead.origin,
        "price_band": lead.price_band,
        "timeline": lead.timeline,
        "entity_type": lead.entity_type,
        "consent_share": lead.consent_share,
        "consent_marketing": lead.consent_marketing,
        "consent_text_version": lead.consent_text_version,
        "consent_timestamp": lead.consent_timestamp,
        "years_trading": lead.years_trading,
        "turnover_band": lead.turnover_band,
        "deposit_available": lead.deposit_available,
        "specific_quote_link": lead.specific_quote_link,
        "statements_ready": lead.statements_ready,
        "grade": lead.grade,
        "status": lead.status,
        "source": lead.source,
    }


# --- Request Finance: step 1 -------------------------------------------------

@require_POST
def create_lead_api(request):
    data = _parse_json(request)
    if data is None:
        return _bad({"form": "We couldn't read that submission. Please refresh the page and try again."})
    if _is_spam(data):
        return _bad({"form": "Submission rejected."})

    errors = {}
    name = _text(data, "name", 180)
    if len(name) < 2:
        errors["name"] = "Please enter your full name (and farm or company name)."

    mobile_raw = _text(data, "mobile", 40)
    mobile_digits = re.sub(r"[\s\-()]", "", mobile_raw)
    if not MOBILE_RE.match(mobile_digits):
        errors["mobile"] = "Please enter a valid mobile number, e.g. 082 555 0199 or +27 82 555 0199."

    email = _text(data, "email", 254)
    try:
        validate_email(email)
    except ValidationError:
        errors["email"] = "Please enter a valid email address."

    province = _choice(data, "province", PROVINCES, errors, "province")
    equipment = _choice(data, "equipment_type", EQUIPMENT_TYPES, errors, "equipment category")
    origin = _choice(data, "origin", ORIGINS, errors, "machine origin")
    price_band = _choice(data, "price_band", PRICE_BANDS, errors, "price band")
    timeline = _choice(data, "timeline", TIMELINES, errors, "timeline")
    entity = _choice(data, "entity_type", ENTITY_TYPES, errors, "entity type")
    details = _text(data, "machine_details", 255)

    if not _strict_true(data, "consent_share"):
        errors["consent_share"] = (
            "We need your POPIA consent to share your enquiry with a finance broker. "
            "Please tick the required consent box."
        )

    if errors:
        return _bad(errors)

    now = timezone.localtime()
    lead = FinanceLead(
        created_at_display=now.strftime("%Y-%m-%d %H:%M SAST (UTC+2)"),
        name=name,
        mobile=mobile_raw,
        whatsapp_ok=_strict_true(data, "whatsapp_ok"),
        email=email,
        province=province,
        equipment_type=equipment,
        machine_details=details or f"Standard {equipment}",
        origin=origin,
        price_band=price_band,
        timeline=timeline,
        entity_type=entity,
        consent_share=True,
        consent_marketing=_strict_true(data, "consent_marketing"),
        consent_text_version=CONSENT_TEXT_VERSION,
        consent_timestamp=now.isoformat(timespec="seconds"),
        years_trading="Not provided yet",
        turnover_band="Not provided yet",
        deposit_available="Not sure",
        statements_ready="Not yet",
        status="new",
        source=_clean_source(data, "direct_nav_tab"),
    )
    lead.grade = compute_lead_grade(lead)
    for _ in range(5):
        lead.lead_ref = _new_lead_ref()
        try:
            lead.save()
            break
        except IntegrityError:
            continue
    else:
        return _bad({"form": "Please try again in a moment."}, status=500)

    # Remember which lead this browser created so step 2 can only update it.
    request.session[SESSION_LEAD_KEY] = lead.pk
    _notify_new_finance_lead(lead)
    return JsonResponse({"ok": True, "lead_ref": lead.lead_ref, "grade": lead.grade,
                         "lead": _lead_payload(lead)}, status=201)


# --- Request Finance: step 2 -------------------------------------------------

@require_POST
def lead_step2_api(request):
    data = _parse_json(request)
    if data is None:
        return _bad({"form": "We couldn't read that submission. Please refresh the page and try again."})

    lead_id = request.session.get(SESSION_LEAD_KEY)
    lead = FinanceLead.objects.filter(pk=lead_id).first() if lead_id else None
    if lead is None:
        return _bad({"form": "Please submit Step 1 first (your session may have expired)."}, status=409)

    errors = {}
    years = _choice(data, "years_trading", YEARS_TRADING, errors, "years trading option")
    turnover = _choice(data, "turnover_band", TURNOVER_BANDS, errors, "turnover band")
    deposit = _choice(data, "deposit_available", DEPOSIT_OPTIONS, errors, "deposit option")
    statements = _choice(data, "statements_ready", STATEMENTS_OPTIONS, errors, "statements option")
    quote = _text(data, "specific_quote_link", 255)
    if errors:
        return _bad(errors)

    lead.years_trading = years
    lead.turnover_band = turnover
    lead.deposit_available = deposit
    lead.statements_ready = statements
    lead.specific_quote_link = quote
    lead.status = "qualified"
    lead.step2_completed = True
    lead.grade = compute_lead_grade(lead)
    lead.save()
    return JsonResponse({"ok": True, "lead_ref": lead.lead_ref, "grade": lead.grade,
                         "lead": _lead_payload(lead)})


# --- Free Buyer's Pack -------------------------------------------------------

@require_POST
def buyers_pack_api(request):
    data = _parse_json(request)
    if data is None:
        return _bad({"form": "We couldn't read that submission. Please refresh the page and try again."})
    if _is_spam(data):
        return _bad({"form": "Submission rejected."})

    errors = {}
    name = _text(data, "name", 120)
    if len(name) < 2:
        errors["name"] = "Please enter your first name."
    email = _text(data, "email", 254)
    try:
        validate_email(email)
    except ValidationError:
        errors["email"] = "Please enter a valid email address."
    interest = _choice(data, "interest", BP_INTERESTS, errors, "machinery interest")
    if not _strict_true(data, "consent"):
        errors["consent"] = "Please tick the POPIA consent box so we can email you the Buyer's Pack."
    if errors:
        return _bad(errors)

    signup = BuyersPackSignup.objects.create(
        name=name,
        email=email,
        interest=interest,
        consent_marketing=True,
        consent_text_version=CONSENT_TEXT_VERSION,
        consent_timestamp=timezone.now(),
        source=_clean_source(data, "buyers_pack_tab"),
    )
    _notify_new_buyers_pack_signup(signup)
    return JsonResponse({"ok": True, "id": signup.pk, "email": signup.email, "interest": signup.interest},
                        status=201)
