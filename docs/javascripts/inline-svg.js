/* SVG görsellerini satır içine alır; tema değişkenleri koyu/açık modda uygulanır. */
(function () {
  async function inline(img) {
    if (!img.src || img.dataset.inlined) {
      return;
    }
    img.dataset.inlined = "1";
    try {
      var response = await fetch(img.src);
      if (!response.ok) {
        return;
      }
      var text = await response.text();
      var doc = new DOMParser().parseFromString(text, "image/svg+xml");
      var svg = doc.documentElement;
      if (!svg || svg.nodeName.toLowerCase() !== "svg") {
        return;
      }
      svg.classList.add("svg-inline");
      if (img.alt) {
        svg.setAttribute("aria-label", img.alt);
      }
      img.replaceWith(svg);
    } catch (err) {
      /* Görsel img olarak kalır; içerik kaybolmaz. */
    }
  }

  function run() {
    document.querySelectorAll('img[src*=".svg"]').forEach(function (img) {
      inline(img);
    });
  }

  if (typeof document$ !== "undefined") {
    document$.subscribe(run);
  } else {
    document.addEventListener("DOMContentLoaded", run);
  }
})();
