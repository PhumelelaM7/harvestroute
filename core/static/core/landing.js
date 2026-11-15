// HarvestRoute landing page: use a shorter search placeholder on narrow screens
(function () {
  const input = document.getElementById("hero-q");
  if (!input) return;
  const full = input.getAttribute("placeholder");
  const short = "e.g. used TLB from the UK";
  const mq = window.matchMedia("(max-width: 720px)");
  function apply() { input.setAttribute("placeholder", mq.matches ? short : full); }
  apply();
  if (mq.addEventListener) mq.addEventListener("change", apply);
})();
