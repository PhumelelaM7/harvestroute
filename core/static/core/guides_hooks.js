// HarvestRoute /guides/ deep links:
//   /guides/?q=compact+tractor   -> pre-fills and filters the article search
//   /guides/?tab=finance or #finance (also buyers-pack, dealer-widget, leads)
//   /guides/?article=C2 or #article-C2 -> opens that article
(function () {
  const TABS = ["articles", "finance", "buyers-pack", "dealer-widget", "leads"];

  function applyDeepLink() {
    const params = new URLSearchParams(window.location.search);
    const hash = window.location.hash.replace(/^#/, "");

    const q = (params.get("q") || "").trim().slice(0, 120);
    if (q) {
      const search = document.getElementById("article-search");
      if (search) {
        search.value = q;
        if (typeof setCategory === "function") setCategory("All");
        else renderArticles();
      }
    }

    let tab = (params.get("tab") || "").toLowerCase();
    if (!tab && TABS.includes(hash)) tab = hash;
    if (TABS.includes(tab) && tab !== "articles" && typeof switchTab === "function") {
      switchTab(tab);
      return;
    }

    let code = params.get("article") || "";
    if (!code && hash.toLowerCase().startsWith("article-")) code = hash.slice(8);
    code = code.toUpperCase();
    if (code && typeof ARTICLES !== "undefined" && typeof openArticle === "function") {
      const article = ARTICLES.find(a => (a.code || "").toUpperCase() === code);
      if (article) openArticle(article.id);
    }
  }

  // Runs after the page's own DOMContentLoaded setup (renderArticles etc.)
  document.addEventListener("DOMContentLoaded", applyDeepLink);
  window.addEventListener("hashchange", applyDeepLink);
})();
