// Mobile menu and publication filters. No external dependencies.
(function () {
  var btn = document.querySelector(".menu"), nav = document.querySelector(".nav");
  if (btn) btn.addEventListener("click", function () {
    var open = nav.classList.toggle("open");
    btn.setAttribute("aria-expanded", open);
  });

  // Links to interactive slides show a small picture of the slide. The general link (slide 1) alternates between a few slides.
  var links = document.querySelectorAll('main a[href^="slides/#slide-"]:not([target="deck"])');
  if (links.length && window.matchMedia("(hover: hover)").matches) {
    var box, img, note, wait, cycle, calm = window.matchMedia("(prefers-reduced-motion: reduce)").matches, tour = [10, 7, 5, 11];
    var src = function (n) { return "assets/img/slides/slide-" + n + ".webp"; };
    var hide = function () { clearTimeout(wait); clearInterval(cycle); if (box) box.classList.remove("on"); };
    var show = function (a) {
      if (!box) {
        box = document.createElement("div"); box.className = "peek"; box.setAttribute("aria-hidden", "true");
        img = box.appendChild(document.createElement("img")); img.alt = ""; note = box.appendChild(document.createElement("span"));
        document.body.appendChild(box);
      }
      var n = +a.getAttribute("href").split("-").pop(), i = 0;
      img.src = src(n === 1 ? tour[0] : n); note.textContent = n === 1 ? "12 interactive slides, click to open" : "Slide " + n + ", click to open";
      if (n === 1) {
        tour.forEach(function (k) { new Image().src = src(k); });
        if (!calm) cycle = setInterval(function () { img.src = src(tour[++i % tour.length]); }, 1500);
      }
      var r = a.getClientRects()[0], h = box.offsetHeight || 236;
      box.style.left = Math.max(10, Math.min(r.left, innerWidth - 382)) + "px";
      box.style.top = (r.bottom + h + 16 < innerHeight ? r.bottom + 8 : Math.max(70, r.top - h - 8)) + "px";
      box.classList.add("on");
    };
    links.forEach(function (a) {
      a.addEventListener("mouseenter", function () { hide(); wait = setTimeout(show, 180, a); });
      a.addEventListener("focus", function () { if (a.matches(":focus-visible")) { hide(); show(a); } });
      ["mouseleave", "blur", "click"].forEach(function (e) { a.addEventListener(e, hide); });
    });
    addEventListener("scroll", hide, { passive: true });
  }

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
