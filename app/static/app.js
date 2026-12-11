// Small page helpers: theme switch, clock, the Home star and length switch, math and diagrams.
(function () {
  function currentMode() {
    try { return localStorage.getItem("theme") || "auto"; } catch (e) { return "auto"; }
  }

  function applyMode(mode) {
    var root = document.documentElement;
    if (mode === "auto") { delete root.dataset.theme; } else { root.dataset.theme = mode; }
    try {
      if (mode === "auto") { localStorage.removeItem("theme"); } else { localStorage.setItem("theme", mode); }
    } catch (e) {}
    document.querySelectorAll("[data-theme-set]").forEach(function (b) {
      b.setAttribute("aria-pressed", b.dataset.themeSet === mode ? "true" : "false");
    });
  }

  // Header clock, e.g. "Sun 4 Oct, 14:32".
  function startClock() {
    var el = document.getElementById("clock");
    if (!el) return;
    function tick() {
      var d = new Date();
      var day = d.toLocaleDateString("en-GB", { weekday: "short", day: "numeric", month: "short" });
      var time = d.toLocaleTimeString("en-GB", { hour: "2-digit", minute: "2-digit" });
      el.textContent = day + ", " + time;
    }
    tick();
    setInterval(tick, 20000);
  }

  // --- Home: a star of rays from the Start button --------------------------------------
  // One ray per course and one per lesson the planned session touches, each ending in a
  // clickable label. Labels sit in two columns (right side top to bottom, then left side
  // bottom to top, i.e. clockwise) with guaranteed vertical room, so they never overlap; the
  // star grows taller when there are more of them. Rays are keyed, so when you pick another
  // length the ones that stay glide to their new place, new ones grow out of the centre and
  // dropped ones shrink back into it.
  var SVG_NS = "http://www.w3.org/2000/svg";
  var KIND_CLASS = { learn: "k-learn", review: "k-review", close: "k-review", drill: "k-drill",
                     diagnostic: "k-check", exam_sim: "k-exam" };
  var stars = {};  // ray key -> {line, label, angle}

  function svgEl(tag, attrs, parent, text) {
    var n = document.createElementNS(SVG_NS, tag);
    for (var k in attrs) n.setAttribute(k, attrs[k]);
    if (text) n.textContent = text;
    if (parent) parent.appendChild(n);
    return n;
  }

  // Split a title into at most `maxLines` lines of at most `max` px, measured in the real font.
  function fitText(meas, cls, text, max, maxLines) {
    meas.setAttribute("class", cls);
    function width(s) { meas.textContent = s; return meas.getComputedTextLength(); }
    function clip(s) {
      if (width(s) <= max) return s;
      while (s.length > 1 && width(s + "…") > max) s = s.slice(0, -1);
      return s.replace(/[\s,:;–-]+$/, "") + "…";
    }
    var words = text.split(/\s+/), lines = [], cur = "", i = 0;
    while (i < words.length) {
      var next = cur ? cur + " " + words[i] : words[i];
      if (!cur || width(next) <= max) { cur = next; i++; continue; }
      if (lines.length === maxLines - 1) break;  // last line: the rest is clipped below
      lines.push(cur);
      cur = "";
    }
    if (i < words.length) cur += " " + words.slice(i).join(" ");
    lines.push(cur);
    return lines.map(clip);
  }

  function drawStar(animate) {
    var box = document.getElementById("radial");
    var dataEl = document.getElementById("star-data");
    if (!box || !dataEl || !box.clientWidth) return;  // hidden on phones
    var data;
    try { data = JSON.parse(dataEl.textContent); } catch (e) { return; }
    var svg = box.querySelector("svg");
    var W = Math.round(box.clientWidth);
    var room = Math.min(290, Math.max(170, W * 0.24));    // label width on each side
    var rx = Math.max(150, W / 2 - room - 24), rxMin = Math.min(rx, 120);
    var cx = W / 2, GAP = 9;

    var meas = svgEl("text", { x: -9999, y: -9999, visibility: "hidden" }, svg);
    var items = [];
    function addLesson(l) {
      var lines = fitText(meas, "star-lesson", l.title, room - 22, 2);
      items.push({ key: "l:" + l.id, lesson: l, lines: lines, h: lines.length * 15 });
    }
    data.courses.forEach(function (c) {
      var lines = fitText(meas, "star-course", c.title, room - 12, 2);
      items.push({ key: "c:" + c.key, course: c, lines: lines, h: lines.length * 17 + 17 });
      data.lessons.forEach(function (l) { if (l.course === c.key) addLesson(l); });
    });
    var known = {};
    data.courses.forEach(function (c) { known[c.key] = true; });
    data.lessons.forEach(function (l) { if (!known[l.course]) addLesson(l); });
    svg.removeChild(meas);

    // Two columns, balanced by height.
    var total = items.reduce(function (s, it) { return s + it.h + GAP; }, 0);
    var right = [], left = [], acc = 0;
    items.forEach(function (it) {
      if (acc + (it.h + GAP) / 2 <= total / 2 || !right.length) { right.push(it); acc += it.h + GAP; }
      else left.push(it);
    });
    left.reverse();
    function colHeight(col) { return col.reduce(function (s, it) { return s + it.h + GAP; }, 0); }
    var ry = Math.max(210, Math.max(colHeight(right), colHeight(left)) / 2 + 8);
    var H = Math.round(2 * ry + 60), cy = H / 2;
    function place(col, side) {
      var used = col.reduce(function (s, it) { return s + it.h; }, 0);
      var space = col.length ? (2 * ry - used) / col.length : 0;
      var y = cy - ry + space / 2;
      col.forEach(function (it) {
        it.y = y + it.h / 2;
        y += it.h + space;
        var t = Math.max(-1, Math.min(1, (it.y - cy) / ry));
        it.x = cx + side * (rxMin + (rx - rxMin) * Math.sqrt(1 - t * t));
        it.side = side;
      });
    }
    place(right, 1);
    place(left, -1);

    svg.setAttribute("viewBox", "0 0 " + W + " " + H);
    svg.setAttribute("width", W);
    svg.setAttribute("height", H);
    if (!animate) svg.classList.add("no-anim");

    var seen = {}, moves = [];
    items.forEach(function (it) {
      seen[it.key] = true;
      var dx = it.x - cx, dy = it.y - cy;
      var angle = Math.atan2(dy, dx), len = Math.max(0, Math.sqrt(dx * dx + dy * dy) - 6);
      var s = stars[it.key], fresh = !s;
      if (fresh) {
        s = stars[it.key] = { line: svgEl("line", { x1: 0, y1: 0, x2: 1, y2: 0 }, svg), angle: angle };
        s.line.style.transform = "translate(" + cx + "px," + cy + "px) rotate(" + angle + "rad) scaleX(0)";
      }
      // Turn the short way round.
      while (angle - s.angle > Math.PI) angle -= 2 * Math.PI;
      while (angle - s.angle < -Math.PI) angle += 2 * Math.PI;
      s.angle = angle;

      var c = it.course, l = it.lesson;
      var href = c ? c.url : l.url;
      var label = svgEl(href ? "a" : "g", href ? { href: href } : {});
      var anchor = it.side > 0 ? "start" : "end", tx = it.side * (c ? 12 : 22);
      svgEl("title", {}, label, c ? c.title : l.title + (l.url ? "" : " (no lesson written yet)"));
      if (c) {
        var d = c.days, sub = d === null ? "no exam date" : d < 0 ? "exam passed" : d === 0 ? "exam today" : d + (d === 1 ? " day" : " days");
        it.lines.forEach(function (line, n) {
          svgEl("text", { x: tx, y: -it.h / 2 + 13 + n * 17, "text-anchor": anchor, "class": "star-course" }, label, line);
        });
        svgEl("text", { x: tx, y: it.h / 2 - 3, "text-anchor": anchor, "class": "star-sub" + (d !== null && d >= 0 && d <= 7 ? " soon" : "") },
              label, sub + " · " + c.progress + "%");
        s.line.setAttribute("class", "ray ray-course");
        label.setAttribute("class", "star-label");
      } else {
        var kind = KIND_CLASS[l.kind] || "k-review";
        svgEl("rect", { x: it.side > 0 ? 9 : -15, y: -it.h / 2 + 4, width: 6, height: 6, "class": "star-mark " + kind }, label);
        it.lines.forEach(function (line, n) {
          svgEl("text", { x: tx, y: -it.h / 2 + 11 + n * 15, "text-anchor": anchor, "class": "star-lesson" }, label, line);
        });
        s.line.setAttribute("class", "ray ray-lesson " + kind);
        label.setAttribute("class", "star-label" + (l.url ? "" : " no-lesson"));
      }
      if (s.label) {
        label.style.transform = s.label.style.transform;  // keep its place, then glide
        svg.replaceChild(label, s.label);
      } else {
        label.style.transform = "translate(" + cx + "px," + cy + "px) scale(0.6)";
        label.style.opacity = "0";
        svg.appendChild(label);
      }
      s.label = label;
      moves.push(function () {
        s.line.style.transform = "translate(" + cx + "px," + cy + "px) rotate(" + angle + "rad) scaleX(" + len + ")";
        label.style.transform = "translate(" + it.x + "px," + it.y + "px)";
        label.style.opacity = "1";
      });
    });
    Object.keys(stars).forEach(function (key) {
      if (seen[key]) return;
      var s = stars[key];
      delete stars[key];
      s.line.style.transform = "translate(" + cx + "px," + cy + "px) rotate(" + s.angle + "rad) scaleX(0)";
      s.label.style.transform = "translate(" + cx + "px," + cy + "px) scale(0.6)";
      s.label.style.opacity = "0";
      setTimeout(function () { s.line.remove(); s.label.remove(); }, 800);
    });
    svg.getBoundingClientRect();  // commit the start positions before moving
    requestAnimationFrame(function () {
      moves.forEach(function (f) { f(); });
      if (!animate) requestAnimationFrame(function () { svg.classList.remove("no-anim"); });
    });
  }

  // Length links on Home: swap in the new plan without reloading, so the star can animate.
  function setupLengthSwitch() {
    if (!document.getElementById("radial")) return;
    var busy = false;
    document.addEventListener("click", function (evt) {
      var a = evt.target.closest(".length-pick a");
      if (!a || evt.metaKey || evt.ctrlKey || evt.shiftKey || evt.button !== 0 || busy) return;
      evt.preventDefault();
      busy = true;
      document.body.classList.add("is-loading");
      fetch(a.href, { headers: { "X-Requested-With": "fetch" } })
        .then(function (r) { return r.ok ? r.text() : Promise.reject(r.status); })
        .then(function (html) {
          var doc = new DOMParser().parseFromString(html, "text/html");
          ["hero-head", "radial-center", "hero-body", "plan-notes"].forEach(function (id) {
            var old = document.getElementById(id), fresh = doc.getElementById(id);
            if (old && fresh) old.replaceWith(document.importNode(fresh, true));
          });
          var body = document.getElementById("hero-body");
          if (body) body.classList.add("swap-in");
          history.replaceState(null, "", a.href);
          drawStar(true);
        })
        .catch(function () { location.href = a.href; })
        .then(function () { busy = false; document.body.classList.remove("is-loading"); });
    });
    var timer = null;
    window.addEventListener("resize", function () {
      clearTimeout(timer);
      timer = setTimeout(function () { drawStar(true); }, 150);
    });
  }

  // The server marks math as <span class="math inline"> / <div class="math block">.
  function renderMath(el) {
    if (!window.katex) return;
    el.querySelectorAll(".math:not([data-rendered])").forEach(function (node) {
      var tex = node.textContent;
      try {
        window.katex.render(tex, node, { displayMode: node.tagName === "DIV", throwOnError: false });
      } catch (e) {
        node.title = "Math error: " + e.message;
      }
      node.setAttribute("data-rendered", "1");
    });
  }

  // Answers: "Show answer" reveals; pretests require an attempt first.
  function onRevealClick(evt) {
    var btn = evt.target.closest(".reveal-btn");
    if (!btn) return;
    var box = btn.closest(".attempt");
    var area = box.querySelector("textarea");
    if (btn.hasAttribute("data-require-attempt") && area && !area.value.trim()) {
      area.focus();
      area.placeholder = "Commit to an answer first, even a guess.";
      return;
    }
    box.querySelector(".answer").hidden = false;
    btn.hidden = true;
    if (area) area.readOnly = true;
  }

  var mermaidLoading = null;
  var diagramCount = 0;
  function renderDiagrams(el) {
    var nodes = el.querySelectorAll(".mermaid:not([data-processed])");
    if (!nodes.length) return;
    // Mermaid is large, so it is loaded only on pages that contain a diagram.
    if (!mermaidLoading) {
      mermaidLoading = new Promise(function (resolve, reject) {
        var s = document.createElement("script");
        s.src = "/static/vendor/mermaid/mermaid.min.js";
        s.onload = resolve; s.onerror = reject;
        document.head.appendChild(s);
      }).then(function () {
        var dark = getComputedStyle(document.documentElement).colorScheme === "dark";
        window.mermaid.initialize({ startOnLoad: false, theme: dark ? "dark" : "neutral",
          fontFamily: getComputedStyle(document.body).fontFamily });
      });
    }
    // Render one diagram at a time with our own ids: Mermaid's ids come from the clock, so
    // two diagrams drawn in the same millisecond collide and one is drawn inside the other.
    Array.prototype.forEach.call(nodes, function (node) { node.setAttribute("data-processed", "true"); });
    mermaidLoading.then(function () {
      return Array.prototype.reduce.call(nodes, function (chain, node) {
        return chain.then(function () {
          diagramCount += 1;
          return window.mermaid.render("diagram-" + diagramCount, node.textContent).then(function (out) {
            node.innerHTML = out.svg;
            if (out.bindFunctions) out.bindFunctions(node);
          }).catch(function (err) {
            node.innerHTML = '<span class="warn-text">This diagram could not be drawn: ' +
              String(err && err.message || err).replace(/</g, "&lt;") + "</span>";
          });
        });
      }, Promise.resolve());
    });
  }

  // --- Item view: confidence before reveal, then rate --------------------------------
  function setupItemView() {
    var form = document.getElementById("item-form");
    if (!form) return;
    var started = Date.now();
    var revealBtn = document.getElementById("reveal-btn");
    var area = document.getElementById("reveal-area");
    var radios = form.querySelectorAll('input[name="confidence"]');
    var revealed = false;
    radios.forEach(function (r) {
      r.addEventListener("change", function () { revealBtn.disabled = false; });
      r.addEventListener("click", function (e) { if (revealed) e.preventDefault(); });
    });
    revealBtn.addEventListener("click", function () {
      if (!form.querySelector('input[name="confidence"]:checked')) return;
      revealed = true;
      area.hidden = false;
      revealBtn.hidden = true;
      var attempt = form.querySelector('textarea[name="attempt"]');
      if (attempt) attempt.readOnly = true;
      enhance(area);
    });
    form.addEventListener("submit", function () {
      form.querySelector('input[name="duration_s"]').value = ((Date.now() - started) / 1000).toFixed(1);
    });
  }

  // --- Lesson page: comments and check marks -------------------------------------------------
  function setupLessonPage() {
    var body = document.getElementById("lesson-body");
    if (!body) return;
    var started = Date.now();

    body.addEventListener("click", function (evt) {
      var btn = evt.target.closest(".comment-btn");
      if (btn) {
        var section = btn.closest("section.block");
        var formEl = section && section.querySelector(".comment-form");
        if (formEl) {
          formEl.hidden = !formEl.hidden;
          if (!formEl.hidden) formEl.querySelector("textarea").focus();
        }
        return;
      }
      var cancel = evt.target.closest("[data-cancel-comment]");
      if (cancel) { cancel.closest(".comment-form").hidden = true; return; }

      var mark = evt.target.closest("[data-mark]");
      if (mark) {
        var attempt = mark.closest(".attempt");
        attempt.dataset.marked = mark.dataset.mark;
        mark.parentElement.querySelectorAll("[data-mark]").forEach(function (b) {
          b.classList.toggle("primary", b === mark);
        });
        updateChecks();
      }
    });

    var form = document.getElementById("lesson-done-form");
    var progress = document.getElementById("check-progress");
    var doneBtn = document.getElementById("lesson-done-btn");
    function checkAttempts() {
      return Array.prototype.filter.call(body.querySelectorAll(".block-check .attempt"), function () { return true; });
    }
    function updateChecks() {
      if (!form) return;
      var all = checkAttempts();
      var marked = all.filter(function (a) { return a.dataset.marked !== undefined; });
      var correct = marked.filter(function (a) { return a.dataset.marked === "1"; });
      form.querySelector('input[name="check_total"]').value = all.length;
      form.querySelector('input[name="check_correct"]').value = correct.length;
      if (all.length) {
        progress.textContent = marked.length < all.length
          ? "Answer and mark all check questions first: " + marked.length + " of " + all.length + " marked."
          : "Checks: " + correct.length + " of " + all.length + " correct.";
        doneBtn.disabled = marked.length < all.length;
      }
    }
    if (form) {
      updateChecks();
      form.addEventListener("submit", function () {
        form.querySelector('input[name="duration_s"]').value = ((Date.now() - started) / 1000).toFixed(0);
      });
    }
  }

  function enhance(el) {
    renderMath(el);
    renderDiagrams(el);
  }

  // Highlight the top-bar link for the section the user is in.
  function markCurrentNav() {
    var path = location.pathname;
    document.querySelectorAll(".topbar nav a:not(.brand)").forEach(function (a) {
      var href = a.getAttribute("href");
      var here = href === "/" ? path === "/" : path === href || path.indexOf(href + "/") === 0;
      if (here) a.setAttribute("aria-current", "page");
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    applyMode(currentMode());
    markCurrentNav();
    startClock();
    drawStar(false);
    setupLengthSwitch();
    document.querySelectorAll("[data-theme-set]").forEach(function (b) {
      b.addEventListener("click", function () { applyMode(b.dataset.themeSet); });
    });
    document.body.addEventListener("click", onRevealClick);
    enhance(document.body);
    setupItemView();
    setupLessonPage();
    document.body.addEventListener("htmx:afterSwap", function (evt) { enhance(evt.detail.target); });
  });
})();
