// HarvestRoute import guides (/guides/<slug>/):
// - checklist ticks saved in localStorage (one key per guide, from data-checklist-key)
// - indicative SARS import VAT estimate
// - certificate window check (tractor guide only)
// The guide text and checklist items are rendered by Django, so they work without JavaScript.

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
  if (typeof document === "undefined") return;

  function rand(amount) {
    return "R" + amount.toLocaleString("en-ZA", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  }

  // ---- Checklist ------------------------------------------------------------

  function initChecklist(box) {
    const key = box.getAttribute("data-checklist-key");
    const inputs = Array.from(box.querySelectorAll('input[type="checkbox"][data-item]'));
    const bar = box.querySelector(".checklist-progress-bar");
    const status = box.querySelector(".checklist-status");

    function load() {
      try { return JSON.parse(localStorage.getItem(key) || "{}") || {}; } catch (e) { return {}; }
    }
    function save(ticks) {
      try { localStorage.setItem(key, JSON.stringify(ticks)); } catch (e) {}
    }
    function refresh() {
      const done = inputs.filter(i => i.checked).length;
      const pct = inputs.length ? Math.round((done / inputs.length) * 100) : 0;
      if (bar) bar.style.width = pct + "%";
      if (status) status.textContent = `${done} of ${inputs.length} steps done (${pct}%)`;
      inputs.forEach(i => i.closest(".checklist-row").classList.toggle("is-done", i.checked));
    }

    const ticks = load();
    inputs.forEach(input => {
      input.checked = !!ticks[input.dataset.item];
      input.addEventListener("change", () => {
        const current = load();
        if (input.checked) current[input.dataset.item] = true;
        else delete current[input.dataset.item];
        save(current);
        refresh();
      });
    });
    const reset = box.querySelector(".checklist-reset");
    if (reset) {
      reset.addEventListener("click", () => {
        save({});
        inputs.forEach(i => { i.checked = false; });
        refresh();
      });
    }
    refresh();
  }

  // ---- Import VAT estimate ----------------------------------------------------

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

  // ---- Certificate window check -------------------------------------------------

  function initCertificateWindow() {
    const issue = document.getElementById("phyto-issue-date");
    const ship = document.getElementById("phyto-ship-date");
    const maxInput = document.getElementById("phyto-max-days");
    const out = document.getElementById("phyto-result");
    if (!issue || !ship || !out) return;
    function update() {
      out.className = "import-tool-result";
      const maxDays = Math.max(1, Number(maxInput && maxInput.value) || 14);
      if (!issue.value || !ship.value) {
        out.textContent = "Enter both dates to check the window.";
        return;
      }
      const days = Math.round((new Date(ship.value) - new Date(issue.value)) / 86400000);
      if (days < 0) {
        out.textContent = "The shipping date is before the certificate date. Check your dates.";
        out.classList.add("is-error");
      } else if (days <= maxDays) {
        out.textContent = `✓ ${days} day(s) between certificate and shipping: inside the ${maxDays}-day window (${maxDays - days} day(s) to spare).`;
        out.classList.add("is-success");
      } else {
        out.textContent = `${days} days between certificate and shipping: outside the ${maxDays}-day window. Plan to re-clean and get a new certificate closer to the vessel date.`;
        out.classList.add("is-error");
      }
    }
    [issue, ship, maxInput].forEach(el => el && el.addEventListener("input", update));
    [issue, ship].forEach(el => el.addEventListener("change", update));
    update();
  }

  function init() {
    document.querySelectorAll("[data-checklist-key]").forEach(initChecklist);
    initVatCalculator();
    initCertificateWindow();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
