// HarvestRoute: finance repayment calculator
// Shared by the Request Finance tab (#calc-box) and the landing page (#landing-calc).

// Turns 12345.6 into "R12 345,60"
function formatRand(amount) {
  return "R" + amount.toLocaleString("en-ZA", {
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  });
}

// Standard loan formula: the monthly payment for a loan
function monthlyPayment(loan, annualRate, months) {
  const monthlyRate = annualRate / 100 / 12;
  if (monthlyRate === 0) {
    return loan / months;
  }
  return (loan * monthlyRate) / (1 - Math.pow(1 + monthlyRate, -months));
}

// Works out deposit, amount financed, monthly payment and total paid
function repaymentEstimate(price, depositPercent, annualRate, months) {
  const deposit = (price * depositPercent) / 100;
  const loan = price - deposit;
  const monthly = monthlyPayment(loan, annualRate, months);
  return { deposit, loan, monthly, totalPaid: monthly * months + deposit };
}

// Wires up a calculator box. `prefix` is the start of the input ids,
// e.g. "calc" -> calc-price, calc-deposit, calc-rate, calc-term, calc-result.
function initCalculator(boxId, prefix) {
  const box = document.getElementById(boxId);
  const result = document.getElementById(prefix + "-result");
  if (!box || !result) return;

  function update() {
    const price = Number(document.getElementById(prefix + "-price").value);
    const depositPercent = Number(document.getElementById(prefix + "-deposit").value);
    const rate = Number(document.getElementById(prefix + "-rate").value);
    const months = Number(document.getElementById(prefix + "-term").value);

    if (price <= 0 || months <= 0) {
      result.textContent = "Enter a machine price to see your estimate.";
      return;
    }

    const est = repaymentEstimate(price, depositPercent, rate, months);
    result.innerHTML = `
      <strong>About ${formatRand(est.monthly)} per month</strong> for ${months} months<br>
      Deposit: ${formatRand(est.deposit)} · Amount financed: ${formatRand(est.loan)}<br>
      Total you'd pay: ${formatRand(est.totalPaid)}
    `;
  }

  // Recalculate every time the user types or changes a dropdown
  box.addEventListener("input", update);
  box.addEventListener("change", update);
  update();
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { formatRand, monthlyPayment, repaymentEstimate };
}

if (typeof document !== "undefined") {
  initCalculator("calc-box", "calc");
  initCalculator("landing-calc", "lcalc");
}
