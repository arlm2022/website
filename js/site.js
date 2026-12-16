/* ARLM e.V. – kleine Verbesserungen für Handy und Desktop.
   Ohne dieses Skript funktioniert die Seite genauso, nur ohne Menü-Knopf,
   Bildansicht und mitlaufendes Inhaltsverzeichnis. Keine externen Dienste. */
(function () {
  "use strict";
  var doc = document.documentElement;
  doc.classList.add("js");
  var zh = /^zh/.test(doc.lang);
  var T = zh
    ? { menu: "菜单", close: "关闭", prev: "上一张", next: "下一张", image: "图片" }
    : { menu: "Menü", close: "Schließen", prev: "Vorheriges Bild", next: "Nächstes Bild", image: "Bild" };
  var mobile = window.matchMedia("(max-width: 760px)");

  /* ---------- Menü auf dem Handy ---------- */
  function initMenu() {
    var top = document.querySelector(".top");
    var nav = top && top.querySelector("nav");
    if (!nav) return;
    nav.id = nav.id || "hauptnav";

    var lang = nav.querySelector(".lang");
    if (lang) {
      var quick = lang.cloneNode(true);
      quick.classList.add("lang-quick");
      top.querySelector(".wrap").appendChild(quick);
    }

    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "burger";
    btn.setAttribute("aria-controls", nav.id);
    btn.setAttribute("aria-expanded", "false");
    btn.setAttribute("aria-label", T.menu);
    btn.innerHTML = "<span></span><span></span><span></span>";
    top.querySelector(".wrap").appendChild(btn);

    function set(open) {
      top.classList.toggle("open", open);
      btn.setAttribute("aria-expanded", String(open));
      btn.setAttribute("aria-label", open ? T.close : T.menu);
    }
    btn.addEventListener("click", function () { set(!top.classList.contains("open")); });
    nav.addEventListener("click", function (e) { if (e.target.closest("a")) set(false); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && top.classList.contains("open")) { set(false); btn.focus(); }
    });
    document.addEventListener("click", function (e) {
      if (top.classList.contains("open") && !top.contains(e.target)) set(false);
    });
    mobile.addEventListener("change", function () { set(false); });
  }

  /* ---------- Aktiver Abschnitt (Startseite) und § (Satzung) ---------- */
  function spy(links, cls) {
    if (!("IntersectionObserver" in window) || !links.length) return;
    var map = new Map();
    links.forEach(function (a) {
      var id = decodeURIComponent(a.hash.slice(1));
      var el = id && document.getElementById(id);
      if (el) map.set(el, a);
    });
    var visible = new Set();
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { en.isIntersecting ? visible.add(en.target) : visible.delete(en.target); });
      var first = null;
      map.forEach(function (a, el) { if (!first && visible.has(el)) first = el; });
      links.forEach(function (a) { a.classList.remove(cls); });
      if (first) map.get(first).classList.add(cls);
    }, { rootMargin: "-90px 0px -55% 0px" });
    map.forEach(function (a, el) { io.observe(el); });
  }

  function initSpy() {
    var navLinks = Array.prototype.slice.call(document.querySelectorAll('.top nav a[href^="#"]'));
    spy(navLinks, "here");

    var toc = document.querySelector(".doc .toc");
    if (!toc) return;
    var tocLinks = Array.prototype.slice.call(toc.querySelectorAll("a"));
    tocLinks.forEach(function (a) {
      var h = document.getElementById(a.hash.slice(1));
      if (!h) return;
      var t = document.createElement("span");
      t.className = "t";
      t.textContent = h.textContent.replace(/^§\s*\d+\s*/, "");
      a.appendChild(t);
    });
    // Abschnitte = vom h2 bis zum nächsten h2
    var heads = tocLinks.map(function (a) { return document.getElementById(a.hash.slice(1)); });
    heads.forEach(function (h, i) {
      if (!h) return;
      var sec = document.createElement("section");
      sec.id = h.id; h.removeAttribute("id");
      h.parentNode.insertBefore(sec, h);
      var n = h;
      while (n && n !== heads[i + 1] && !(n.classList && n.classList.contains("toc"))) {
        var next = n.nextSibling; sec.appendChild(n); n = next;
      }
    });
    spy(tocLinks, "here");
  }

  /* ---------- Bildansicht (Aktuelles) ---------- */
  function initLightbox() {
    var links = Array.prototype.slice.call(document.querySelectorAll(".media a"));
    if (!links.length || typeof HTMLDialogElement !== "function") return;

    var dlg = document.createElement("dialog");
    dlg.className = "lb";
    dlg.setAttribute("aria-label", T.image);
    dlg.innerHTML =
      '<figure><img alt=""><figcaption><span class="cap"></span> <span class="num"></span></figcaption></figure>' +
      '<button type="button" class="lb-btn lb-close" aria-label="' + T.close + '"><span aria-hidden="true">×</span></button>' +
      '<button type="button" class="lb-btn lb-prev" aria-label="' + T.prev + '"><span aria-hidden="true">‹</span></button>' +
      '<button type="button" class="lb-btn lb-next" aria-label="' + T.next + '"><span aria-hidden="true">›</span></button>';
    document.body.appendChild(dlg);
    var img = dlg.querySelector("img"), cap = dlg.querySelector(".cap"), num = dlg.querySelector(".num");
    var cur = 0, opener = null;

    function show(i) {
      cur = (i + links.length) % links.length;
      var a = links[cur], thumb = a.querySelector("img");
      img.src = a.href;
      img.alt = thumb ? thumb.alt : "";
      var post = a.closest("article");
      var h = post && post.querySelector("h3");
      cap.textContent = (h ? h.textContent + " – " : "") + img.alt;
      num.textContent = (cur + 1) + " / " + links.length;
    }
    function open(i) {
      opener = document.activeElement;
      show(i);
      dlg.showModal();
      doc.classList.add("lb-open");
    }
    dlg.addEventListener("close", function () {
      doc.classList.remove("lb-open");
      img.removeAttribute("src");
      if (opener) opener.focus();
    });

    links.forEach(function (a, i) {
      a.addEventListener("click", function (e) {
        if (e.ctrlKey || e.metaKey || e.shiftKey || e.button > 0) return;
        e.preventDefault(); open(i);
      });
    });
    dlg.querySelector(".lb-close").addEventListener("click", function () { dlg.close(); });
    dlg.querySelector(".lb-prev").addEventListener("click", function () { show(cur - 1); });
    dlg.querySelector(".lb-next").addEventListener("click", function () { show(cur + 1); });
    dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });
    dlg.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft") show(cur - 1);
      if (e.key === "ArrowRight") show(cur + 1);
    });
    // Wischen auf dem Handy
    var x0 = null;
    dlg.addEventListener("pointerdown", function (e) { if (e.pointerType !== "mouse") x0 = e.clientX; });
    dlg.addEventListener("pointerup", function (e) {
      if (x0 === null) return;
      var dx = e.clientX - x0; x0 = null;
      if (Math.abs(dx) > 50) show(cur + (dx < 0 ? 1 : -1));
    });
  }

  function init() { initMenu(); initSpy(); initLightbox(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
