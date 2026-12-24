// Mobile menu and publication filters. No external dependencies.
(function () {
  var btn = document.querySelector(".menu"), nav = document.querySelector(".nav");
  if (btn) btn.addEventListener("click", function () {
    var open = nav.classList.toggle("open");
    btn.setAttribute("aria-expanded", open);
  });

  var publist = document.getElementById("publist");
  if (!publist) return;
  var type = "all", topics = new Set(), q = document.getElementById("q"), shown = document.getElementById("shown");

  function apply() {
    var term = (q.value || "").toLowerCase().trim(), n = 0;
    publist.querySelectorAll(".pub").forEach(function (li) {
      var ok = (type === "all" || li.dataset.type === type);
      if (ok && topics.size) {
        var t = li.dataset.topics.split("|");
        topics.forEach(function (x) { if (t.indexOf(x) < 0) ok = false; });
      }
      if (ok && term) ok = li.textContent.toLowerCase().indexOf(term) >= 0;
      li.hidden = !ok; if (ok) n++;
    });
    publist.querySelectorAll(".yeargroup").forEach(function (g) {
      g.hidden = !g.querySelector(".pub:not([hidden])");
    });
    shown.textContent = "Showing " + n + " publication" + (n === 1 ? "" : "s") + ".";
  }

  document.querySelectorAll(".type").forEach(function (b) {
    b.addEventListener("click", function () {
      document.querySelectorAll(".type").forEach(function (x) { x.classList.remove("on"); });
      b.classList.add("on"); type = b.dataset.type; apply();
    });
  });
  document.querySelectorAll(".topic").forEach(function (b) {
    b.addEventListener("click", function () {
      var t = b.dataset.topic;
      if (topics.has(t)) { topics.delete(t); b.classList.remove("on"); } else { topics.add(t); b.classList.add("on"); }
      apply();
    });
  });
  q.addEventListener("input", apply);
  apply();
})();
