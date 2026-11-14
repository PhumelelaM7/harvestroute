// HarvestRoute landing page: use a shorter search placeholder on narrow screens
(function () {
  const input = document.getElementById("hero-q");
  if (!input) return;
  const full = input.getAttribute("placeholder");
  const short = "e.g. 45hp compact tractor under R400k";
  const mq = window.matchMedia("(max-width: 720px)");
  function apply() { input.setAttribute("placeholder", mq.matches ? short : full); }
  apply();
  if (mq.addEventListener) mq.addEventListener("change", apply);
})();
