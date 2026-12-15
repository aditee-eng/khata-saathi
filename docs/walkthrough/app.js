/* Khata Saathi walkthrough — small, dependency-free interactions. */
(function () {
  "use strict";

  var reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------------------------------------------------- reveal on scroll */
  var reveals = document.querySelectorAll(".reveal");
  if (!("IntersectionObserver" in window) || reduceMotion) {
    reveals.forEach(function (el) { el.classList.add("in"); });
  } else {
    var revealObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("in");
          revealObs.unobserve(entry.target);
        }
      });
    }, { rootMargin: "0px 0px -7% 0px", threshold: 0.06 });
    reveals.forEach(function (el) { revealObs.observe(el); });
  }

  /* ---------------------------------------------------- progress + nav */
  var progress = document.getElementById("progress");
  var navLinks = Array.prototype.slice.call(document.querySelectorAll(".acts a[data-nav]"));
  var acts = Array.prototype.slice.call(document.querySelectorAll("section.act[data-act]"));

  function onScroll() {
    var doc = document.documentElement;
    var max = doc.scrollHeight - window.innerHeight;
    var ratio = max > 0 ? Math.min(1, Math.max(0, window.scrollY / max)) : 0;
    if (progress) progress.style.width = (ratio * 100).toFixed(2) + "%";

    var current = null;
    var marker = window.innerHeight * 0.38;
    acts.forEach(function (sec) {
      if (sec.getBoundingClientRect().top <= marker) current = sec.getAttribute("data-act");
    });
    navLinks.forEach(function (a) {
      if (a.getAttribute("data-nav") === current) a.setAttribute("aria-current", "true");
      else a.removeAttribute("aria-current");
    });
  }
  var ticking = false;
  window.addEventListener("scroll", function () {
    if (ticking) return;
    ticking = true;
    window.requestAnimationFrame(function () { onScroll(); ticking = false; });
  }, { passive: true });
  window.addEventListener("resize", onScroll);
  onScroll();

  /* ---------------------------------------------------- act 1: two readers */
  var choiceBtns = Array.prototype.slice.call(document.querySelectorAll("[data-choose]"));
  var readerResult = document.getElementById("reader-result");

  function choose(which) {
    choiceBtns.forEach(function (b) {
      b.setAttribute("aria-pressed", b.getAttribute("data-choose") === which ? "true" : "false");
    });
    if (!readerResult) return;
    if (which === "ai") {
      readerResult.className = "result result--ok";
      readerResult.innerHTML =
        '<p class="result__verdict">Confirmed: 0.3500 ha</p>' +
        '<p>A clerk’s pen stroke over the 3 looked like an 8 to the scanner. The operator decides; the log records who confirmed it and when.</p>' +
        '<p class="calc">0.3500 + 0.2500 + 0.2000 = 0.8000 ha ✓ matches the total on the record</p>';
    } else {
      readerResult.className = "result result--warn";
      readerResult.innerHTML =
        '<p class="result__verdict">0.8500 ≠ the record</p>' +
        '<p>0.8500 + 0.2500 + 0.2000 = 1.3000, but the total on the record is 0.8000. The arithmetic check catches it even when a person agrees — it goes back to a person.</p>' +
        '<p class="calc">✗ 1.3000 ≠ 0.8000 — plot 112 is asked about again</p>' +
        '<button type="button" class="btn btn--small" data-retry>Choose 0.3500 instead</button>';
      var retry = readerResult.querySelector("[data-retry]");
      if (retry) retry.addEventListener("click", function () { choose("ai"); });
    }
  }
  choiceBtns.forEach(function (b) {
    b.setAttribute("aria-pressed", "false");
    b.addEventListener("click", function () { choose(b.getAttribute("data-choose")); });
  });

  /* ---------------------------------------------------- act 3: Sunita */
  var toldBtn = document.getElementById("sunita-told");
  var objectBtn = document.getElementById("sunita-object");
  var objectionResult = document.getElementById("objection-result");

  function sunita(which) {
    if (toldBtn) toldBtn.setAttribute("aria-pressed", which === "told" ? "true" : "false");
    if (objectBtn) objectBtn.setAttribute("aria-pressed", which === "object" ? "true" : "false");
    if (!objectionResult) return;
    if (which === "object") {
      objectionResult.innerHTML =
        '<span class="panel-label">What happens next</span>' +
        '<span class="objection__stamp">Nothing is filed</span>' +
        '<h3 class="objection__title">Sunita objects. The case stops.</h3>' +
        '<p class="objection__body">An objection cannot be made to disappear — not by a new draft, and not by a later “agree” under family pressure. The operator cannot file around it.</p>' +
        '<p class="objection__path">Tier 3 · disagreement → neutral summary → free mediation<br>agreed → Tier 2 · settlement<br>not agreed → Tier 4 · lawyer + free legal aid</p>';
    } else {
      objectionResult.innerHTML =
        '<span class="panel-label">What happens next</span>' +
        '<span class="objection__stamp objection__stamp--green">Recorded: told</span>' +
        '<h3 class="objection__title">She has been told. The file may move — on her terms.</h3>' +
        '<p class="objection__body">Her answer is recorded for this exact draft. Filing still needs every heir to answer this draft and a share-holding heir to approve it. Her objection button stays on her page.</p>' +
        '<p class="objection__path">Next gate: all 5 heirs answer this draft · one share-holder approves this draft · then file</p>';
    }
  }
  if (toldBtn) toldBtn.addEventListener("click", function () { sunita("told"); });
  if (objectBtn) objectBtn.addEventListener("click", function () { sunita("object"); });

  /* ---------------------------------------------------- act 4: papers */
  var fixBtns = Array.prototype.slice.call(document.querySelectorAll("[data-fix]"));
  fixBtns.forEach(function (btn) {
    btn.setAttribute("aria-pressed", "false");
    btn.addEventListener("click", function () {
      var key = btn.getAttribute("data-fix");
      var card = document.querySelector('[data-issue="' + key + '"]');
      if (!card) return;
      var on = card.classList.toggle("is-fixed");
      btn.setAttribute("aria-pressed", on ? "true" : "false");
      var status = card.querySelector(".issue__status");
      var tag = card.querySelector(".issue__top .tag");
      if (key === "name") {
        btn.textContent = on ? "Undo" : "Draft the affidavit";
        if (status) status.textContent = on ? "Fixed · affidavit drafted" : "Not drafted yet";
        if (tag) tag.textContent = on ? "Fixed · name" : "Open problem · name";
      } else {
        btn.textContent = on ? "Undo" : "Add the paper";
        if (status) status.textContent = on ? "Fixed · register added" : "Missing";
        if (tag) tag.textContent = on ? "Fixed · paper" : "Open problem · missing paper";
      }
    });
  });

  /* ---------------------------------------------------- act 5: tamper */
  var tamperBtn = document.getElementById("tamper-btn");
  var tamperOut = document.getElementById("tamper-out");
  var tamperTimer = null;
  var tamperLines = [
    "$ UPDATE events SET actor='tamper' WHERE id=1;",
    "Error: stepping, events cannot be changed (19)",
    "",
    "$ DELETE FROM events WHERE id=1;",
    "Error: stepping, events cannot be deleted (19)"
  ];
  if (tamperBtn && tamperOut) {
    tamperBtn.addEventListener("click", function () {
      if (tamperTimer) window.clearInterval(tamperTimer);
      tamperOut.classList.add("show");
      if (reduceMotion) {
        tamperOut.textContent = tamperLines.join("\n");
        return;
      }
      var i = 0;
      tamperOut.textContent = "";
      tamperTimer = window.setInterval(function () {
        i += 1;
        tamperOut.textContent = tamperLines.slice(0, i).join("\n");
        if (i >= tamperLines.length) {
          window.clearInterval(tamperTimer);
          tamperTimer = null;
        }
      }, 190);
      tamperBtn.textContent = "The database refused — try again";
    });
  }
})();
