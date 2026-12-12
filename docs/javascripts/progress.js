/* Görev listesini tarayıcıda hatırlar. İlerleme bu makinede kalır. */
(function () {
  function bind() {
    var key = "mlops-progress:" + location.pathname;
    document.querySelectorAll(".task-list-item input[type=checkbox]").forEach(function (box, index) {
      var id = key + ":" + index;
      box.disabled = false;
      box.checked = localStorage.getItem(id) === "1";
      box.addEventListener("change", function () {
        localStorage.setItem(id, box.checked ? "1" : "0");
      });
    });
  }

  if (typeof document$ !== "undefined") {
    document$.subscribe(bind);
  } else {
    document.addEventListener("DOMContentLoaded", bind);
  }
})();
