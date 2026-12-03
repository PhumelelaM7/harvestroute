"""
Guide registry for the server-rendered guide pages.

Each guide has its own crawlable URL (/guides/<slug>/), its own SEO metadata
and a checklist that is rendered in the HTML and ticked off in the browser
(ticks saved in localStorage by core/static/core/import_guide.js).

The article bodies live in templates/guides/body_<slug>.html.

NOTE FOR XOLA / CLEARING AGENT: these guides are general drafts. The two
import guides were written from public SARS, ITAC, NRCS and Department of
Agriculture pages and must be checked by Xola and a licensed clearing agent
before they are promoted. The used-tractor inspection guide is a draft taken
from article A2 and needs a check by Xola before it is promoted.
"""
from datetime import date

TRACTOR_SLUG = "importing-tractors-uk-to-south-africa"
CONSTRUCTION_SLUG = "importing-construction-machinery-uk-to-south-africa"
INSPECTION_SLUG = "used-tractor-inspection-checks"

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

# Checklist for draft article A2. Item ids are prefixed so they do not clash
# with the import guides. Ticks are stored under checklist_key below.
INSPECTION_CHECKLIST = [
    ("1. Do the recorded hours match the metal?", [
        ("ut-pedals", "Clutch and brake pedals checked. At 2,500 genuine hours the factory tread or original rubber pad should still have life. Steel corners worn smooth, or new rubber pads on a freshly painted pedal arm, are a warning."),
        ("ut-drawbar", "Drawbar and hitch pin hole checked for clevis ovaling. A round hole means moderate draft work. A hole worn 8 mm oval means thousands of hours pulling heavy trailed discs or chaser bins."),
        ("ut-links", "Lower link balls and stabiliser bars checked for heavy slap, welded repairs, or stripped lift-rod threads."),
        ("ut-seat", "Hour meter cross-checked against seat and steering wear, not only the number on the dash. Digital dashes can be swapped and mechanical cables can break."),
    ]),
    ("2. Cold start and crankcase blow-by", [
        ("ut-cold", "Seller asked to leave the tractor stone cold and not start it that morning. Exhaust manifold and engine block felt cold before the key is turned, so the start is a genuine cold start."),
        ("ut-smoke", "Exhaust watched on start-up. A brief puff of dark grey can be normal on mechanical injectors. Lingering blue smoke points to oil burning. Thick white eye-stinging smoke on a cold morning points to low compression or injector or coolant trouble."),
        ("ut-blowby", "Once at operating temperature, crankcase breather or oil filler cap checked for pulsing fumes or oil droplets. Heavy blow-by means cylinder or ring wear."),
    ]),
    ("3. Hydraulics and 3-point linkage, tested hot", [
        ("ut-hot", "Tractor run for at least 20 to 30 minutes so the transmission oil is hot and the backend casing is warm. Cold oil hides worn pump clearances."),
        ("ut-lift", "A heavy implement (plough, ripper, or a full pallet on forks) raised on the 3-point linkage at low idle. Shudder, groan, or no lift until 1,800 rpm means the hydraulic pump or priority valve needs attention."),
        ("ut-hold", "With the implement raised, linkage watched for 10 minutes with the engine off, or at idle for hiccuping: it drops an inch and jerks back up from leaking internal lift-cylinder seals."),
    ]),
    ("4. PTO (540 / 1,000 rpm) and the power shuttle", [
        ("ut-pto", "PTO engaged at low revs and listened to for chatter in the PTO clutch pack. With it disengaged, the PTO brake stops the shaft spinning cleanly."),
        ("ut-spline", "6-spline or 21-spline PTO shaft checked for twisted splines (a sign it was run on a heavy baler, mulcher, or slasher with a seized slip clutch)."),
        ("ut-shuttle", "Every gear range driven, and the forward/reverse power shuttle tested both cold and hot. Delay, a harsh bang, or creeping in neutral signals clutch-pack calibration or seal wear."),
    ]),
    ("5. 4WD front axle, kingpins and loader mounts", [
        ("ut-jack", "If the tractor has a front-end loader, or you are checking a TLB, the front axle was jacked off the ground before the wheel checks."),
        ("ut-kingpin", "Each front wheel rocked hard at 12 o'clock and 6 o'clock to check kingpin bushes and wheel bearings."),
        ("ut-pivot", "Centre axle pivot bush checked for excessive fore-and-aft play, and inner hub oil seals checked for weeping gear oil mixed with field dust."),
    ]),
    ("6. Paperwork, serial plates and finance", [
        ("ut-vin", "VIN or chassis number stamped into the cast iron frame matched to the riveted manufacturer serial plate, the NATIS RC1 registration certificate, and the bank settlement letter."),
        ("ut-settle", "If buying privately or through a smaller broker: written proof that any prior bank Instalment Sale Agreement has been settled in full, before funds are transferred."),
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
    {
        "slug": INSPECTION_SLUG,
        "code": "A2",
        "title": "Used tractor inspection checks before you pay",
        "seo_title": "Used Tractor Inspection Checks: Hours, Leaks, Hydraulics, PTO and Paperwork",
        "description": (
            "Six checks before you pay for a used tractor in South Africa: recorded hours, a cold start, "
            "hydraulics and the 3-point linkage, PTO and the shuttle, the front axle, and the VIN, NATIS RC1 and finance paperwork."
        ),
        "summary": (
            "A fresh coat of 2K green or red paint and new rear tyres can hide a R120,000 transmission rebuild. "
            "Take this six-point mechanical and paperwork inspection checklist to the yard before you pay a deposit."
        ),
        "category": "Farm machinery",
        "place": "South Africa",
        "machine": "Tractor",
        "finance_equipment": "Tractor",
        "finance_origin": "Used in SA",
        "image": "core/img/uk-farm-machinery-auction.webp",
        "image_alt": "Buyers gathered around used farm machinery at a farm machinery auction",
        "image_w": 1200,
        "image_h": 900,
        "read_time": "8 min read",
        "published": date(2026, 10, 20),
        "updated": date(2026, 10, 20),
        "keywords": (
            "used tractor inspection checks hours hour meter leaks hydraulics pto 3-point linkage "
            "cold start blow-by clutch drawbar vin natis rc1 paperwork instalment sale "
            "massey ferguson 5710 john deere 6110m new holland tt4 loader tlb kingpin"
        ),
        "checklist_key": "harvestroute_used_tractor_inspection_checklist_v1",
        "checklist": INSPECTION_CHECKLIST,
    },
]

GUIDES_BY_SLUG = {g["slug"]: g for g in GUIDES}
GUIDES_BY_CODE = {g["code"]: g for g in GUIDES}

# Old article codes from the previous single-page site, mapped to new pages.
LEGACY_ARTICLE_REDIRECTS = {"C2": TRACTOR_SLUG, "A2": INSPECTION_SLUG}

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
