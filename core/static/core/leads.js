// HarvestRoute: real lead capture (Request Finance steps 1 & 2, Buyer's Pack).
// Sends JSON to Django with the CSRF token, shows friendly validation messages,
// and keeps the "Saved Leads (Demo)" table in sync for this browser.

(function () {
  "use strict";

  function getCsrfToken() {
    const meta = document.querySelector('meta[name="csrf-token"]');
    if (meta && meta.content) return meta.content;
    const match = document.cookie.match(/(?:^|;\s*)csrftoken=([^;]+)/);
    return match ? decodeURIComponent(match[1]) : "";
  }

  async function postJSON(url, payload) {
    let response;
    try {
      response = await fetch(url, {
        method: "POST",
        credentials: "same-origin",
        headers: {
          "Content-Type": "application/json",
          "X-CSRFToken": getCsrfToken(),
        },
        body: JSON.stringify(payload),
      });
    } catch (err) {
      return { ok: false, errors: { form: "We couldn't reach the server. Check your connection and try again." } };
    }
    let data = {};
    try {
      data = await response.json();
    } catch (err) {
      data = {};
    }
    if (!response.ok || !data.ok) {
      const errors = data.errors || {};
      if (response.status === 403 && !errors.form) {
        errors.form = "Your session expired. Please refresh the page and submit again.";
      }
      if (!Object.keys(errors).length) {
        errors.form = "Something went wrong. Please try again.";
      }
      return { ok: false, errors };
    }
    return data;
  }

  // ---- Validation helpers --------------------------------------------------

  const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  const MOBILE_RE = /^\+?[0-9]{9,15}$/;

  function errorSlot(input) {
    const id = input.id + "-error";
    let slot = document.getElementById(id);
    if (!slot) {
      slot = document.createElement("small");
      slot.id = id;
      slot.className = "field-error";
      slot.setAttribute("role", "alert");
      // Checkboxes sit in a .checkbox-row; put the message after the row.
      const anchor = input.type === "checkbox" ? input.closest(".checkbox-row") || input : input;
      anchor.insertAdjacentElement("afterend", slot);
    }
    return slot;
  }

  function showFieldError(input, message) {
    if (!input) return;
    const slot = errorSlot(input);
    slot.textContent = message;
    input.classList.add("input-invalid");
    input.setAttribute("aria-invalid", "true");
    input.setAttribute("aria-describedby", slot.id);
  }

  function clearErrors(form) {
    form.querySelectorAll(".field-error").forEach(el => el.remove());
    form.querySelectorAll(".input-invalid").forEach(el => {
      el.classList.remove("input-invalid");
      el.removeAttribute("aria-invalid");
      el.removeAttribute("aria-describedby");
    });
    const box = form.querySelector(".form-message");
    if (box) {
      box.textContent = "";
      box.className = "form-message";
    }
  }

  function formMessage(form, text, kind) {
    let box = form.querySelector(".form-message");
    if (!box) {
      box = document.createElement("div");
      box.setAttribute("role", "status");
      form.appendChild(box);
    }
    box.className = "form-message " + (kind || "");
    box.textContent = text;
  }

  // fieldMap: server field name -> input element id
  function applyErrors(form, errors, fieldMap) {
    let first = null;
    Object.keys(errors).forEach(key => {
      if (key === "form") return;
      const input = document.getElementById(fieldMap[key] || key);
      if (input) {
        showFieldError(input, errors[key]);
        if (!first) first = input;
      }
    });
    if (errors.form) {
      formMessage(form, errors.form, "is-error");
    } else if (first) {
      formMessage(form, "Please fix the highlighted fields and try again.", "is-error");
    }
    if (first) first.focus();
  }

  function setBusy(form, busy) {
    const btn = form.querySelector('button[type="submit"]');
    if (!btn) return;
    if (busy) {
      btn.dataset.label = btn.innerHTML;
      btn.disabled = true;
      btn.textContent = "Sending…";
    } else {
      btn.disabled = false;
      if (btn.dataset.label) btn.innerHTML = btn.dataset.label;
    }
  }

  function val(id) {
    const el = document.getElementById(id);
    return el ? el.value.trim() : "";
  }

  function checked(id) {
    const el = document.getElementById(id);
    return !!(el && el.checked);
  }

  function addHoneypot(form, id) {
    if (document.getElementById(id)) return;
    const wrap = document.createElement("div");
    wrap.className = "hp-field";
    wrap.setAttribute("aria-hidden", "true");
    wrap.innerHTML = `<label for="${id}">Leave this empty</label><input type="text" id="${id}" name="website" tabindex="-1" autocomplete="off" />`;
    form.appendChild(wrap);
  }

  // ---- Request Finance: step 1 --------------------------------------------

  const STEP1_FIELDS = {
    name: "fin-name",
    mobile: "fin-mobile",
    email: "fin-email",
    province: "fin-province",
    equipment_type: "fin-equipment",
    origin: "fin-origin",
    price_band: "fin-price",
    timeline: "fin-timeline",
    entity_type: "fin-entity",
    machine_details: "fin-details",
    consent_share: "fin-consent-share",
  };

  function validateStep1(payload) {
    const errors = {};
    if (payload.name.length < 2) errors.name = "Please enter your full name (and farm or company name).";
    if (!MOBILE_RE.test(payload.mobile.replace(/[\s\-()]/g, ""))) {
      errors.mobile = "Please enter a valid mobile number, e.g. 082 555 0199 or +27 82 555 0199.";
    }
    if (!EMAIL_RE.test(payload.email)) errors.email = "Please enter a valid email address.";
    if (!payload.consent_share) {
      errors.consent_share = "We need your POPIA consent to share your enquiry with a finance broker. Please tick the required consent box.";
    }
    return errors;
  }

  async function submitStep1(e) {
    e.preventDefault();
    const form = document.getElementById("finance-step1-form");
    clearErrors(form);

    const payload = {
      name: val("fin-name"),
      mobile: val("fin-mobile"),
      email: val("fin-email"),
      whatsapp_ok: checked("fin-whatsapp"),
      province: val("fin-province"),
      equipment_type: val("fin-equipment"),
      origin: val("fin-origin"),
      price_band: val("fin-price"),
      timeline: val("fin-timeline"),
      entity_type: val("fin-entity"),
      machine_details: val("fin-details"),
      consent_share: checked("fin-consent-share"),
      consent_marketing: checked("fin-consent-marketing"),
      source: val("fin-source") || "direct_nav_tab",
      website: val("fin-website"),
    };

    const clientErrors = validateStep1(payload);
    if (Object.keys(clientErrors).length) {
      applyErrors(form, clientErrors, STEP1_FIELDS);
      return;
    }

    setBusy(form, true);
    const result = await postJSON("/api/leads/create/", payload);
    setBusy(form, false);
    if (!result.ok) {
      applyErrors(form, result.errors, STEP1_FIELDS);
      return;
    }

    // Mirror into this browser's demo table
    if (typeof getLeads === "function" && typeof saveLeads === "function") {
      const leads = getLeads();
      leads.unshift(result.lead);
      saveLeads(leads);
    }
    activeLeadId = result.lead_ref;

    formMessage(form, `Thanks! Your enquiry was saved (reference ${result.lead_ref}).`, "is-success");
    const step2Box = document.getElementById("finance-step2-box");
    step2Box.classList.add("active");
    document.getElementById("step1-grade-preview").innerHTML =
      `Ref <strong>${result.lead_ref}</strong> · Initial Grade: <span class="grade-badge grade-${result.grade}">${result.grade}</span>`;
    step2Box.scrollIntoView({ behavior: "smooth" });
  }

  // ---- Request Finance: step 2 --------------------------------------------

  const STEP2_FIELDS = {
    years_trading: "s2-years",
    turnover_band: "s2-turnover",
    deposit_available: "s2-deposit",
    statements_ready: "s2-statements",
    specific_quote_link: "s2-quote",
  };

  async function submitStep2(e) {
    e.preventDefault();
    const form = document.getElementById("finance-step2-form");
    clearErrors(form);
    const payload = {
      years_trading: val("s2-years"),
      turnover_band: val("s2-turnover"),
      deposit_available: val("s2-deposit"),
      statements_ready: val("s2-statements"),
      specific_quote_link: val("s2-quote"),
    };
    setBusy(form, true);
    const result = await postJSON("/api/leads/step2/", payload);
    setBusy(form, false);
    if (!result.ok) {
      applyErrors(form, result.errors, STEP2_FIELDS);
      return;
    }
    if (typeof getLeads === "function" && typeof saveLeads === "function") {
      const leads = getLeads();
      const idx = leads.findIndex(l => l.id === result.lead_ref);
      if (idx !== -1) leads[idx] = result.lead;
      else leads.unshift(result.lead);
      saveLeads(leads);
    }
    switchTab("leads");
  }

  // ---- Free Buyer's Pack --------------------------------------------------

  const BP_FIELDS = { name: "bp-name", email: "bp-email", interest: "bp-interest", consent: "bp-consent" };

  async function submitBuyersPack(e) {
    e.preventDefault();
    const form = document.getElementById("buyers-pack-form");
    const msg = document.getElementById("bp-success-msg");
    clearErrors(form);
    msg.style.display = "none";

    const payload = {
      name: val("bp-name"),
      email: val("bp-email"),
      interest: val("bp-interest"),
      consent: checked("bp-consent"),
      source: "buyers_pack_tab",
      website: val("bp-website"),
    };
    const errors = {};
    if (payload.name.length < 2) errors.name = "Please enter your first name.";
    if (!EMAIL_RE.test(payload.email)) errors.email = "Please enter a valid email address.";
    if (!payload.consent) errors.consent = "Please tick the POPIA consent box so we can email you the Buyer's Pack.";
    if (Object.keys(errors).length) {
      applyErrors(form, errors, BP_FIELDS);
      return;
    }

    setBusy(form, true);
    const result = await postJSON("/api/buyers-pack/", payload);
    setBusy(form, false);
    if (!result.ok) {
      applyErrors(form, result.errors, BP_FIELDS);
      return;
    }
    msg.style.display = "block";
    msg.textContent = "";
    const strong = document.createElement("strong");
    strong.textContent = result.email;
    msg.append(`✅ Thanks! Your request for the 2026 SA Buyer's Pack (${result.interest}) is saved and will be sent to `, strong,
      ". In the meantime, see Guide D2 (Finance Checklist) or Guide A2 (50-Point Tractor Inspection) in the Articles tab.");
    form.reset();
  }

  // Expose for the inline onsubmit="..." handlers in index.html
  window.submitStep1 = submitStep1;
  window.submitStep2 = submitStep2;
  window.submitBuyersPack = submitBuyersPack;

  document.addEventListener("DOMContentLoaded", () => {
    ["finance-step1-form", "finance-step2-form", "buyers-pack-form"].forEach(id => {
      const form = document.getElementById(id);
      if (form) form.setAttribute("novalidate", "");
    });
    const f1 = document.getElementById("finance-step1-form");
    const bp = document.getElementById("buyers-pack-form");
    if (f1) addHoneypot(f1, "fin-website");
    if (bp) addHoneypot(bp, "bp-website");
    // Clear a field's error as soon as the visitor fixes it
    document.addEventListener("input", ev => {
      const el = ev.target;
      if (el && el.classList && el.classList.contains("input-invalid")) {
        el.classList.remove("input-invalid");
        const slot = document.getElementById(el.id + "-error");
        if (slot) slot.remove();
      }
    });
    document.addEventListener("change", ev => {
      const el = ev.target;
      if (el && el.type === "checkbox" && el.checked) {
        el.classList.remove("input-invalid");
        const slot = document.getElementById(el.id + "-error");
        if (slot) slot.remove();
      }
    });
  });
})();
