/* ARLM e.V. – kleine Verbesserungen für Handy und Desktop.
   Ohne dieses Skript funktioniert die Seite genauso, nur ohne Menü-Knopf,
   Bildansicht und mitlaufendes Inhaltsverzeichnis. Keine externen Dienste. */
(function () {
  "use strict";
  var doc = document.documentElement;
  doc.classList.add("js");
  var zh = /^zh/.test(doc.lang);
  var T = zh
    ? { menu: "菜单", close: "关闭", prev: "上一张", next: "下一张", image: "图片", pause: "暂停视频", play: "播放视频" }
    : { menu: "Menü", close: "Schließen", prev: "Vorheriges Bild", next: "Nächstes Bild", image: "Bild", pause: "Video anhalten", play: "Video abspielen" };
  var mobile = window.matchMedia("(max-width: 760px)");
  var still = window.matchMedia("(prefers-reduced-motion: reduce)");

  /* Kleiner SPIKE-Roboter von oben, Fahrtrichtung rechts (Linienfolger und Spiel) */
  var BOT_SVG =
    '<svg viewBox="0 0 48 40" xmlns="http://www.w3.org/2000/svg">' +
    '<rect x="9" y="0" width="17" height="8" rx="2" fill="#141414"/>' +
    '<rect x="9" y="32" width="17" height="8" rx="2" fill="#141414"/>' +
    '<rect x="3" y="5" width="36" height="30" rx="7" fill="#ffe100" stroke="#141414" stroke-width="3"/>' +
    '<rect x="11" y="12" width="17" height="16" rx="3" fill="#141414"/>' +
    '<rect x="20" y="15" width="4" height="4" rx="1" fill="#fff"/>' +
    '<rect x="20" y="21" width="4" height="4" rx="1" fill="#fff"/>' +
    '<circle class="sensor" cx="42" cy="20" r="4.5" fill="#d7261e" stroke="#141414" stroke-width="2.5"/>' +
    "</svg>";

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

  /* ---------- Hero-Video: Pause-Knopf, bei "weniger Bewegung" angehalten ---------- */
  function initVideo() {
    var v = document.querySelector(".shot video");
    if (!v) return;
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "vid-btn";
    function sync() {
      var on = !v.paused;
      btn.setAttribute("aria-label", on ? T.pause : T.play);
      btn.setAttribute("aria-pressed", on ? "false" : "true");
      btn.classList.toggle("paused", !on);
    }
    btn.addEventListener("click", function () {
      if (v.paused) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } else v.pause();
    });
    v.addEventListener("play", sync);
    v.addEventListener("pause", sync);
    if (still.matches) { v.removeAttribute("autoplay"); v.pause(); }
    v.parentNode.appendChild(btn);
    sync();
  }


  /* ---------- Linienfolger: kleiner Roboter fährt beim Scrollen die Level-Linie ab ---------- */
  function initBot() {
    var track = document.querySelector(".levels");
    if (!track) return;
    var bot = document.createElement("span");
    bot.className = "bot";
    bot.setAttribute("aria-hidden", "true");
    bot.innerHTML = BOT_SVG + '<span class="bot-say" aria-hidden="true"></span>';
    track.appendChild(bot);
    var stations = track.querySelectorAll(":scope > li");
    var vertical = window.matchMedia("(max-width: 860px)");
    var BW = 64, BH = 54, ticking = false;

    function place() {
      ticking = false;
      var r = track.getBoundingClientRect(), vh = window.innerHeight;
      // 0 when the track enters the lower part of the screen, 1 when its end passes the middle
      var p = still.matches ? 0 : (vh * 0.85 - r.top) / (r.height + vh * 0.35);
      p = Math.max(0, Math.min(1, p));
      var x, y, pos;
      if (vertical.matches) {          // line runs down the left side
        x = 22 - BW / 2;
        y = p * (r.height - BH);
        pos = y + BH / 2;
      } else {                          // line runs across the top
        x = p * (r.width - BW);
        y = 29 - BH / 2;
        pos = x + BW / 2;
      }
      bot.style.transform = "translate(" + x.toFixed(1) + "px," + y.toFixed(1) + "px)";
      for (var i = 0; i < stations.length; i++) {
        var li = stations[i];
        var at = vertical.matches ? li.offsetTop + 38 : li.offsetLeft + 44;
        li.classList.toggle("reached", !still.matches && pos >= at - 4);
      }
    }

    // Easter egg: antippen, dann liest der Farbsensor die nächste Station vor
    var say = bot.querySelector(".bot-say"), hideT = null;
    var NAMES = zh ? { "z-blue": "蓝色", "z-green": "绿色", "z-red": "红色" }
                   : { "z-blue": "Blau", "z-green": "Grün", "z-red": "Rot" };
    var HEX = { "z-blue": "#1747c9", "z-green": "#0f7a3d", "z-red": "#d7261e" };
    bot.addEventListener("click", function () {
      var next = null;
      for (var i = 0; i < stations.length; i++) if (!stations[i].classList.contains("reached")) { next = stations[i]; break; }
      var txt, hex = "#ffe100";
      if (next) {
        var z = next.className.match(/z-\w+/)[0];
        var lv = next.querySelector(".lv").textContent, h = next.querySelector("h3").textContent;
        hex = HEX[z];
        txt = zh ? "滴！颜色传感器：" + NAMES[z] + "。下一站：" + lv + " " + h
                 : "Piep! Farbsensor sieht " + NAMES[z] + ". Nächster Halt: " + lv + ", " + h;
      } else {
        txt = zh ? "全部到站！想自己给我编程？往下看。" : "Alle Stationen geschafft! Programmier mich weiter unten selbst.";
      }
      bot.style.setProperty("--seen", hex);
      say.textContent = txt;
      var flip = !vertical.matches && bot.getBoundingClientRect().left - track.getBoundingClientRect().left > track.clientWidth - 280;
      bot.classList.toggle("say-left", flip);
      bot.classList.remove("ping"); void bot.offsetWidth; bot.classList.add("ping", "talking");
      clearTimeout(hideT);
      hideT = setTimeout(function () { bot.classList.remove("talking"); }, 3200);
    });
    function ask() { if (!ticking) { ticking = true; window.requestAnimationFrame(place); } }
    window.addEventListener("scroll", ask, { passive: true });
    window.addEventListener("resize", ask);
    place();
  }

  /* ---------- Mini-Spiel: Roboter programmieren ---------- */
  function initGame() {
    var box = document.getElementById("probier");
    var mat = document.getElementById("g-mat");
    if (!box || !mat) return;
    var N = 5, MAX = 16;
    var DX = [1, 0, -1, 0], DY = [0, 1, 0, -1];   // 0 rechts, 1 unten, 2 links, 3 oben
    var LEVELS = [
      { start: [0, 4, 0], goal: [4, 4], blocks: [] },
      { start: [0, 4, 0], goal: [4, 0], blocks: [[2, 4], [2, 3], [2, 2]] },
      { start: [0, 4, 0], goal: [4, 0], blocks: [[3, 4], [1, 3], [3, 3], [1, 1], [2, 1], [3, 1], [0, 1]] }
    ];
    var L = zh ? {
      task: function (n) { return "第 " + n + " 关，共 " + LEVELS.length + " 关"; },
      desc: ["比赛场地 5×5 格。小车在左下角，车头朝右。终点在右下角，中间没有障碍。",
             "比赛场地 5×5 格。小车在左下角，车头朝右。终点在右上角。下面中间有一堵三格高的墙。",
             "比赛场地 5×5 格。小车在左下角，车头朝右。终点在右上角。场地上有很多障碍，路线像台阶一样往上。"],
      cmd: { F: "前进", L: "左转", R: "右转" },
      empty: "先点上面的指令，排出你的程序。",
      full: "程序最多 " + MAX + " 步。",
      wall: "哎呀，开出场地了！改一改程序，再试一次。",
      block: "砰！撞到障碍了。改一改程序，再试一次。",
      short: "还没到终点。接着补充你的程序。",
      win: function (n) { return "成功！你用了 " + n + " 条指令。"; },
      next: "下一关",
      done: "三关全部通过！在协会里，你可以给真正的机器人编程。",
      join: "加入我们",
      again: "再玩一次"
    } : {
      task: function (n) { return "Aufgabe " + n + " von " + LEVELS.length; },
      desc: ["Matte mit 5 × 5 Feldern. Der Roboter steht unten links und schaut nach rechts. Das Ziel ist unten rechts, ohne Hindernisse.",
             "Matte mit 5 × 5 Feldern. Der Roboter steht unten links und schaut nach rechts. Das Ziel ist oben rechts. Unten in der Mitte steht eine Mauer aus drei Blöcken.",
             "Matte mit 5 × 5 Feldern. Der Roboter steht unten links und schaut nach rechts. Das Ziel ist oben rechts. Viele Blöcke, der Weg führt stufenweise nach oben."],
      cmd: { F: "Vorwärts", L: "Links drehen", R: "Rechts drehen" },
      empty: "Tipp zuerst oben auf die Befehle, um dein Programm zu bauen.",
      full: "Höchstens " + MAX + " Befehle.",
      wall: "Hoppla, der Roboter ist von der Matte gefahren! Ändere dein Programm und versuch es nochmal.",
      block: "Bumm! Da steht ein Hindernis. Ändere dein Programm und versuch es nochmal.",
      short: "Noch nicht am Ziel. Ergänze dein Programm.",
      win: function (n) { return "Geschafft! Mit " + n + " Befehlen."; },
      next: "Nächste Aufgabe",
      done: "Alle drei Aufgaben gelöst! Bei uns programmierst du echte Roboter.",
      join: "Mitmachen",
      again: "Nochmal spielen"
    };
    var ICON = { F: "↑", L: "↶", R: "↷" };
    var task = document.getElementById("g-task"), list = document.getElementById("g-prog"),
        msg = document.getElementById("g-msg"), start = document.getElementById("g-start"),
        undo = document.getElementById("g-undo"), clear = document.getElementById("g-clear"),
        cmdBtns = box.querySelectorAll("[data-cmd]");
    var lvl = 0, prog = [], busy = false, x, y, d, rot, timer = null;

    var car = document.createElement("div");
    car.className = "g-car";
    car.innerHTML = BOT_SVG;
    var after = document.createElement("div");
    after.className = "g-after";
    msg.parentNode.appendChild(after);

    function draw() {
      var lv = LEVELS[lvl];
      mat.innerHTML = "";
      for (var r = 0; r < N; r++) for (var c = 0; c < N; c++) {
        var cell = document.createElement("span");
        cell.className = "g-cell";
        if (c === lv.goal[0] && r === lv.goal[1]) cell.className += " goal";
        if (c === lv.start[0] && r === lv.start[1]) cell.className += " start";
        for (var b = 0; b < lv.blocks.length; b++)
          if (lv.blocks[b][0] === c && lv.blocks[b][1] === r) cell.className += " blk";
        mat.appendChild(cell);
      }
      mat.appendChild(car);
      mat.setAttribute("aria-label", L.desc[lvl]);
      task.textContent = L.task(lvl + 1);
      home();
    }
    function home() {
      var s0 = LEVELS[lvl].start;
      x = s0[0]; y = s0[1]; d = s0[2]; rot = d * 90;
      car.classList.add("snap");
      show();
      void car.offsetWidth;
      car.classList.remove("snap");
    }
    function show() {
      car.style.transform = "translate(" + x * 100 + "%," + y * 100 + "%)";
      car.firstChild.style.transform = "rotate(" + rot + "deg)";
    }
    function renderProg() {
      list.innerHTML = "";
      for (var i = 0; i < prog.length; i++) {
        var li = document.createElement("li");
        li.textContent = ICON[prog[i]];
        li.title = L.cmd[prog[i]];
        li.setAttribute("aria-label", L.cmd[prog[i]]);
        list.appendChild(li);
      }
    }
    function lock(on) {
      busy = on;
      for (var i = 0; i < cmdBtns.length; i++) cmdBtns[i].disabled = on;
      start.disabled = undo.disabled = clear.disabled = on;
    }
    function mark(i) {
      var items = list.children;
      for (var k = 0; k < items.length; k++) items[k].classList.toggle("now", k === i);
    }
    function blocked(cx, cy) {
      var bl = LEVELS[lvl].blocks;
      for (var i = 0; i < bl.length; i++) if (bl[i][0] === cx && bl[i][1] === cy) return true;
      return false;
    }
    function fail(text) {
      msg.textContent = text;
      if (!still.matches) car.classList.add("bump");
      timer = setTimeout(function () { car.classList.remove("bump"); mark(-1); home(); lock(false); }, 900);
    }
    function run() {
      if (busy) return;
      after.innerHTML = "";
      if (!prog.length) { msg.textContent = L.empty; return; }
      home(); lock(true); msg.textContent = "";
      var i = 0, step = still.matches ? 220 : 480;
      function tick() {
        if (i >= prog.length) {
          mark(-1);
          var g = LEVELS[lvl].goal;
          if (x === g[0] && y === g[1]) win(); else { msg.textContent = L.short; lock(false); }
          return;
        }
        mark(i);
        var c = prog[i++];
        if (c === "L") { d = (d + 3) % 4; rot -= 90; }
        else if (c === "R") { d = (d + 1) % 4; rot += 90; }
        else {
          var nx = x + DX[d], ny = y + DY[d];
          if (nx < 0 || ny < 0 || nx >= N || ny >= N) { fail(L.wall); return; }
          if (blocked(nx, ny)) { fail(L.block); return; }
          x = nx; y = ny;
        }
        show();
        timer = setTimeout(tick, step);
      }
      timer = setTimeout(tick, 120);
    }
    function addBtn(text, cls, fn, href) {
      var el = document.createElement(href ? "a" : "button");
      if (href) el.href = href; else el.type = "button";
      el.className = cls; el.textContent = text;
      if (fn) el.addEventListener("click", fn);
      after.appendChild(el);
      return el;
    }
    function win() {
      busy = false;
      mat.classList.add("won");
      var last = lvl === LEVELS.length - 1;
      msg.textContent = L.win(prog.length) + (last ? " " + L.done : "");
      var b;
      if (last) {
        b = addBtn(L.join, "btn", null, "#mitmachen");
        addBtn(L.again, "g-quiet", function () { go(0); });
      } else {
        b = addBtn(L.next, "btn", function () { go(lvl + 1); });
      }
      b.focus();
    }
    function go(n) {
      clearTimeout(timer);
      lvl = n; prog = []; after.innerHTML = ""; msg.textContent = "";
      mat.classList.remove("won");
      renderProg(); draw(); lock(false);
      // Nach "Start" ist der Fokus weg, auf ersten Befehl setzen
      cmdBtns[0].focus({ preventScroll: true });
    }

    for (var i = 0; i < cmdBtns.length; i++) cmdBtns[i].addEventListener("click", function () {
      if (busy) return;
      if (mat.classList.contains("won")) return;
      if (prog.length >= MAX) { msg.textContent = L.full; return; }
      prog.push(this.getAttribute("data-cmd"));
      msg.textContent = "";
      renderProg();
    });
    start.addEventListener("click", function () { if (!mat.classList.contains("won")) run(); });
    undo.addEventListener("click", function () { if (!busy) { prog.pop(); renderProg(); msg.textContent = ""; } });
    clear.addEventListener("click", function () { if (!busy) { prog = []; renderProg(); msg.textContent = ""; } });

    box.hidden = false;
    draw();
  }

  function init() { initMenu(); initSpy(); initLightbox(); initVideo(); initBot(); initGame(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
