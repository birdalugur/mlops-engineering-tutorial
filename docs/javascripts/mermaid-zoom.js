/* Mermaid diyagramına tıklayınca büyütür. Material kendi Mermaid çalıştırıcısını kullanır. */
(function () {
  function openZoom(node) {
    var overlay = document.createElement("div");
    overlay.className = "mlops-zoom";
    overlay.setAttribute("role", "dialog");
    overlay.setAttribute("aria-label", "Diyagramı büyüt");
    var clone = node.cloneNode(true);
    overlay.appendChild(clone);
    overlay.addEventListener("click", function () {
      overlay.remove();
    });
    document.body.appendChild(overlay);
  }

  function bind() {
    document.querySelectorAll(".mermaid").forEach(function (el) {
      if (el.dataset.zoomBound) {
        return;
      }
      el.dataset.zoomBound = "1";
      el.addEventListener("click", function (event) {
        event.preventDefault();
        openZoom(el);
      });
    });
  }

  if (typeof document$ !== "undefined") {
    document$.subscribe(bind);
  } else {
    document.addEventListener("DOMContentLoaded", bind);
  }
})();
