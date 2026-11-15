"""
Guide registry for the server-rendered guide pages.

Each guide has its own crawlable URL (/guides/<slug>/), its own SEO metadata
and a checklist that is rendered in the HTML and ticked off in the browser
(ticks saved in localStorage by core/static/core/import_guide.js).

The article bodies live in templates/guides/body_<slug>.html.

NOTE FOR XOLA / CLEARING AGENT: both guides are general drafts written from
public SARS, ITAC, NRCS and Department of Agriculture pages. They must be
checked by Xola and a licensed clearing agent before they are promoted.
"""
from datetime import date

TRACTOR_SLUG = "importing-tractors-uk-to-south-africa"
CONSTRUCTION_SLUG = "importing-construction-machinery-uk-to-south-africa"

# Checklist item ids for the tractor guide match the original C2 guide, so
# visitors keep any ticks saved under "harvestroute_import_checklist_v1".
TRACTOR_CHECKLIST = [
    ("1. Export from the UK", [
        ("uk-seller", "Seller's invoice and proof of ownership received from the UK seller (keep copies for SARS and the financier)."),
        ("uk-inspect", "Machine inspected (photos, hour meter, serial/VIN plate) before paying the balance."),
        ("uk-forwarder", "UK freight forwarder appointed to handle the UK export declaration and RoRo / container booking to Durban."),
    ]),
    ("2. Permits before shipping", [
        ("itac-sars-reg", "Importing entity registered with SARS as an importer (customs client number)."),
        ("itac-permit", "ITAC import permit for used goods (form IE461) applied for and granted BEFORE the machine ships."),
        ("tariff", "Clearing agent has confirmed the exact SARS tariff heading and duty rate from the machine's spec sheet."),
    ]),
    ("3. Cleaning & plant health", [
        ("clean", "Tractor steam-cleaned: no soil, seeds or plant material on tyres, chassis, radiator or cab floor."),
        ("phyto", "Cleaning / phytosanitary certificate timed close to the shipping date (use the 14-day window check in Step 3)."),
    ]),
    ("4. Shipping", [
        ("ship-docs", "Bill of lading, commercial invoice, packing list and marine insurance received from the forwarder."),
    ]),
    ("5. Customs clearance in Durban", [
        ("agent", "Licensed SA clearing agent appointed and sent all documents before the vessel arrives."),
        ("vat-paid", "Duty (if any) and 15% import VAT paid to SARS; release notice received."),
        ("collect", "Collection or transport from Durban port arranged quickly to limit storage charges."),
    ]),
    ("6. After arrival", [
        ("natis", "If the tractor will be driven on public roads: NRCS Letter of Authority, then NATIS registration and licensing."),
        ("vat-claim", "If VAT-registered: import VAT documents given to your accountant to claim as input tax."),
    ]),
]

CONSTRUCTION_CHECKLIST = [
    ("1. Choose and check the machine in the UK", [
        ("cm-spec", "Make, model, year, hours and serial number confirmed in writing, with photos of the serial plate and hour meter."),
        ("cm-inspect", "Independent inspection or video walk-around done: undercarriage or tyres, pins and bushes, hydraulics, slew ring, engine start from cold."),
        ("cm-title", "Proof of ownership received and the machine checked against UK theft and finance records (for example its CESAR registration, where fitted)."),
        ("cm-invoice", "Commercial invoice from the seller showing the price, currency and the machine's serial number."),
    ]),
    ("2. Paperwork in South Africa before it ships", [
        ("cm-sars", "Importing person or company registered with SARS Customs as an importer."),
        ("cm-itac", "ITAC import permit for used goods (form IE461) granted BEFORE the machine ships."),
        ("cm-tariff", "Clearing agent has confirmed the SARS tariff heading and duty rate for this exact machine."),
        ("cm-nrcs", "If it will be driven on public roads: NRCS Letter of Authority requirements checked before buying."),
    ]),
    ("3. Cleaning", [
        ("cm-clean", "Machine pressure-washed: no soil, plant material or seeds on tracks, buckets, booms, radiators or cab floor."),
        ("cm-cleancert", "Cleaning or inspection documents your forwarder and clearing agent require are issued and copied to the agent."),
    ]),
    ("4. Shipping to Durban", [
        ("cm-method", "Shipping method agreed with the forwarder: RoRo (driven or towed on) or flat-rack container for tracked or oversize machines."),
        ("cm-docs", "Bill of lading, packing list, marine insurance and the invoice sent to the SA clearing agent as soon as it sails."),
    ]),
    ("5. Customs clearance and collection", [
        ("cm-entry", "Clearing agent lodges the customs declaration with the ITAC permit and supporting documents."),
        ("cm-vat", "Duty (if any) and 15% import VAT paid to SARS; release notice received."),
        ("cm-transport", "Abnormal-load or low-bed transport from Durban to site booked, so the machine does not wait in port storage."),
    ]),
    ("6. On site", [
        ("cm-natis", "If road-going: NRCS Letter of Authority, then NATIS registration and licensing at your registering authority."),
        ("cm-vatclaim", "If VAT-registered: release documents and VAT payment proof given to your accountant to claim input tax."),
        ("cm-service", "First service done and a local parts and service source lined up for the make."),
    ]),
]

GUIDES = [
    {
        "slug": TRACTOR_SLUG,
        "code": "C2",
        "title": "Importing a used tractor from the UK to South Africa",
        "seo_title": "Importing a Used Tractor from the UK to South Africa: Steps, VAT & Checklist",
        "description": (
            "Step-by-step guide to buying a used tractor in the UK and shipping it to Durban: "
            "SARS importer registration, the ITAC used-goods permit, cleaning, import VAT and NATIS. "
            "Includes a checklist and an import VAT calculator."
        ),
        "summary": (
            "Buying a used tractor in the UK and shipping it through Durban? Follow the steps in order: "
            "UK purchase and export, SARS and ITAC paperwork, cleaning, customs clearance, import VAT and registration."
        ),
        "category": "Farm machinery",
        "machine": "Tractor",
        "finance_equipment": "Tractor",
        "image": "core/img/compact-tractor-loader.webp",
        "image_alt": "Red compact tractor with a front loader parked on a paved yard",
        "image_w": 1200,
        "image_h": 675,
        "read_time": "8 min read",
        "published": date(2026, 11, 14),
        "updated": date(2026, 11, 14),
        "keywords": "tractor compact tractor farm agri agriculture massey ferguson john deere kubota import uk durban itac sars vat natis phytosanitary",
        "checklist_key": "harvestroute_import_checklist_v1",
        "checklist": TRACTOR_CHECKLIST,
        "show_phyto_check": True,
        "vat_default_value": 250000,
    },
    {
        "slug": CONSTRUCTION_SLUG,
        "code": "C3",
        "title": "Importing construction machinery from the UK to South Africa",
        "seo_title": "Importing Excavators, TLBs & Loaders from the UK to South Africa: Guide & Checklist",
        "description": (
            "How to import a used excavator, TLB (backhoe loader) or wheel loader from the UK to South Africa: "
            "ITAC permit, SARS clearance and import VAT, cleaning, RoRo vs flat-rack shipping to Durban, "
            "and NRCS / NATIS for road-going plant."
        ),
        "summary": (
            "Excavators, TLBs (backhoe loaders), wheel loaders and similar plant: what to check in the UK, "
            "the SA permits to get first, shipping to Durban, customs and VAT, and getting road-going machines registered."
        ),
        "category": "Construction plant",
        "machine": "Excavators, TLBs and loaders",
        "finance_equipment": "TLB / Earthmoving",
        "image": "core/img/tracked-excavator.webp",
        "image_alt": "Yellow JCB tracked excavator digging on a building site",
        "image_w": 1200,
        "image_h": 900,
        "read_time": "9 min read",
        "published": date(2026, 11, 14),
        "updated": date(2026, 11, 14),
        "keywords": "construction plant earthmoving excavator digger tlb backhoe loader jcb 3cx wheel loader bulldozer skid steer import uk durban itac sars vat nrcs natis roro flat rack",
        "checklist_key": "harvestroute_construction_checklist_v1",
        "checklist": CONSTRUCTION_CHECKLIST,
        "show_phyto_check": False,
        "vat_default_value": 600000,
    },
]

GUIDES_BY_SLUG = {g["slug"]: g for g in GUIDES}
GUIDES_BY_CODE = {g["code"]: g for g in GUIDES}

# Old article codes from the previous single-page site, mapped to new pages.
LEGACY_ARTICLE_REDIRECTS = {"C2": TRACTOR_SLUG}

# Extra search words, so landing-page searches like "TLB" or "finance" land well.
SEARCH_SYNONYMS = {
    "digger": "excavator",
    "backhoe": "tlb",
    "jcb": "tlb",
    "earthmoving": "excavator",
    "plant": "construction",
    "farm": "tractor",
    "agri": "tractor",
}


def search_guides(query):
    """Very small keyword search over the guides. Returns (matches, query_words)."""
    words = [w for w in "".join(c if c.isalnum() else " " for c in query.lower()).split() if len(w) > 1]
    words = [SEARCH_SYNONYMS.get(w, w) for w in words]
    if not words:
        return list(GUIDES), words
    matches = []
    for guide in GUIDES:
        haystack = " ".join([guide["title"], guide["summary"], guide["keywords"], guide["category"]]).lower()
        if any(w in haystack for w in words):
            matches.append(guide)
    return matches, words


def other_guides(slug):
    return [g for g in GUIDES if g["slug"] != slug]
