// menu a tendina del Codex: mostra solo i blocchi (o le righe) col valore scelto.
// Senza JavaScript si vedono tutti. Il valore si può passare nell'indirizzo (?tier=3) e resta finché la scheda è aperta.
(function () {
  document.documentElement.classList.add("js-sel");
  function chiave(k) { return "codex:" + location.pathname + ":" + k; }
  function mostra(s) {
    var k = s.getAttribute("data-sel"), v = s.value;
    document.querySelectorAll('[data-blocco="' + k + '"]').forEach(function (el) { el.hidden = el.getAttribute("data-v") !== v; });
    try { sessionStorage.setItem(chiave(k), v); } catch (e) {}
  }
  function avvia() {
    document.querySelectorAll("select[data-sel]").forEach(function (s) {
      var k = s.getAttribute("data-sel"), v = new URLSearchParams(location.search).get(k);
      if (!v) { try { v = sessionStorage.getItem(chiave(k)); } catch (e) {} }
      if (v && s.querySelector('option[value="' + v + '"]')) s.value = v;
      s.addEventListener("change", function () { mostra(s); });
      mostra(s);
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", avvia); else avvia();
})();
