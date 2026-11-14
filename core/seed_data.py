# -*- coding: utf-8 -*-
"""
Seed data for HarvestRoute Phase 1 Prototype (Tony in Cape Town & Xola in the UK).
Based on /workspace/harvestroute_phase1_plan.md and /workspace/xola_voice_notes_transcript.md.
"""

ARTICLES = [
    {
        "id": 1,
        "code": "D1",
        "priority_badge": "★1 Priority",
        "priority_rank": 1,
        "title": "Equipment finance explained for SA farmers: instalment sale, lease and rental, in plain English",
        "slug": "equipment-finance-explained-sa-farmers-instalment-sale-lease-rental",
        "category": "Equipment Finance",
        "reader": "Farmer, Contractor (F, C)",
        "intent": "Info / Compare",
        "read_time": "7 min read",
        "default_machine_type": "Tractor",
        "default_origin": "Used in SA",
        "last_checked": "20 October 2026",
        "summary": "Buying a Massey Ferguson 5710, a John Deere 6110M, or a used JCB 3CX TLB without draining your working capital? Here is how Instalment Sale Agreements (ISA), finance leases, and operating rentals actually work in South Africa—including deposits, seasonal repayments, and National Credit Act rules.",
        "models_mentioned": ["Massey Ferguson 5710", "John Deere 6110M", "JCB 3CX Eco", "New Holland TD5.90"],
        "key_takeaways": [
            "Instalment Sale Agreement (ISA) is the standard structure for SA farm & plant buyers who want ownership at the end of the term and upfront VAT recovery (if VAT-registered).",
            "Expect a 10%–25% deposit on clean SA-sourced machines; used imports or older plant often need 25%–40% or must already be landed and cleared in SA.",
            "Ask for seasonal repayment structures (quarterly or bi-annual) if your cash flow follows maize, citrus, wine, or cane harvests rather than monthly plant-hire invoices.",
            "National Credit Act (NCA) scope depends on whether you buy as an individual or a juristic person (Company, CC, or Trust) and the transaction/turnover thresholds."
        ],
        "body_html": """
            <p class="lead-para">If you are looking at a clean 3,000-hour <strong>Massey Ferguson 5710</strong> on a dealer floor in Bothaville or a <strong>JCB 3CX Eco</strong> TLB for a civils contract in Gauteng, paying cash rarely makes sense. Cash is for seed, diesel, fertiliser, and wages. The machine itself should pay for its keep over 36 to 60 months.</p>

            <p>Yet most finance guides written by banks read like legal contracts. Below is the plain-English breakdown of the three main equipment finance structures used in South Africa, what brokers actually look for, and the questions to ask before you sign a quote.</p>

            <h3>1. The Big Three Structures: Instalment Sale vs Lease vs Rental</h3>
            <div class="table-wrap">
                <table class="article-table">
                    <thead>
                        <tr>
                            <th>Feature</th>
                            <th>Instalment Sale Agreement (ISA)</th>
                            <th>Finance Lease</th>
                            <th>Operating Rental</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr>
                            <td><strong>Who owns the machine during the term?</strong></td>
                            <td>The financier holds title as security until the final instalment (and any balloon) is paid.</td>
                            <td>The financier owns the machine; you lease the right to use it for an agreed period.</td>
                            <td>The rental company or financier owns it throughout.</td>
                        </tr>
                        <tr>
                            <td><strong>What happens at the end?</strong></td>
                            <td>Ownership passes to your farm/company automatically upon final payment.</td>
                            <td>Usually offers an option to extend, return, or purchase at an agreed residual value.</td>
                            <td>You hand the machine back or upgrade to a newer unit.</td>
                        </tr>
                        <tr>
                            <td><strong>VAT treatment (confirm with your accountant)</strong></td>
                            <td>VAT is capitalised on the full invoice upfront; VAT-registered farmers/contractors typically claim full input VAT in their next VAT201 period.</td>
                            <td>Usually treated similarly to an ISA under SA tax rules, depending on lease wording.</td>
                            <td>VAT is charged monthly on each rental invoice as an operating expense.</td>
                        </tr>
                        <tr>
                            <td><strong>Best suited for</strong></td>
                            <td>Long-life core fleet: 75–150 hp tractors, TLBs, trailers, hammer/roller mills you will keep for 7–12 years.</td>
                            <td>High-hour replacement fleet where you rotate machines every 4–5 years.</td>
                            <td>Short-term seasonal peaks or specialised harvesters with heavy maintenance risk.</td>
                        </tr>
                    </tbody>
                </table>
            </div>

            <h3>2. New vs Used vs Imported: What Financiers Will (and Won't) Fund</h3>
            <p>South African commercial equipment financiers love assets with predictable resale value and a clear NATIS / serial trail:</p>
            <ul>
                <li><strong>New or late-model Used in SA (under 5–7 years old / under 5,000 hours):</strong> Easiest to place. Mainstream agricultural desks and specialist brokers can often structure 10%–20% deposits over 48 to 60 months on mainline brands (John Deere, Massey Ferguson, New Holland, Kubota, Case IH, JCB, Bell).</li>
                <li><strong>Older Used Machines (7–10 years old):</strong> Still possible through specialist asset-finance brokers, provided the machine comes from an approved dealer, passes an independent valuation/inspection, and you put down a larger deposit (typically 20%–35%) over a shorter term (24–36 months).</li>
                <li><strong>Imported Used Machinery from the UK:</strong> Most SA banks will <em>not</em> release funds directly to an overseas seller while a tractor is still sitting on a farm in Yorkshire. Typically, you either need bridging/import facilities, a dealer partner who lands the machine in Durban/Cape Town first, or unencumbered machines already on your SA farm against which you can refinance/release capital.</li>
            </ul>

            <h3>3. Seasonal vs Monthly Repayments</h3>
            <p>If you run a plant-hire TLB or haulage tractor on monthly contracts, standard <strong>monthly debit orders</strong> match your income. If you are a dryland grain farmer in the Free State or a citrus grower in Limpopo, monthly instalments in November and December can strangle your planting budget. Always ask your broker whether the lender offers <strong>quarterly, bi-annual, or harvest-linked structures</strong>.</p>

            <div class="callout-box callout-legal">
                <h4>⚖️ Company, Trust or Individual: Does the National Credit Act (NCA) Apply?</h4>
                <p>Under <strong>Section 4 of the National Credit Act (Act 34 of 2005)</strong> and the National Credit Regulator (NCR) threshold rules:</p>
                <ul>
                    <li>The NCA <strong>does not apply</strong> where the consumer/borrower is a <strong>juristic person</strong> (a Pty Ltd company, Close Corporation, or Trust with three or more trustees / a corporate trustee) whose asset value or annual turnover is <strong>R1 million or more</strong> at the time the agreement is made.</li>
                    <li>The NCA also <strong>does not apply</strong> to a <strong>"large agreement"</strong> (credit transaction of <strong>R250,000 or more</strong>) where the consumer is a juristic person whose asset value and annual turnover are below R1 million.</li>
                    <li>The NCA <strong>does apply</strong> when you borrow in your personal capacity as an <strong>individual or sole proprietor</strong>.</li>
                </ul>
                <p class="source-note"><em>General information only, not legal or tax advice. Last checked: 20 October 2026. Official sources: <a href="https://www.acts.co.za/national-credit/4__application_of_act" target="_blank" rel="noopener">National Credit Act s4 (acts.co.za)</a> &amp; <a href="https://www.thedtic.gov.za/wp-content/uploads/NCR-PC-Trade-SC-Finance.pdf" target="_blank" rel="noopener">NCR Parliamentary Threshold Briefing</a>. Always confirm your specific transaction structure with a registered finance broker or legal adviser.</em></p>
            </div>
        """
    },
    {
        "id": 2,
        "code": "D2",
        "priority_badge": "★2 Priority",
        "priority_rank": 2,
        "title": "What documents do financiers ask for? Your equipment finance checklist",
        "slug": "what-documents-financiers-ask-for-equipment-finance-checklist",
        "category": "Equipment Finance",
        "reader": "Farmer, Contractor (F, C)",
        "intent": "Action",
        "read_time": "6 min read",
        "default_machine_type": "TLB / Earthmoving",
        "default_origin": "Used in SA",
        "last_checked": "20 October 2026",
        "summary": "The #1 reason good tractor and TLB deals fall through—or get bought by someone else while you wait—is an incomplete credit pack. Tick through this practical SA financier checklist before you submit an application.",
        "models_mentioned": ["Bell 315SL", "CAT 428", "John Deere 5075E", "Massey Ferguson 4708"],
        "key_takeaways": [
            "Have your last 6 months business bank statements (PDF directly from online banking) and latest signed Annual Financial Statements ready before shopping.",
            "If your latest AFS is more than 6 months old, brokers will almost always ask for up-to-date interim Management Accounts.",
            "Ensure the dealer's pro-forma invoice states the exact year, recorded hours, VIN/chassis number, engine number, and whether the unit is NATIS-registered.",
            "At HarvestRoute, we never ask for ID numbers or bank statements in our 60-second Step 1 form—you share those directly with the matched broker."
        ],
        "body_html": """
            <p class="lead-para">When a clean 2020 <strong>Bell 315SL</strong> or <strong>John Deere 5075E</strong> comes onto the market at a fair price, it rarely sits on the dealer's yard for three weeks while you chase your accountant for last year's financials. Credit committees move fast when a file is complete on Day 1—and put half-baked applications at the bottom of the pile.</p>

            <p>Here is the exact checklist South African commercial equipment brokers and bank agricultural desks ask for. Tick the items below to check your readiness:</p>

            <h3>Interactive Pre-Application Document Checklist</h3>
            <div class="checklist-interactive">
                <div class="checklist-group">
                    <h4>A. Entity, FICA &amp; Compliance</h4>
                    <label class="check-item"><input type="checkbox" checked> <span><strong>CIPC Registration Documents (CoR14.3)</strong> (for a Pty Ltd or CC) or <strong>Trust Deed &amp; Master's Letters of Authority</strong> (for a Trust).</span></label>
                    <label class="check-item"><input type="checkbox" checked> <span><strong>Clear ID copies</strong> of all Directors, Members, or Trustees.</span></label>
                    <label class="check-item"><input type="checkbox"> <span><strong>Proof of Physical Address</strong> (utility bill, lease agreement, or municipal rates account under 3 months old) for both the business/farm and the directors.</span></label>
                    <label class="check-item"><input type="checkbox"> <span><strong>SARS Tax Compliance Status (TCS) PIN</strong> showing your tax and VAT affairs are in good standing.</span></label>
                </div>

                <div class="checklist-group">
                    <h4>B. Financial Track Record</h4>
                    <label class="check-item"><input type="checkbox"> <span><strong>Last 2 Years Signed Annual Financial Statements (AFS)</strong> — signed by both the accounting officer/auditor and the directors/trustees.</span></label>
                    <label class="check-item"><input type="checkbox"> <span><strong>Up-to-date Management Accounts</strong> (Income Statement &amp; Balance Sheet) if your latest financial year-end was more than 6 months ago.</span></label>
                    <label class="check-item"><input type="checkbox"> <span><strong>Last 6 Months Business Bank Statements</strong> (official PDF statements downloaded from your bank, not CSV exports).</span></label>
                    <label class="check-item"><input type="checkbox"> <span><strong>Personal Statement of Assets &amp; Liabilities (SAL)</strong> for each surety/director, plus a schedule of existing asset finance commitments.</span></label>
                </div>

                <div class="checklist-group">
                    <h4>C. Machine &amp; Commercial Motivation</h4>
                    <label class="check-item"><input type="checkbox"> <span><strong>Official Dealer Pro-Forma Invoice / Quote</strong> listing Make, Model, Year of Manufacture, Recorded Hours, Chassis/VIN Number, Engine Number, and VAT breakdown.</span></label>
                    <label class="check-item"><input type="checkbox"> <span><strong>4-Corner Machine Photos + Hour Meter &amp; Serial Plate Photos</strong> (essential for used tractors, TLBs, and harvesters).</span></label>
                    <label class="check-item"><input type="checkbox"> <span><strong>NATIS Registration Certificate (RC1)</strong> if the machine is road-registered in South Africa.</span></label>
                    <label class="check-item"><input type="checkbox"> <span><strong>Short Commercial Motivation / Offtake Proof:</strong> For contractors, attach your signed plant-hire contract, letter of intent, or site order. For farmers, note hectares planted, crop yields, or co-op/packhouse statements.</span></label>
                </div>
            </div>

            <div class="callout-box callout-info">
                <h4>🔒 Why HarvestRoute Doesn't Ask for Bank Statements or IDs on Our Form</h4>
                <p>In line with <strong>POPIA data-minimisation rules</strong> (and Meta's financial advertising policies), our <strong>Request Finance</strong> form only asks what you want to buy, your rough budget, and your timeline. Once we confirm your requirement on a quick 5-minute call, we introduce you directly to the right finance broker who collects your FICA and financial pack securely.</p>
                <p class="source-note"><em>Last checked: 20 October 2026. Reference: <a href="https://inforegulator.org.za/" target="_blank" rel="noopener">Information Regulator South Africa (POPIA Guidance)</a>.</em></p>
            </div>
        """
    },
    {
        "id": 3,
        "code": "C1",
        "priority_badge": "★3 Priority",
        "priority_rank": 3,
        "title": "Importing a used tractor from the UK to South Africa, step by step (SARS importer code & ITAC IE 461 permit)",
        "slug": "importing-used-tractor-uk-to-south-africa-step-by-step-sars-itac",
        "category": "UK-to-SA Import",
        "reader": "Farmer, Dealer (F, D)",
        "intent": "Info / Action",
        "read_time": "9 min read",
        "default_machine_type": "Tractor",
        "default_origin": "Imported from UK",
        "last_checked": "20 October 2026",
        "summary": "Why do savvy South African buyers source used John Deere 6M/6R, Massey Ferguson 6700, and New Holland T6 tractors from the UK? Here is the complete legal and shipping roadmap: SARS importer registration, the mandatory ITAC IE 461 used-goods permit, RoRo shipping, AdBlue/Stage V checks, and the exact SARS 15% Import VAT (ATV) formula.",
        "models_mentioned": ["Massey Ferguson 6713", "John Deere 6125R", "New Holland T6.155", "JCB 531-70 Loadall"],
        "key_takeaways": [
            "Every used or second-hand machine imported into South Africa requires an ITAC Import Permit (commercial form IE 461) BEFORE shipping—and ITAC can refuse if local manufacturers make similar new units.",
            "SARS Import VAT is 15% of the Added Tax Value (ATV), where ATV = Customs Value + 10% of Customs Value + any non-rebated duty.",
            "Never assume a blanket 'tractors are duty-free' rule: check the exact HS tariff subheading (e.g. HS 8701) with a licensed clearing agent.",
            "Check emissions spec before buying in the UK: Stage IV / Stage V machines require clean 10 ppm low-sulphur diesel and properly stored 32.5% urea AdBlue."
        ],
        "body_html": """
            <p class="lead-para">Walk onto a reputable machinery dealer's yard in Yorkshire, Lincolnshire, or Shropshire and you will see 4,000-hour <strong>John Deere 6125R</strong>, <strong>Massey Ferguson 6713</strong>, and <strong>New Holland T6.155</strong> tractors that spent half their lives pulling trailers on tarmac or working soft loam with full main-dealer service histories. Compare their cab condition, hydraulic spec, and pound-to-rand price against tired local listings, and it is obvious why UK-to-SA imports attract serious buyers.</p>

            <p><strong>But importing a used machine without knowing South Africa's customs and permit rules can trap your tractor on the quay in Durban racking up demurrage.</strong> With Xola on the ground in the UK and Tony in Cape Town, here is the verified step-by-step sequence.</p>

            <h3>Step 1: Register as an Importer with SARS First</h3>
            <p>Before you can apply for an import permit for second-hand machinery, the importing entity (your farming company, trust, or SA dealership) must be registered with the <strong>South African Revenue Service (SARS)</strong> as an importer and have a valid customs code via SARS eFiling (Registration, Licensing and Accreditation — RLA).</p>

            <h3>Step 2: Apply for Your ITAC Import Permit (Form IE 461) <em>Before</em> You Ship</h3>
            <p>Under the <strong>International Trade Administration Commission of South Africa (ITAC)</strong> import control regulations, the importation of <strong>all used or second-hand goods</strong> into South Africa is subject to import control and requires an ITAC permit prior to shipment:</p>
            <ul>
                <li><strong>Form to use:</strong> Commercial importers use form <strong>IE 461</strong> (submitted after SARS importer registration).</li>
                <li><strong>Cost &amp; turnaround:</strong> Official SA Government guidance states that ITAC charges <strong>no service fee</strong> for issuing permits and that permits are issued within <strong>five working days in most instances</strong>.</li>
                <li><strong>Critical warning — ITAC can refuse a permit:</strong> Do not pay a UK dealer in full or put a machine on a vessel before the permit is granted. In <em>Associated Equipment Company CC v ITAC</em> [2014] ZAGPPHC 154, the High Court dealt with ITAC refusing an import permit for used TLBs because similar new machines were manufactured locally in South Africa. Always verify permit availability with ITAC first.</li>
            </ul>

            <h3>Step 3: Check the Exact SARS Tariff Code &amp; Duty</h3>
            <p>You will often hear pub talk that "all agricultural tractors are duty-free". <strong>Do not rely on blanket claims.</strong> While certain headings (such as HS 8701.10 single-axle tractors or specific agricultural wheeled tractors) carry 0% general duty, other plant machinery, earthmoving units, or haulage tractors attract duties or specific rebates. Have your clearing agent confirm the exact 8-digit tariff heading in the official <strong>SARS Tariff Book</strong> against the machine's technical spec sheet.</p>

            <h3>Step 4: Calculate SARS Import VAT Using the 15% ATV Formula</h3>
            <p>Even where customs duty is 0%, you must pay <strong>15% Import VAT</strong> to SARS when clearing the machine. SARS calculates Import VAT on the <strong>Added Tax Value (ATV)</strong>:</p>

            <div class="callout-box callout-formula">
                <h4>🧮 The Official SARS Import VAT Formula (ATV)</h4>
                <p><code>Added Tax Value (ATV) = Customs Value (FOB) + (10% × Customs Value) + Any Non-Rebated Customs Duty</code></p>
                <p><code>Import VAT Payable = 15% × ATV</code></p>
                <p><small><em>Note: The 10% uplift is a statutory calculation factor used by SARS (for goods not cleared from a neighboring BLNS country) and is not a separate fee paid to SARS—it increases the base on which the 15% VAT is levied.</em></small></p>
            </div>

            <h4>Worked Example: 2018 Massey Ferguson 6713 Purchased in the UK</h4>
            <p>Suppose you buy a clean used tractor in the UK for <strong>£24,000 FOB</strong> (at an illustrative exchange rate of R23.50/£ = <strong>R564,000 Customs Value</strong>), and your clearing agent confirms 0% customs duty under the applicable agricultural tariff heading:</p>
            <div class="table-wrap">
                <table class="article-table">
                    <thead>
                        <tr>
                            <th>Cost Component</th>
                            <th>Calculation</th>
                            <th>Amount (ZAR)</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr>
                            <td><strong>1. Customs Value (FOB UK Price)</strong></td>
                            <td>£24,000 × R23.50</td>
                            <td>R564,000</td>
                        </tr>
                        <tr>
                            <td><strong>2. Statutory 10% ATV Uplift</strong></td>
                            <td>10% of R564,000 (calculation figure only)</td>
                            <td>(R56,400)</td>
                        </tr>
                        <tr>
                            <td><strong>3. Customs Duty</strong></td>
                            <td>0% (verified tariff code example)</td>
                            <td>R0</td>
                        </tr>
                        <tr>
                            <td><strong>4. Added Tax Value (ATV)</strong></td>
                            <td>R564,000 + R56,400 + R0</td>
                            <td><strong>R620,400</strong></td>
                        </tr>
                        <tr>
                            <td><strong>5. SARS Import VAT (15% of ATV)</strong></td>
                            <td>15% × R620,400 (claimable if VAT-registered)</td>
                            <td><strong>R93,060</strong></td>
                        </tr>
                        <tr>
                            <td><strong>6. Est. RoRo Shipping, Insurance &amp; SA Port Clearing</strong></td>
                            <td>Southampton → Durban/PE + biosecurity steam clean + clearing</td>
                            <td>~R68,000</td>
                        </tr>
                        <tr class="row-total">
                            <td><strong>Total Cash Required to Land (Incl. Import VAT)</strong></td>
                            <td>R564,000 + R93,060 + R68,000</td>
                            <td><strong>R725,060</strong> (R632,000 excl. recoverable VAT)</td>
                        </tr>
                    </tbody>
                </table>
            </div>

            <h3>Step 5: Diesel Sulphur (10 ppm / 50 ppm) &amp; AdBlue Checks on Modern UK Machines</h3>
            <p>European tractors built after 2014 typically run Tier 4 Final / Stage IV or Stage V engines fitted with common-rail high-pressure injectors, Diesel Particulate Filters (DPF), and Selective Catalytic Reduction (SCR / <strong>AdBlue</strong>):</p>
            <ul>
                <li><strong>Diesel grade:</strong> Under South Africa's Petroleum Products Act regulations effective 1 September 2023, the permitted low-sulphur diesel grade is capped at <strong>10 ppm sulphur</strong>. However, as Grain SA has highlighted, always verify the actual cleanliness and sulphur spec of your bulk farm bowser deliveries—water contamination and dirty farm storage tanks destroy modern piezo injectors rapidly.</li>
                <li><strong>AdBlue (32.5% urea):</strong> As TVH South Africa notes, AdBlue must strictly conform to ISO 22241 (32.5% high-purity urea in demineralised water). If a Stage V tractor is used only for light yard jobs where exhaust temperatures stay too low, or if AdBlue is stored in direct sunlight on a 38°C farm, urea crystals can block the SCR dosing injector.</li>
            </ul>

            <div class="callout-box callout-legal">
                <h4>📌 Official Sources &amp; Compliance Note</h4>
                <p class="source-note"><em>General information only — always confirm tariff codes, permit rules, and tax treatment with a licensed customs clearing agent before buying. Last checked: 20 October 2026. Sources: <a href="https://itac.org.za/import-control/" target="_blank" rel="noopener">ITAC Import Control</a> | <a href="https://www.gov.za/services/import/import-permit-general-goods" target="_blank" rel="noopener">SA Gov IE 461 Permit Guide</a> | <a href="https://www.sars.gov.za/customs-and-excise/duties-and-taxes/duties-and-taxes-for-importers/" target="_blank" rel="noopener">SARS Duties &amp; Taxes for Importers</a> | <a href="https://source.acts.co.za/petroleum-products-act-1977/r784_5__permitted_diesel_grade.php" target="_blank" rel="noopener">Petroleum Products Act Regs (10 ppm Diesel)</a> | <a href="https://www.tvh.com/en-za/learning-hub/engine-products-that-make-a-difference-for-agricultural-machines" target="_blank" rel="noopener">TVH SA AdBlue Guide</a>.</em></p>
            </div>
        """
    },
    {
        "id": 4,
        "code": "A2",
        "priority_badge": "★4 Priority",
        "priority_rank": 4,
        "title": "Buying a used tractor: the checks to do before you pay (hours, leaks, hydraulics, PTO, paperwork)",
        "slug": "buying-used-tractor-checks-before-you-pay-hours-hydraulics-pto",
        "category": "Buying Guides",
        "reader": "Farmer, Contractor (F, C)",
        "intent": "Compare / Action",
        "read_time": "8 min read",
        "default_machine_type": "Tractor",
        "default_origin": "Used in SA",
        "last_checked": "20 October 2026",
        "summary": "A fresh coat of 2K green or red paint and new rear tyres can hide a R120,000 transmission rebuild. Take this 6-point mechanical and paperwork inspection checklist to the yard before you pay a deposit.",
        "models_mentioned": ["John Deere 6110M", "Massey Ferguson 5710", "New Holland TT4.75", "Landini Landpower 135"],
        "key_takeaways": [
            "Never inspect a tractor that has already been warmed up before you arrive—feel the exhaust manifold first to guarantee a genuine cold start.",
            "Cross-check the hour meter against clutch pedal steel wear, drawbar clevis ovaling, and seat/steering wear.",
            "Test the 3-point linkage and hydraulics once the transmission oil is hot (after 20 minutes of work), not when cold oil masks worn pump clearances.",
            "Verify the stamped chassis VIN against the manufacturer plate, NATIS RC1 certificate, and bank settlement letter."
        ],
        "body_html": """
            <p class="lead-para">Nothing beats the feeling of finding a clean, honest 100 hp workhorse like a <strong>Massey Ferguson 5710</strong>, <strong>John Deere 6110M</strong>, or <strong>New Holland TT4.75</strong> that has been greased every morning and serviced on the dot. Equally, nothing ruins a planting season faster than discovering that your "3,400-hour bargain" actually has 9,400 hours and a slipping wet-clutch pack once the hydraulic oil warms up.</p>

            <p>Whether you are inspecting a tractor in Standerton, Worcester, or via video call in the UK, work through these six mechanical and paperwork checks systematically.</p>

            <h3>1. Do the Recorded Hours Match the Metal?</h3>
            <p>Digital dashboards can be replaced and mechanical cables break. Look at the high-contact wear points:</p>
            <ul>
                <li><strong>Clutch and brake pedals:</strong> At 2,500 genuine hours, the factory tread pattern or original rubber pad should still have life. If the steel pedal corners are worn smooth like river stones—or have brand-new rubber pads fitted onto a freshly painted pedal arm—be suspicious.</li>
                <li><strong>Drawbar &amp; hitch pin hole:</strong> A round hole means moderate draft work. An egg-shaped hole worn 8 mm oval means thousands of hours pulling heavy trailed discs or chaser bins.</li>
                <li><strong>Lower link balls &amp; stabiliser bars:</strong> Check for heavy slap, welded repairs, or stripped lift-rod threads.</li>
            </ul>

            <h3>2. The Cold-Start Test &amp; Crankcase Blow-By</h3>
            <p>When you book a viewing, tell the seller: <em>"Please leave the tractor stone cold—do not start it that morning."</em></p>
            <ul>
                <li>Walk straight to the engine and touch the exhaust manifold and engine block before turning the key.</li>
                <li>Have someone else crank it while you watch the exhaust stack: a brief puff of dark grey on start-up is normal on mechanical injectors, but <strong>lingering blue smoke</strong> points to oil burning (worn rings/valve guides/turbo seals) and <strong>thick white eye-stinging smoke</strong> on a cold morning points to low compression or injector/coolant trouble.</li>
                <li>Once at operating temperature, locate the crankcase breather tube (or carefully open the oil filler cap) and check for pulsing fumes or oil droplets—heavy blow-by means cylinder/ring wear.</li>
            </ul>

            <h3>3. Hydraulics &amp; 3-Point Linkage (Test When Hot!)</h3>
            <p>Cold hydraulic/transmission oil is thick and hides internal pump wear. Run the tractor for at least 20–30 minutes until the backend casing is warm to the touch, then:</p>
            <ul>
                <li>Hitch a heavy implement (plough, ripper, or full pallet on forks) and raise the 3-point linkage at low idle. If it shudders, groans, or refuses to lift until you rev to 1,800 rpm, the hydraulic pump or priority valve needs attention.</li>
                <li>With the implement raised in the air, switch the engine off and watch the linkage for 10 minutes—or watch with the engine idling for "hiccuping" (where the linkage drops an inch and jerks back up every few seconds due to leaking internal lift-cylinder seals).</li>
            </ul>

            <h3>4. PTO Engagement (540 / 1000 RPM) &amp; Transmission Shuttle</h3>
            <ul>
                <li>Engage the PTO at low revs and listen for chatter in the PTO clutch pack. Disengage it and check that the <strong>PTO brake</strong> stops the shaft from spinning cleanly.</li>
                <li>Inspect the 6-spline or 21-spline shaft: twisted splines mean the tractor was run on a heavy baler, mulcher, or slasher with a seized slip clutch.</li>
                <li>Drive through every gear range and test the forward/reverse power shuttle both cold and hot—any delay, harsh bang, or creeping in neutral signals clutch pack calibration or seal wear.</li>
            </ul>

            <h3>5. 4WD Front Axle, Kingpins &amp; Loader Mounts</h3>
            <p>If the tractor has a front-end loader—or if you are checking a TLB—jack the front axle off the ground:</p>
            <ul>
                <li>Grab each front wheel at 12-and-6 o'clock and rock hard to check <strong>kingpin bushes and wheel bearings</strong>.</li>
                <li>Check the centre axle pivot bush for excessive fore-and-aft play and inspect the inner hub oil seals for weeping gear oil mixed with field dust.</li>
            </ul>

            <h3>6. Paperwork, Serial Plates &amp; Finance Encumbrance Check</h3>
            <ul>
                <li>Match the <strong>VIN / chassis number stamped into the cast iron frame</strong> against the riveted serial plate and the <strong>NATIS RC1 registration certificate</strong>.</li>
                <li>If buying privately or through a smaller broker, insist on written proof that any prior bank Instalment Sale Agreement has been settled in full before transferring funds.</li>
            </ul>
        """
    },
    {
        "id": 5,
        "code": "A1",
        "priority_badge": "★5 Priority",
        "priority_rank": 5,
        "title": "Japanese vs European tractors: which used imports make sense on a South African farm?",
        "slug": "japanese-vs-european-tractors-used-imports-south-african-farm",
        "category": "Buying Guides",
        "reader": "Farmer, Dealer (F, D)",
        "intent": "Compare",
        "read_time": "7 min read",
        "default_machine_type": "Tractor",
        "default_origin": "Imported from UK",
        "last_checked": "20 October 2026",
        "summary": "Kubota, Yanmar and Iseki vs John Deere, Massey Ferguson, New Holland and Fendt. An enthusiast's side-by-side comparison of weight, draft traction, bevel-gear agility, spares support, and resale value in South Africa.",
        "models_mentioned": ["Kubota M7040", "Kubota L4508", "Yanmar EF494T", "Iseki TG6490", "Massey Ferguson 5710", "John Deere 6110M", "New Holland TD5.90", "Fendt 313 Vario"],
        "key_takeaways": [
            "Japanese tractors (Kubota, Yanmar, Iseki) excel in orchards, vineyards, tunnels, poultry houses, and rotary PTO work where light footprint and tight bevel-gear turning radius matter.",
            "European tractors (Massey Ferguson, John Deere, New Holland, Fendt) dominate heavy draft tillage, ripper/disc work, and high-speed road haulage thanks to heavier cast frames and high hydraulic flow.",
            "Never buy a grey-import model without first verifying local dealer parts support and radiator cooling capacity for 38°C SA summer afternoons.",
            "Mainstream models with established SA dealer networks are far easier to finance through commercial brokers."
        ],
        "body_html": """
            <p class="lead-para">Put two farmers in a coop coffee shop and ask whether a 70–95 hp tractor should be a Japanese <strong>Kubota M7040 / M9540</strong> or a European-spec <strong>Massey Ferguson 5710 / John Deere 6110M</strong>, and you will get an hour of passionate debate. The truth is that Japanese and European engineers design tractors for completely different primary jobs.</p>

            <p>Understanding that design philosophy is the secret to buying the right machine for your soil and crop.</p>

            <h3>1. Weight-to-Horsepower: PTO Nimbleness vs Pure Draft Pull</h3>
            <p>Japanese agriculture was built around wet paddy fields, tight vegetable plots, and PTO-driven rotavators. As a result, tractors from <strong>Kubota, Yanmar, and Iseki</strong> are engineered to be remarkably light, compact, and agile for their horsepower, using sealed <strong>bevel-gear front axles</strong> that can turn tighter than almost any U-joint axle on the market.</p>
            <p>European tractors from <strong>Massey Ferguson, John Deere, New Holland, Case IH, and Fendt</strong> were built for heavy mouldboard ploughing, subsoiling, and pulling 16-tonne silage trailers at 40–50 km/h between farms. They carry far more unballasted cast-iron weight, longer wheelbases, and high-capacity closed-centre hydraulics.</p>

            <div class="table-wrap">
                <table class="article-table">
                    <thead>
                        <tr>
                            <th>Comparison Factor</th>
                            <th>Japanese Design (Kubota, Yanmar, Iseki)</th>
                            <th>European Design (Massey, Deere, New Holland, Fendt)</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr>
                            <td><strong>Horsepower Sweet Spot</strong></td>
                            <td>20 hp to 95 hp (Compact, Orchard, Vineyard &amp; Light Utility)</td>
                            <td>75 hp to 300+ hp (Utility, Row-Crop, Heavy Tillage &amp; Haulage)</td>
                        </tr>
                        <tr>
                            <td><strong>Unballasted Weight (70–90 hp class)</strong></td>
                            <td>~2,400 kg – 3,100 kg (low soil compaction, needs wheel weights for heavy draft)</td>
                            <td>~3,800 kg – 4,800 kg (planted, stable with heavy mounted implements)</td>
                        </tr>
                        <tr>
                            <td><strong>Front Axle &amp; Turning</strong></td>
                            <td>Sealed bevel-gear front axle; tight headland turns between 2.5m orchard rows</td>
                            <td>Heavy-duty planetary U-joint axle (often suspended on UK imports); built for loader &amp; draft load</td>
                        </tr>
                        <tr>
                            <td><strong>SA Spares &amp; Dealer Footprint</strong></td>
                            <td>Kubota has a very strong official SA dealer network; check parts carefully on older grey-import Yanmar/Iseki models</td>
                            <td>Extensive nationwide dealer + aftermarket parts support for MF, John Deere, and New Holland</td>
                        </tr>
                        <tr>
                            <td><strong>Finance &amp; Resale Liquidity</strong></td>
                            <td>Official SA-spec Kubota models finance easily; grey imports without NATIS papers are usually cash-only</td>
                            <td>High acceptance with SA asset financiers when under 7–8 years old with clean serial/import papers</td>
                        </tr>
                    </tbody>
                </table>
            </div>

            <h3>2. The "Grey Import" Trap to Avoid</h3>
            <p>Be careful distinguishing between <strong>officially supported models</strong> (like Kubota's L-series and M-series sold across South Africa with full parts backing) and container-loads of 25-year-old domestic-market Japanese grey imports with Japanese-only dash decals, no ROPS safety certification, and no NATIS registration papers. Financiers will not touch uncertified grey imports, and waiting 6 weeks for a crown-and-pinion gear from Osaka during harvest will wipe out any purchase price saving.</p>

            <h3>3. Our Verdict: Which Should You Buy?</h3>
            <ul>
                <li><strong>Buy Japanese (especially Kubota M-series / L-series) if:</strong> You farm macadamias, citrus, table grapes, berries, tunnels, poultry houses, or smallholdings where manoeuvrability, low fuel burn on PTO spray/mower work, and simple mechanical reliability are king.</li>
                <li><strong>Buy European (Massey Ferguson, John Deere, New Holland) if:</strong> You pull rippers, offset discs, no-till planters, or heavy grain/timber trailers in the Free State, Mpumalanga, North West, or KZN—or if you want to import a high-spec 100–160 hp cased workhorse from the UK with cab suspension and 3-speed PTO.</li>
            </ul>
        """
    },
    {
        "id": 6,
        "code": "E1",
        "priority_badge": "Cluster E (#20)",
        "priority_rank": 6,
        "title": "Starting small-scale agro-processing: the equipment for a first line (milling, drying, oil pressing, packing)",
        "slug": "starting-small-scale-agro-processing-equipment-first-line",
        "category": "Agro-Processing",
        "reader": "Farmer (F)",
        "intent": "Info / Compare",
        "read_time": "8 min read",
        "default_machine_type": "Agro-processing equipment",
        "default_origin": "New",
        "last_checked": "20 October 2026",
        "summary": "Stop giving away all your margin at the farm gate. Here is a practical breakdown of the equipment needed for a first commercial agro-processing line in South Africa—maize hammer vs roller mills, oilseed expellers, dehydrators, and form-fill-seal packing—plus how financiers assess fixed plant.",
        "models_mentioned": ["Roff R-70 Maize Mill", "Hippo Hammer Mill", "Drotsky S-Series", "Komet / Tinytech Oil Expeller"],
        "key_takeaways": [
            "Start with a modular, proven line (500 kg/hr to 2 tonnes/hr) backed by a South African supplier who carries wearing parts (screens, hammers, rollers, sealing jaws).",
            "Hammer mills (Hippo, Drotsky) are unbeatable for livestock feed and straight-run meal; compact roller mills (like the Roff R-70) are essential if your local market demands white super maize meal.",
            "When financing agro-processing plant, lenders focus heavily on 3-phase power availability, supplier installation warranty, and signed offtake letters from local retailers or feedlots."
        ],
        "body_html": """
            <p class="lead-para">Selling raw maize, sunflower seed, or wet cull fruit at spot commodity prices leaves you exposed to transport costs and market swings. Adding a compact, well-engineered first-stage processing line on the farm—or in a peri-urban industrial shed—lets you capture the wholesale and local retail margin while turning byproducts (like hominy chop or oilcake) into livestock feed.</p>

            <p>Here are the four most practical entry-level agro-processing lines in South Africa, the actual machinery involved, and what equipment financiers ask before funding a line.</p>

            <h3>1. Maize &amp; Grain Milling: Hammer Mill vs Roller Mill</h3>
            <ul>
                <li><strong>Hammer Mills (e.g., Hippo, Drotsky):</strong> Simple, tough, and inexpensive to maintain. Rotating hardened steel hammers pulverise grain through a perforated screen. Ideal for cattle/poultry feed rations, crushed maize, and straight-run ("sifted/unsifted") meal for rural markets. Power options range from tractor PTO to 15–55 kW 3-phase electric motors.</li>
                <li><strong>Compact Roller Mills (e.g., Roff R-70 / R-40 turnkey mills):</strong> If you want to pack branded <strong>Super Maize Meal</strong> for supermarkets and wholesalers, a hammer mill won't cut it because it shatters the bran and germ into the flour. A roller mill uses a pre-cleaner, conditioner, degermer, fluted steel chill rollers, and a plansifter to separate clean white endosperm from nutrient-rich chop (which you sell separately to feedlots).</li>
            </ul>

            <h3>2. Oilseed Pressing (Sunflower, Soya, Canola, Macadamia)</h3>
            <p>A starter mechanical extraction line avoids hazardous solvent chemicals and consists of four core machines:</p>
            <ol>
                <li><strong>Seed cleaner &amp; destoner:</strong> Protects your expeller barrel from stones and tramp metal (fit a permanent magnet in the chute!).</li>
                <li><strong>Screw Expeller Press (200–1,000 kg/hr):</strong> Mechanically crushes the seed into crude oil and high-protein press cake (oilcake).</li>
                <li><strong>Plate-and-Frame Filter Press + Settling Tanks:</strong> Removes fine meal ("foots") so the oil is crystal clear without chemical refining.</li>
                <li><strong>Semi-automatic volumetric bottle/jerrycan filler:</strong> Fills 750 ml, 2 L, 5 L, and 20 L containers for local bakeries, takeaways, and spaza wholesalers.</li>
            </ol>

            <h3>3. Fruit, Vegetable &amp; Herb Dehydration</h3>
            <p>For mango, citrus, banana, chilli, moringa, or macadamia drying, look at insulated <strong>heat-pump cabinet tray dryers</strong> or biomass-assisted hot-air tunnel dryers paired with a stainless-steel washing table, commercial slicer/dicer, and a nitrogen-flushed or vacuum pouch sealer.</p>

            <h3>4. How SA Financiers Evaluate Agro-Processing Equipment</h3>
            <p>Unlike a John Deere tractor that a bank can easily auction if things go wrong, agro-processing equipment is bolted to a concrete floor. To get a "Yes" from an equipment finance broker:</p>
            <ul>
                <li><strong>Buy from a reputable SA-supported manufacturer or agent</strong> who issues a formal quote with serialised machines, installation, and local spares support.</li>
                <li><strong>Keep components modular and movable</strong> (skid-mounted mills, standalone pack lines) rather than spending half the budget on civil building works—asset financiers fund <em>movable serialised machinery</em>, not bricks, mortar, or Eskom transformers.</li>
                <li><strong>Show your power &amp; offtake plan:</strong> Include a 1-page summary showing your 3-phase Eskom or solar-diesel hybrid power capacity and 2–3 letters of intent from local wholesalers, feedlots, or stores ready to buy your output.</li>
            </ul>
        """
    }
]

SAMPLE_LEADS = [
    {
        "id": "HR-2026-001",
        "created_at": "2026-10-22 14:15 SAST (UTC+2)",
        "name": "Hendrik van der Merwe",
        "mobile": "+27 82 451 9082",
        "whatsapp_ok": True,
        "email": "hendrik@vdmboerdery.co.za",
        "province": "Free State",
        "equipment_type": "Tractor",
        "machine_details": "2019 Massey Ferguson 6713 (130hp Cab 4WD, ~2,800 hrs)",
        "origin": "Imported from UK",
        "price_band": "R750k to R2m",
        "timeline": "Within 1 month",
        "entity_type": "Company or CC",
        "consent_share": True,
        "consent_marketing": True,
        "consent_text_version": "v1.0-2026-10",
        "consent_timestamp": "2026-10-22T14:15:10+02:00",
        "years_trading": "5+ years",
        "turnover_band": "Over R5m",
        "deposit_available": "Yes",
        "specific_quote_link": "https://buffalotractors.demo/uk-stock/mf-6713-2019",
        "statements_ready": "Yes",
        "grade": "Hot",
        "status": "qualified",
        "source": "article_C1_uk_import"
    },
    {
        "id": "HR-2026-002",
        "created_at": "2026-10-22 19:40 SAST (UTC+2)",
        "name": "Sipho Dlamini (KZN Civils & Plant)",
        "mobile": "+27 83 719 3340",
        "whatsapp_ok": True,
        "email": "sipho@kzncivils.co.za",
        "province": "KwaZulu-Natal",
        "equipment_type": "TLB / Earthmoving",
        "machine_details": "Used JCB 3CX Eco or Bell 315SL 4x4 TLB",
        "origin": "Used in SA",
        "price_band": "R250k to R750k",
        "timeline": "3 to 6 months",
        "entity_type": "Company or CC",
        "consent_share": True,
        "consent_marketing": False,
        "consent_text_version": "v1.0-2026-10",
        "consent_timestamp": "2026-10-22T19:40:22+02:00",
        "years_trading": "2 to 5 years",
        "turnover_band": "R1m to R5m",
        "deposit_available": "Not sure",
        "specific_quote_link": "Comparing two dealer units in Pinetown",
        "statements_ready": "Yes",
        "grade": "Warm",
        "status": "contacted",
        "source": "dealer_widget_buffalo_tractors"
    }
]

DEALER_LISTINGS = [
    {
        "stock_id": "BT-UK-104",
        "title": "2018 Massey Ferguson 5710 Global (4WD Cab)",
        "hours": "3,150 hrs",
        "location": "In Stock — Bothaville Yard (Ex-UK Clean Spec)",
        "cash_price": "R 465,000 (excl. VAT)",
        "monthly_est": "R 8,900 / pm*",
        "price_band": "R250k to R750k",
        "equipment_type": "Tractor",
        "origin": "Used in SA",
        "highlights": "Dyna-4 16x16 shuttle, 4.4L AGCO Power 100hp, dry backend, verified cold-start & PTO test."
    },
    {
        "stock_id": "BT-SA-219",
        "title": "2017 JCB 3CX Contractor 4x4 TLB",
        "hours": "4,420 hrs",
        "location": "In Stock — Gauteng Yard (NATIS RC1 Ready)",
        "cash_price": "R 685,000 (excl. VAT)",
        "monthly_est": "R 13,100 / pm*",
        "price_band": "R250k to R750k",
        "equipment_type": "TLB / Earthmoving",
        "origin": "Used in SA",
        "highlights": "4-in-1 front bucket, Extradig dipper, hammer piping, tight kingpins, service history."
    },
    {
        "stock_id": "BT-UK-308",
        "title": "2019 John Deere 6115M (TLS Front Axle, UK Spec)",
        "hours": "3,680 hrs",
        "location": "UK Partner Yard — Yorkshire (£26,500 FOB / ~R625k Landed)",
        "cash_price": "R 625,000 est. landed (excl. VAT)",
        "monthly_est": "R 11,950 / pm*",
        "price_band": "R250k to R750k",
        "equipment_type": "Tractor",
        "origin": "Imported from UK",
        "highlights": "PowerQuad Plus 24/24, 115hp, full UK main-dealer history, ITAC IE 461 permit pack ready."
    }
]
