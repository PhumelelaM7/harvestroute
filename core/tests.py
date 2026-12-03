import json
import smtplib
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils.html import escape

from harvestroute.settings import email_backend

from .guides import CONSTRUCTION_SLUG, GUIDES, INSPECTION_SLUG, TRACTOR_SLUG
from .models import BuyersPackSignup, FinanceLead

PLAIN_STATIC = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"},
}
SITE = "https://harvestroute.pythonanywhere.com"


@override_settings(STORAGES=PLAIN_STATIC, SITE_URL=SITE, SECURE_SSL_REDIRECT=False)
class PageTests(TestCase):
    def test_public_pages_render(self):
        for name in ["landing", "guides_hub", "finance", "buyers_pack", "credits"]:
            with self.subTest(page=name):
                response = self.client.get(reverse(name))
                self.assertEqual(response.status_code, 200)
                self.assertContains(response, '<link rel="canonical"')

    def test_guide_pages_are_server_rendered_with_seo_tags(self):
        for guide in GUIDES:
            with self.subTest(guide=guide["slug"]):
                url = reverse("guide_detail", args=[guide["slug"]])
                response = self.client.get(url)
                self.assertEqual(response.status_code, 200)
                html = response.content.decode()
                self.assertIn(f"<title>{escape(guide['seo_title'])} | HarvestRoute</title>", html)
                self.assertIn(f'<link rel="canonical" href="{SITE}{url}"', html)
                self.assertIn('property="og:type" content="article"', html)
                self.assertIn('"@type": "Article"', html)
                self.assertIn('"@type": "Organization"', html)
                self.assertIn("<h1", html)
                # Checklist is in the HTML, not injected by JS. Ticks are saved in the browser.
                self.assertIn('data-checklist-key="%s"' % guide["checklist_key"], html)
                # The two import guides include the VAT tool. The inspection guide does not.
                if guide.get("vat_default_value") is not None:
                    self.assertIn("ITAC", html)
                    self.assertIn('id="ivat-value"', html)
                else:
                    self.assertNotIn('id="ivat-value"', html)
                # Retention: links to the other guides and the finance form
                self.assertIn(reverse("finance"), html)
                for other in GUIDES:
                    if other is not guide:
                        self.assertIn(reverse("guide_detail", args=[other["slug"]]), html)

    def test_unknown_guide_is_404(self):
        self.assertEqual(self.client.get("/guides/not-a-guide/").status_code, 404)

    def test_saved_leads_demo_is_gone(self):
        for name in ["landing", "guides_hub", "finance"]:
            self.assertNotContains(self.client.get(reverse(name)), "Saved Leads")

    def test_legacy_links_redirect(self):
        cases = {
            "/guides/?article=C2": reverse("guide_detail", args=[TRACTOR_SLUG]),
            "/guides/?article=c2": reverse("guide_detail", args=[TRACTOR_SLUG]),
            "/guides/?article=A2": reverse("guide_detail", args=[INSPECTION_SLUG]),
            "/guides/?article=a2": reverse("guide_detail", args=[INSPECTION_SLUG]),
            "/guides/?tab=finance": reverse("finance"),
            "/guides/?tab=buyers-pack": reverse("buyers_pack"),
            "/guides/?tab=leads": reverse("guides_hub"),
        }
        for old, new in cases.items():
            with self.subTest(old=old):
                response = self.client.get(old)
                self.assertEqual(response.status_code, 301)
                self.assertEqual(response["Location"], new)

    def test_search(self):
        response = self.client.get(reverse("guides_hub"), {"q": "TLB"})
        self.assertContains(response, reverse("guide_detail", args=[CONSTRUCTION_SLUG]))
        self.assertNotContains(response, 'href="%s"' % reverse("guide_detail", args=[TRACTOR_SLUG]) + '>Importing a used tractor')
        self.assertContains(response, 'name="robots" content="noindex, follow"')

    def test_used_tractor_inspection_guide(self):
        url = reverse("guide_detail", args=[INSPECTION_SLUG])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        html = response.content.decode()
        guide = next(g for g in GUIDES if g["slug"] == INSPECTION_SLUG)
        self.assertIn(f"<title>{escape(guide['seo_title'])} | HarvestRoute</title>", html)
        self.assertIn(f'<link rel="canonical" href="{SITE}{url}"', html)
        self.assertIn('property="og:type" content="article"', html)
        self.assertIn('"@type": "Article"', html)
        self.assertIn("General guide, not legal or tax advice", html)
        self.assertIn("needs a check by Xola before it is promoted", html)
        self.assertIn("Massey Ferguson 5710", html)
        self.assertIn("John Deere 6110M", html)
        self.assertIn("New Holland TT4.75", html)
        self.assertIn("Standerton", html)
        self.assertIn("R120,000", html)
        self.assertIn("stone cold", html)
        self.assertIn("1,800 rpm", html)
        self.assertIn("NATIS RC1", html)
        self.assertIn("Instalment Sale Agreement", html)
        self.assertIn('data-checklist-key="harvestroute_used_tractor_inspection_checklist_v1"', html)
        self.assertIn('data-item="ut-cold"', html)
        self.assertIn("equipment=Tractor", html)
        self.assertIn("origin=Used+in+SA", html)
        self.assertIn("source=guide_a2", html)
        self.assertNotIn('id="ivat-value"', html)

        hub = self.client.get(reverse("guides_hub"))
        self.assertContains(hub, url)
        self.assertContains(hub, guide["title"])

        found = self.client.get(reverse("guides_hub"), {"q": "hydraulics"})
        self.assertContains(found, '<h3><a href="%s">%s</a></h3>' % (url, guide["title"]))
        self.assertNotContains(found, '<h3><a href="%s">Importing a used tractor' % reverse("guide_detail", args=[TRACTOR_SLUG]))
        self.assertNotContains(found, '<h3><a href="%s">Importing construction' % reverse("guide_detail", args=[CONSTRUCTION_SLUG]))

        sitemap = self.client.get("/sitemap.xml")
        self.assertContains(sitemap, f"<loc>{SITE}/guides/{INSPECTION_SLUG}/</loc>")

        finance = self.client.get(reverse("finance"), {
            "equipment": "Tractor", "origin": "Used in SA", "source": "guide_a2",
        })
        self.assertContains(finance, '<option value="Tractor" selected>')
        self.assertContains(finance, '<option value="Used in SA" selected>')
        self.assertContains(finance, 'id="fin-source" value="guide_a2"')

    def test_finance_prefill_is_validated(self):
        response = self.client.get(reverse("finance"), {"equipment": "TLB / Earthmoving", "origin": "Imported from UK", "source": "guide_c3"})
        self.assertContains(response, '<option value="TLB / Earthmoving" selected>')
        self.assertContains(response, 'id="fin-source" value="guide_c3"')
        response = self.client.get(reverse("finance"), {"equipment": "<script>", "source": "<b>x"})
        self.assertNotContains(response, "<script>\"")
        self.assertContains(response, 'id="fin-source" value="bx"')


@override_settings(STORAGES=PLAIN_STATIC, SITE_URL=SITE)
class SeoFileTests(TestCase):
    def test_sitemap_lists_guides_on_public_domain(self):
        response = self.client.get("/sitemap.xml")
        self.assertEqual(response.status_code, 200)
        body = response.content.decode()
        for guide in GUIDES:
            self.assertIn(f"<loc>{SITE}/guides/{guide['slug']}/</loc>", body)
        self.assertIn(f"<loc>{SITE}/</loc>", body)
        self.assertNotIn("/api/", body)

    def test_robots_txt(self):
        response = self.client.get("/robots.txt")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "text/plain; charset=utf-8")
        body = response.content.decode()
        self.assertIn("Disallow: /admin/", body)
        self.assertIn(f"Sitemap: {SITE}/sitemap.xml", body)


@override_settings(STORAGES=PLAIN_STATIC)
class LeadApiTests(TestCase):
    def setUp(self):
        from django.test import Client
        self.client = Client(enforce_csrf_checks=True)

    def _csrf(self, page="finance"):
        self.client.get(reverse(page))
        return self.client.cookies["csrftoken"].value

    def test_finance_steps_with_csrf(self):
        token = self._csrf()
        payload = {
            "name": "Test Farmer", "mobile": "082 555 0199", "email": "test@example.com",
            "province": "Gauteng", "equipment_type": "TLB / Earthmoving", "origin": "Imported from UK",
            "price_band": "R750k to R2m", "timeline": "1 to 3 months", "entity_type": "Company or CC",
            "consent_share": True, "source": "guide_c3",
        }
        r = self.client.post(reverse("create_lead_api"), json.dumps(payload), content_type="application/json", HTTP_X_CSRFTOKEN=token)
        self.assertEqual(r.status_code, 201, r.content)
        self.assertEqual(FinanceLead.objects.get().source, "guide_c3")
        r = self.client.post(reverse("lead_step2_api"), json.dumps({
            "years_trading": "5+ years", "turnover_band": "R1m to R5m",
            "deposit_available": "Yes", "statements_ready": "Yes",
        }), content_type="application/json", HTTP_X_CSRFTOKEN=token)
        self.assertEqual(r.status_code, 200, r.content)
        self.assertTrue(FinanceLead.objects.get().step2_completed)

    def test_post_without_csrf_is_rejected(self):
        r = self.client.post(reverse("create_lead_api"), "{}", content_type="application/json")
        self.assertEqual(r.status_code, 403)

    def test_buyers_pack_signup(self):
        token = self._csrf("buyers_pack")
        r = self.client.post(reverse("buyers_pack_api"), json.dumps({
            "name": "Thabo", "email": "thabo@example.com", "interest": "TLBs & Earthmoving", "consent": True,
        }), content_type="application/json", HTTP_X_CSRFTOKEN=token)
        self.assertEqual(r.status_code, 201, r.content)
        self.assertEqual(BuyersPackSignup.objects.count(), 1)

    def test_leads_api_is_staff_only(self):
        r = self.client.get(reverse("leads_api"))
        self.assertEqual(r.status_code, 302)
        get_user_model().objects.create_user("staff", password="x-test-pass-123", is_staff=True)
        self.client.login(username="staff", password="x-test-pass-123")
        self.assertEqual(self.client.get(reverse("leads_api")).status_code, 200)


ALERT_TO = ["owner@example.com", "desk@example.com"]
VISITOR_EMAIL = "visitor.secret@example.com"
VISITOR_MOBILE = "082 555 0199"
FROM_EMAIL = "mailbox@example.co.za"


@override_settings(
    STORAGES=PLAIN_STATIC,
    SITE_URL=SITE,
    LEAD_ALERT_TO=ALERT_TO,
    DEFAULT_FROM_EMAIL=FROM_EMAIL,
)
class LeadAlertEmailTests(TestCase):
    def setUp(self):
        from django.test import Client
        self.client = Client(enforce_csrf_checks=True)

    def _csrf(self, page="finance"):
        self.client.get(reverse(page))
        return self.client.cookies["csrftoken"].value

    def _finance_payload(self):
        return {
            "name": "Test Farmer",
            "mobile": VISITOR_MOBILE,
            "email": VISITOR_EMAIL,
            "province": "Gauteng",
            "equipment_type": "TLB / Earthmoving",
            "origin": "Imported from UK",
            "price_band": "R750k to R2m",
            "timeline": "1 to 3 months",
            "entity_type": "Company or CC",
            "consent_share": True,
            "source": "guide_c3",
        }

    def _post_json(self, url_name, payload, token):
        return self.client.post(
            reverse(url_name),
            json.dumps(payload),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=token,
        )

    def _assert_alert_omits_visitor_contact(self, message):
        text = message.subject + "\n" + message.body
        self.assertNotIn(VISITOR_EMAIL, text)
        self.assertNotIn(VISITOR_MOBILE, text)
        self.assertNotIn("0825550199", text)

    def test_new_finance_lead_queues_one_alert(self):
        response = self._post_json("create_lead_api", self._finance_payload(), self._csrf())
        self.assertEqual(response.status_code, 201, response.content)
        self.assertEqual(len(mail.outbox), 1)
        message = mail.outbox[0]
        lead = FinanceLead.objects.get()
        self.assertEqual(message.to, ALERT_TO)
        self.assertEqual(message.from_email, FROM_EMAIL)
        self.assertIn(lead.lead_ref, message.subject)
        self.assertIn("Name: Test Farmer", message.body)
        self.assertIn("Equipment: TLB / Earthmoving", message.body)
        self.assertIn("Province: Gauteng", message.body)
        self.assertIn("Price band: R750k to R2m", message.body)
        self.assertIn("Timeline: 1 to 3 months", message.body)
        self.assertIn(f"{SITE}/admin/core/financelead/{lead.pk}/change/", message.body)
        self._assert_alert_omits_visitor_contact(message)

    def test_step2_update_does_not_send_another_alert(self):
        token = self._csrf()
        created = self._post_json("create_lead_api", self._finance_payload(), token)
        self.assertEqual(created.status_code, 201, created.content)
        updated = self._post_json("lead_step2_api", {
            "years_trading": "5+ years",
            "turnover_band": "R1m to R5m",
            "deposit_available": "Yes",
            "statements_ready": "Yes",
        }, token)
        self.assertEqual(updated.status_code, 200, updated.content)
        self.assertTrue(FinanceLead.objects.get().step2_completed)
        self.assertEqual(len(mail.outbox), 1)

    @override_settings(LEAD_ALERT_TO=[])
    def test_no_alert_when_recipient_unset(self):
        response = self._post_json("create_lead_api", self._finance_payload(), self._csrf())
        self.assertEqual(response.status_code, 201, response.content)
        self.assertEqual(FinanceLead.objects.count(), 1)
        signup = self._post_json("buyers_pack_api", {
            "name": "Thabo",
            "email": VISITOR_EMAIL,
            "interest": "TLBs & Earthmoving",
            "consent": True,
        }, self._csrf("buyers_pack"))
        self.assertEqual(signup.status_code, 201, signup.content)
        self.assertEqual(BuyersPackSignup.objects.count(), 1)
        self.assertEqual(mail.outbox, [])

    def test_send_failure_does_not_break_response(self):
        with patch("core.views.send_mail", side_effect=smtplib.SMTPException("relay denied")):
            with self.assertLogs("core.views", level="ERROR") as logs:
                response = self._post_json("create_lead_api", self._finance_payload(), self._csrf())
        self.assertEqual(response.status_code, 201, response.content)
        self.assertTrue(response.json()["ok"])
        lead = FinanceLead.objects.get()
        self.assertEqual(lead.email, VISITOR_EMAIL)
        self.assertEqual(lead.mobile, VISITOR_MOBILE)
        self.assertEqual(mail.outbox, [])
        logged = "\n".join(logs.output)
        self.assertIn("Could not send lead alert", logged)
        self.assertIn(lead.lead_ref, logged)
        self.assertNotIn(VISITOR_EMAIL, logged)
        self.assertNotIn(VISITOR_MOBILE, logged)

    def test_buyers_pack_signup_queues_one_alert(self):
        response = self._post_json("buyers_pack_api", {
            "name": "Thabo",
            "email": VISITOR_EMAIL,
            "interest": "TLBs & Earthmoving",
            "consent": True,
        }, self._csrf("buyers_pack"))
        self.assertEqual(response.status_code, 201, response.content)
        self.assertEqual(len(mail.outbox), 1)
        message = mail.outbox[0]
        signup = BuyersPackSignup.objects.get()
        self.assertEqual(message.to, ALERT_TO)
        self.assertEqual(message.from_email, FROM_EMAIL)
        self.assertEqual(message.subject, "New Buyer's Pack signup")
        self.assertIn("Name: Thabo", message.body)
        self.assertIn("Equipment: TLBs & Earthmoving", message.body)
        self.assertIn(f"{SITE}/admin/core/buyerspacksignup/{signup.pk}/change/", message.body)
        self._assert_alert_omits_visitor_contact(message)

    def test_console_backend_when_debug_and_no_smtp_host(self):
        console = "django.core.mail.backends.console.EmailBackend"
        smtp = "django.core.mail.backends.smtp.EmailBackend"
        self.assertEqual(email_backend(True, ""), console)
        self.assertEqual(email_backend(True, "   "), console)
        self.assertEqual(email_backend(True, None), console)
        self.assertEqual(email_backend(True, "smtp.example.com"), smtp)
        self.assertEqual(email_backend(False, ""), smtp)
