// HarvestRoute: "Importing a used compact tractor from the UK to Durban" guide (C2)
// - adds the article to the Articles grid
// - interactive checklist with ticks saved in localStorage
// - indicative SARS import VAT calculator

// Pure maths, kept separate so it can be tested on its own.
// VAT = 15% x (customs value + 10% uplift + duty)
function importVatEstimate(customsValue, dutyPercent) {
  const value = Math.max(0, Number(customsValue) || 0);
  const dutyPct = Math.max(0, Number(dutyPercent) || 0);
  const uplift = value * 0.10;
  const duty = value * (dutyPct / 100);
  const atv = value + uplift + duty;
  const vat = atv * 0.15;
  return { value, uplift, duty, atv, vat, totalTaxes: duty + vat };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { importVatEstimate };
}

(function () {
  if (typeof document === "undefined" || typeof ARTICLES === "undefined") return;

  const CHECKLIST_KEY = "harvestroute_import_checklist_v1";

  const CHECKLIST = [
    { id: "uk-seller", stage: "1. Export from the UK", text: "Seller's invoice and proof of ownership received from the UK seller (keep copies for SARS and the financier)." },
    { id: "uk-inspect", stage: "1. Export from the UK", text: "Machine inspected (photos, hour meter, serial/VIN plate) before paying the balance." },
    { id: "uk-forwarder", stage: "1. Export from the UK", text: "UK freight forwarder appointed to handle the UK export declaration and RoRo / container booking to Durban." },
    { id: "itac-sars-reg", stage: "2. Permits before shipping", text: "Importing entity registered with SARS as an importer (customs code via eFiling RLA)." },
    { id: "itac-permit", stage: "2. Permits before shipping", text: "ITAC import permit for used goods (form IE 461) applied for and granted BEFORE the machine ships." },
    { id: "tariff", stage: "2. Permits before shipping", text: "Clearing agent has confirmed the exact SARS tariff heading and duty rate from the machine's spec sheet." },
    { id: "clean", stage: "3. Cleaning & phytosanitary", text: "Tractor steam-cleaned: no soil, seeds or plant material on tyres, chassis, radiator or cab floor." },
    { id: "phyto", stage: "3. Cleaning & phytosanitary", text: "Cleaning / phytosanitary certificate issued no more than 14 days before shipping (use the 14-day window check in Step 3)." },
    { id: "ship-docs", stage: "4. Shipping", text: "Bill of lading, commercial invoice, packing list and marine insurance received from the forwarder." },
    { id: "agent", stage: "5. Customs clearance in Durban", text: "Licensed SA clearing agent appointed and sent all documents before the vessel arrives." },
    { id: "vat-paid", stage: "5. Customs clearance in Durban", text: "Duty (if any) and 15% import VAT paid to SARS; release notice received." },
    { id: "collect", stage: "5. Customs clearance in Durban", text: "Collection or transport from Durban port arranged quickly to limit storage charges." },
    { id: "natis", stage: "6. After arrival", text: "If the tractor will be driven on public roads: NATIS registration and licensing done at the local registering authority." },
    { id: "vat-claim", stage: "6. After arrival", text: "If VAT-registered: import VAT documents given to your accountant to claim as input tax." },
  ];

  const BODY_HTML = `
    <div class="callout-box callout-warning">
      <h4>⚠️ General guide, not legal or tax advice</h4>
      <p>This is a plain-English overview to help you plan. Rules, permits and rates change. Always confirm every step with a <strong>licensed clearing agent</strong>, <strong>ITAC</strong> and <strong>SARS</strong> before you pay for or ship a machine.</p>
    </div>

    <p class="lead-para">Compact tractors (think 20 to 60 hp, often Japanese or European brands) are popular on smallholdings, vineyards, orchards and lifestyle farms. The UK has a deep used market for them, which is why buyers in KwaZulu-Natal and beyond look at importing one through Durban. Here is the order of steps that keeps the machine from getting stuck on the quay.</p>

    <h3>Step 1: Buy and export from the UK</h3>
    <ul>
      <li>Get the seller's <strong>invoice and proof of ownership</strong>, plus clear photos of the hour meter and the serial/VIN plate.</li>
      <li>Don't pay the full balance or book shipping until the <strong>ITAC permit</strong> in Step 2 is granted.</li>
      <li>A <strong>UK freight forwarder</strong> normally handles the UK export declaration and the RoRo or container booking to Durban. Ask them exactly which documents they need from you.</li>
    </ul>

    <h3>Step 2: SARS importer registration and the ITAC permit (before shipping)</h3>
    <ul>
      <li>The importing person or business must be <strong>registered with SARS as an importer</strong> (customs code through eFiling, Registration, Licensing and Accreditation).</li>
      <li>Used or second-hand goods are under import control in South Africa, so you need an <strong>ITAC import permit (form IE 461)</strong> <em>before</em> the machine ships. ITAC can refuse a permit, so don't treat it as a formality.</li>
      <li>Ask your clearing agent to confirm the <strong>SARS tariff heading</strong> for the exact machine. The tariff heading decides the customs duty, so never assume "tractors are duty-free".</li>
    </ul>

    <h3>Step 3: Cleaning and the phytosanitary certificate (14-day window)</h3>
    <p>South Africa is strict about soil and plant material arriving on used farm machinery. The tractor must be <strong>thoroughly steam-cleaned</strong> (tyres, chassis, radiator, cab floor and implements). The cleaning / phytosanitary certificate must be issued <strong>no more than 14 days before shipping</strong>, so time the cleaning around the vessel date. Confirm the current requirement with your clearing agent.</p>
    <div class="import-tool" id="phyto-countdown-tool">
      <h4>📅 14-day certificate window check</h4>
      <div class="form-grid">
        <label>Certificate issue date
          <input type="date" id="phyto-issue-date" />
        </label>
        <label>Planned shipping date
          <input type="date" id="phyto-ship-date" />
        </label>
      </div>
      <p id="phyto-result" class="import-tool-result">Enter both dates to check the window.</p>
    </div>

    <h3>Step 4: Shipping to Durban</h3>
    <p>Your forwarder issues the <strong>bill of lading</strong>. Make sure you also have the commercial invoice, packing list and marine insurance. Send copies to your SA clearing agent as soon as the machine sails.</p>

    <h3>Step 5: SARS customs clearance through a clearing agent</h3>
    <p>A licensed clearing agent lodges the customs declaration, presents the ITAC permit and other documents, and tells you what to pay. Even when the duty is 0%, <strong>15% import VAT</strong> is payable on the Added Tax Value:</p>
    <div class="callout-box callout-formula">
      <h4>🧮 Import VAT formula</h4>
      <p><code>Import VAT = 15% × (Customs Value + 10% of Customs Value + Customs Duty)</code></p>
      <p><small>The 10% is a calculation uplift, not a separate fee. If you are VAT-registered, you may be able to claim the import VAT back as input tax: ask your accountant.</small></p>
    </div>

    <div class="import-tool" id="import-vat-tool">
      <h4>🧮 Indicative import VAT calculator</h4>
      <div class="form-grid">
        <label>Customs value (R)
          <input type="number" id="ivat-value" value="250000" min="0" step="1000" />
        </label>
        <label>Customs duty (%)
          <input type="number" id="ivat-duty" value="0" min="0" max="100" step="0.5" />
        </label>
      </div>
      <p class="source-note">Duty defaults to 0%. The SARS tariff heading for your exact machine decides the real duty rate, so get it confirmed by your clearing agent.</p>
      <div id="ivat-result" class="import-tool-result"></div>
      <p class="source-note"><em>Indicative estimate only. It excludes shipping, insurance, port, storage and clearing agent costs, and it is not tax advice.</em></p>
    </div>

    <h3>Step 6: NATIS registration (where relevant)</h3>
    <p>If the tractor will be driven on public roads, it needs to be <strong>registered and licensed on NATIS</strong> at your local registering authority. Ask the clearing agent for the customs release documents you will need. A tractor that stays on the farm may not need this, but check with your registering authority.</p>

    <h3>Your import checklist</h3>
    <p>Tick items off as you go. Your ticks are saved in this browser, so you can come back later.</p>
    <div class="import-tool" id="import-checklist-tool">
      <div class="checklist-progress"><div class="checklist-progress-bar" id="import-checklist-bar"></div></div>
      <p id="import-checklist-status" class="import-tool-result"></p>
      <div id="import-checklist"></div>
      <button type="button" class="btn" style="background:#e5e7eb;color:#1f2937;margin-top:0.75rem;" id="import-checklist-reset">Clear all ticks</button>
    </div>

    <div class="callout-box callout-legal">
      <h4>📌 Sources &amp; compliance note</h4>
      <p class="source-note"><em>General information only, not legal or tax advice. Confirm permits, tariff headings, duty, VAT and phytosanitary rules with a licensed clearing agent, ITAC and SARS before buying or shipping. Draft: to be checked by Xola and a clearing agent. Sources: <a href="https://itac.org.za/import-control/" target="_blank" rel="noopener">ITAC Import Control</a> | <a href="https://www.gov.za/services/import/import-permit-general-goods" target="_blank" rel="noopener">SA Gov IE 461 Permit Guide</a> | <a href="https://www.sars.gov.za/customs-and-excise/duties-and-taxes/duties-and-taxes-for-importers/" target="_blank" rel="noopener">SARS Duties &amp; Taxes for Importers</a>.</em></p>
    </div>
  `;

  const maxId = ARTICLES.reduce((m, a) => Math.max(m, a.id), 0);
  if (!ARTICLES.some(a => a.code === "C2")) {
    ARTICLES.push({
      id: maxId + 1,
      code: "C2",
      priority_badge: "New Guide",
      priority_rank: maxId + 1,
      title: "Importing a used compact tractor from the UK to Durban: step-by-step guide and checklist",
      slug: "importing-used-compact-tractor-uk-to-durban",
      category: "UK-to-SA Import",
      reader: "Smallholder, Farmer, Dealer",
      intent: "Action / Tool",
      read_time: "8 min read",
      default_machine_type: "Tractor",
      default_origin: "Imported from UK",
      last_checked: "14 November 2026 (draft, to be verified)",
      summary: "Buying a used compact tractor in the UK and shipping it to Durban? Follow the steps in order: UK export, the 14-day cleaning / phytosanitary certificate, the ITAC IE 461 used-goods permit, SARS clearance through a clearing agent, import VAT and NATIS. Includes a tick-off checklist and an import VAT calculator.",
      models_mentioned: ["Compact tractor", "Durban port", "ITAC IE 461", "Import VAT"],
      key_takeaways: [
        "Get the ITAC import permit for used goods (form IE 461) before the tractor ships, and register with SARS as an importer first.",
        "The cleaning / phytosanitary certificate must be issued no more than 14 days before shipping, so time the steam-clean around the vessel date.",
        "Import VAT is 15% of (customs value + 10% uplift + duty). The tariff heading decides the duty, so get it confirmed by a clearing agent.",
        "This is a general guide, not legal or tax advice: confirm every step with a licensed clearing agent, ITAC and SARS.",
      ],
      body_html: BODY_HTML,
    });
  }

  // ---- Widgets ------------------------------------------------------------

  function rand(amount) {
    return "R" + amount.toLocaleString("en-ZA", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  }

  function loadTicks() {
    try {
      return JSON.parse(localStorage.getItem(CHECKLIST_KEY) || "{}") || {};
    } catch (e) {
      return {};
    }
  }

  function saveTicks(ticks) {
    try {
      localStorage.setItem(CHECKLIST_KEY, JSON.stringify(ticks));
    } catch (e) {}
  }

  function updateProgress(ticks) {
    const done = CHECKLIST.filter(item => ticks[item.id]).length;
    const pct = Math.round((done / CHECKLIST.length) * 100);
    const bar = document.getElementById("import-checklist-bar");
    const status = document.getElementById("import-checklist-status");
    if (bar) bar.style.width = pct + "%";
    if (status) status.textContent = `${done} of ${CHECKLIST.length} steps done (${pct}%)`;
  }

  function initChecklist() {
    const host = document.getElementById("import-checklist");
    if (!host) return;
    const ticks = loadTicks();
    host.innerHTML = "";
    let currentStage = "";
    CHECKLIST.forEach(item => {
      if (item.stage !== currentStage) {
        currentStage = item.stage;
        const h = document.createElement("h5");
        h.className = "checklist-stage";
        h.textContent = currentStage;
        host.appendChild(h);
      }
      const row = document.createElement("div");
      row.className = "checkbox-row checklist-row";
      const box = document.createElement("input");
      box.type = "checkbox";
      box.id = "chk-" + item.id;
      box.checked = !!ticks[item.id];
      const label = document.createElement("label");
      label.htmlFor = box.id;
      label.textContent = item.text;
      row.classList.toggle("is-done", box.checked);
      box.addEventListener("change", () => {
        const current = loadTicks();
        if (box.checked) current[item.id] = true;
        else delete current[item.id];
        saveTicks(current);
        row.classList.toggle("is-done", box.checked);
        updateProgress(current);
      });
      row.append(box, label);
      host.appendChild(row);
    });
    updateProgress(ticks);

    const reset = document.getElementById("import-checklist-reset");
    if (reset) {
      reset.onclick = () => {
        saveTicks({});
        initChecklist();
      };
    }
  }

  function initVatCalculator() {
    const valueInput = document.getElementById("ivat-value");
    const dutyInput = document.getElementById("ivat-duty");
    const out = document.getElementById("ivat-result");
    if (!valueInput || !dutyInput || !out) return;
    function update() {
      const r = importVatEstimate(valueInput.value, dutyInput.value);
      if (r.value <= 0) {
        out.textContent = "Enter the customs value in rand to see an estimate.";
        return;
      }
      out.innerHTML = `
        <table class="article-table">
          <tbody>
            <tr><td>Customs value</td><td>${rand(r.value)}</td></tr>
            <tr><td>10% uplift (calculation only)</td><td>${rand(r.uplift)}</td></tr>
            <tr><td>Customs duty (${Number(dutyInput.value) || 0}%)</td><td>${rand(r.duty)}</td></tr>
            <tr><td><strong>Added Tax Value</strong></td><td><strong>${rand(r.atv)}</strong></td></tr>
            <tr><td><strong>Indicative import VAT (15%)</strong></td><td><strong>${rand(r.vat)}</strong></td></tr>
            <tr><td>Duty + VAT payable to SARS</td><td>${rand(r.totalTaxes)}</td></tr>
          </tbody>
        </table>`;
    }
    valueInput.addEventListener("input", update);
    dutyInput.addEventListener("input", update);
    update();
  }

  function initPhytoCountdown() {
    const issue = document.getElementById("phyto-issue-date");
    const ship = document.getElementById("phyto-ship-date");
    const out = document.getElementById("phyto-result");
    if (!issue || !ship || !out) return;
    function update() {
      out.className = "import-tool-result";
      if (!issue.value || !ship.value) {
        out.textContent = "Enter both dates to check the window.";
        return;
      }
      const days = Math.round((new Date(ship.value) - new Date(issue.value)) / 86400000);
      if (days < 0) {
        out.textContent = "The shipping date is before the certificate date. Check your dates.";
        out.classList.add("is-error");
      } else if (days <= 14) {
        out.textContent = `✅ ${days} day(s) between certificate and shipping: inside the 14-day window (${14 - days} day(s) to spare).`;
        out.classList.add("is-success");
      } else {
        out.textContent = `⚠️ ${days} days between certificate and shipping: outside the 14-day window. Re-clean and get a new certificate closer to the vessel date.`;
        out.classList.add("is-error");
      }
    }
    issue.addEventListener("change", update);
    ship.addEventListener("change", update);
    update();
  }

  document.addEventListener("hr:article-opened", ev => {
    if (!ev.detail || ev.detail.code !== "C2") return;
    initChecklist();
    initVatCalculator();
    initPhytoCountdown();
  });
})();
