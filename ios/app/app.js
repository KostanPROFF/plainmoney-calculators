// The app's behaviour on top of the site's calculators. Two parts:
// 1. right away (this script sits at the end of the body): rearrange the page, before the first paint;
// 2. after the calculators start: bring back the numbers typed last time and remember new ones.
// The numbers are kept in this app's own storage on the device. Nothing is sent anywhere.
(() => {
  const KEY = "numbers";
  const load = () => { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } };
  const save = (all) => { try { localStorage.setItem(KEY, JSON.stringify(all)); } catch (e) {} };
  const $ = (s, root = document) => root.querySelector(s);
  const make = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text) e.textContent = text; return e; };
  const page = document.body.dataset.page;
  // VoiceOver hears the answer once, after typing stops, instead of at every digit.
  const status = make("div", "vh"); status.setAttribute("role", "status"); document.body.append(status);
  let timer; const say = (text, wait = 0) => { clearTimeout(timer); timer = setTimeout(() => { status.textContent = text; }, wait); };

  if (document.body.classList.contains("p-calc")) calculator();
  if (document.body.classList.contains("p-home")) home();

  const back = $("#back");
  // Going back keeps the place in the list; a page opened straight away has no history and uses the link.
  if (back) back.addEventListener("click", (e) => { if (history.length > 1) { e.preventDefault(); history.back(); } });

  function calculator() {
    const main = $("main"), calc = $(".calc"), form = $("#form"), result = $(".calc > section.panel");
    const display = make("div", "display");
    result.removeAttribute("aria-live");
    const head = $(".headline", result), verdict = $("#verdict", result);
    if (verdict) head.append(verdict);
    display.append(head);
    document.querySelectorAll(".input-wrap .post").forEach((p) => { if (p.textContent.length > 2) p.parentElement.classList.add("wide-post"); });

    // Explanations become rows that open in place.
    const learn = make("div", "group learn");
    main.querySelectorAll(":scope > section.prose").forEach((section) => {
      let box = null;
      [...section.childNodes].forEach((node) => {
        if (node.nodeName === "H2") {
          const d = make("details"), s = make("summary"); s.append(make("h3", "", node.textContent)); d.append(s);
          box = make("div", "prose"); d.append(box); learn.append(d);
        } else if (box) box.append(node);
      });
      section.remove();
    });
    const guides = make("div", "group");
    main.querySelectorAll(":scope > p.related a").forEach((a) => {
      const row = make("a", "row"); row.href = a.getAttribute("href"); row.append(make("strong", "", a.textContent)); guides.append(row);
    });
    main.querySelectorAll(":scope > p.related").forEach((p) => p.remove());
    main.querySelectorAll(":scope > h2").forEach((h) => (h.className = "sub"));
    const end = $(":scope > .disclaimer", main);
    const put = (title, el) => { if (el.children.length) { end.before(make("h2", "sub", title), el); } };
    const next = $("#try-next");
    if (next) { end.before(next); next.hidden = false; }
    put("How it works", learn);
    put("Read more", guides);

    if (matchMedia("(min-width: 900px)").matches) {
      const columns = make("div", "columns"), side = make("div", "side");
      calc.before(columns); side.append(display, result); columns.append(calc, side);
      side.classList.add("calc"); result.style.marginTop = 0;
    } else {
      // The answer stays on screen while the numbers and the breakdown are, and scrolls away with them.
      const work = make("div"); calc.before(work); work.append(display, calc);
    }

    const big = $(".big", display);
    const fit = () => big.classList.toggle("long", big.textContent.length > 13);
    new MutationObserver(fit).observe(big, { childList: true, characterData: true, subtree: true });

    document.addEventListener("DOMContentLoaded", () => {
      // Dollar amounts read better with separators; the calculators accept them.
      form.querySelectorAll(".has-pre input").forEach((c) => {
        const tidy = () => { if (/^\d+(\.\d+)?$/.test(c.value)) c.value = c.value.replace(/^\d+/, (d) => d.replace(/\B(?=(\d{3})+$)/g, ",")); };
        tidy();
        c.addEventListener("blur", () => { tidy(); remember(); });
      });
      // A tap selects the whole number, so typing replaces it instead of adding to it.
      form.querySelectorAll('input[inputmode="decimal"]').forEach((c) => c.addEventListener("focus", () => setTimeout(() => {
        if (document.activeElement === c) c.setSelectionRange(0, c.value.length);
      }, 60)));
      // The calculators have run once, so this is how the page looks untouched.
      const controls = [...form.querySelectorAll("input, select")].filter((c) => c.id);
      // The unit and the hint belong to the field for VoiceOver too ("Interest rate, 6.5, %, 30-yr fixed average").
      const describe = () => controls.forEach((c) => {
        const parts = [...c.closest(".field").querySelectorAll(".field__error, .pre, .post, .hint")];
        parts.forEach((p, i) => { p.id = p.id || `${c.id}-note-${i}`; });
        if (parts.length) c.setAttribute("aria-describedby", parts.map((p) => p.id).join(" "));
      });
      describe();
      const first = Object.fromEntries(controls.map((c) => [c.id, c.value]));
      const reset = $("#reset");
      const put = (values) => {
        // Choices first: picking a state fills in its tax rate, which a saved rate then replaces.
        controls.filter((c) => c.tagName === "SELECT" && c.id in values && c.value !== values[c.id]).forEach((c) => {
          c.value = values[c.id];
          if (c.selectedIndex < 0) c.value = first[c.id];
          c.dispatchEvent(new Event("change", { bubbles: true }));
        });
        controls.filter((c) => c.tagName !== "SELECT" && c.id in values).forEach((c) => (c.value = values[c.id]));
        form.dispatchEvent(new Event("input", { bubbles: true }));
      };
      const changed = () => Object.fromEntries(controls.filter((c) => c.value !== first[c.id]).map((c) => [c.id, c.value]));
      const stored = load()[page];
      if (stored && Object.keys(stored.in).length) { put(stored.in); reset.hidden = false; }
      function remember() {
        const all = load(), values = changed();
        reset.hidden = !Object.keys(values).length;
        if (reset.hidden) delete all[page];
        else if (!$(".input--invalid", form)) {
          all[page] = { in: values, name: $(".app-bar h1").textContent, label: $(".eyebrow", display).textContent, out: big.textContent, at: Date.now() };
        }
        save(all);
      }
      let undo = null; // what Reset took away, until the next change
      const edited = () => {
        undo = null; reset.textContent = "Reset"; remember(); describe();
        say($(".input--invalid", form) ? "No answer yet. One of the fields needs a number." : `${$(".eyebrow", display).textContent}: ${big.textContent}`, 900);
      };
      form.addEventListener("input", edited);
      form.addEventListener("change", edited);
      reset.addEventListener("click", () => {
        if (undo) { const back = undo; put(back); edited(); return; }
        const was = changed();
        put(first); edited();
        undo = was; reset.hidden = false; reset.textContent = "Undo";
        say("Numbers reset. Undo is available."); scrollTo({ top: 0 });
      });
      fit();
    });
  }

  function home() {
    const box = $("#recent"), list = $("#recent-list");
    let cleared = null;
    const clear = $("#clear");
    const show = () => {
      const items = Object.entries(load()).sort((a, b) => b[1].at - a[1].at);
      if (items.length) cleared = null;
      box.hidden = !items.length && !cleared;
      clear.textContent = cleared ? "Undo" : "Clear";
      list.replaceChildren(...items.map(([href, r]) => {
        const a = make("a"); a.href = href;
        a.append(make("span", "", r.name), make("strong", "", r.out), make("small", "", r.label));
        return a;
      }));
      if (cleared) list.append(make("p", "cleared", "Cleared. New numbers will show up here."));
    };
    show();
    addEventListener("pageshow", show);
    clear.addEventListener("click", () => {
      if (cleared) { save(cleared); cleared = null; } else { cleared = load(); save({}); }
      show(); say(cleared ? "Cleared. Undo is available." : "Your numbers are back.");
    });

    const search = $("#search"), empty = $("#empty");
    if (document.documentElement.classList.contains("large-text")) search.placeholder = "Search"; // the long one is cut off
    search.addEventListener("input", () => {
      const words = search.value.toLowerCase().split(/\s+/).filter(Boolean);
      let any = false;
      document.querySelectorAll("#groups section").forEach((s) => {
        let here = false;
        s.querySelectorAll(".row").forEach((r) => {
          const hit = words.every((w) => (r.textContent + " " + r.dataset.find).toLowerCase().includes(w));
          r.hidden = !hit; here = here || hit;
        });
        // Guides are only part of the list while searching.
        if (!words.length && s.dataset.searchOnly !== undefined) here = false;
        s.hidden = !here; any = any || here;
      });
      empty.hidden = any;
      if (words.length) say(any ? `${document.querySelectorAll("#groups section:not([hidden]) .row:not([hidden])").length} found` : empty.textContent, 900);
      box.hidden = words.length > 0 || !list.children.length;
    });
    search.addEventListener("keydown", (e) => { if (e.key === "Enter") search.blur(); });
  }
})();

// Wide tables scroll sideways inside their frame, so a keyboard or switch has to be able to reach them.
document.querySelectorAll(".table-scroll").forEach((t) => {
  t.tabIndex = 0; t.setAttribute("role", "region");
  let h = t; while (h && !/^(H[1-6]|SUMMARY)$/.test(h.nodeName)) h = h.previousElementSibling || h.parentElement;
  t.setAttribute("aria-label", `Table: ${(h ? h.textContent : document.title).trim()}`);
});

// Keyboard: hide the tabs while it is open, and keep the field being typed in between the answer and the keyboard.
(() => {
  const view = window.visualViewport, root = document.documentElement;
  if (!view) return;
  let width = 0, full = 0;
  const reveal = () => {
    const c = document.activeElement;
    if (!root.classList.contains("typing") || !c || !c.closest(".field")) return;
    const box = c.closest(".field").getBoundingClientRect(), display = document.querySelector(".display");
    const wide = display && getComputedStyle(display).position !== "sticky";
    const top = (display && !wide ? display : document.querySelector(".app-bar")).getBoundingClientRect().bottom + 6;
    const bottom = view.offsetTop + view.height - 6;
    if (box.top < top) scrollBy(0, box.top - top);
    else if (box.bottom > bottom) scrollBy(0, Math.min(box.bottom - bottom, box.top - top));
  };
  let timer;
  const settle = () => { clearTimeout(timer); timer = setTimeout(reveal, 120); };
  const update = () => {
    if (view.scale > 1.01) return; // pinch zoom, not the keyboard
    if (innerWidth !== width) { width = innerWidth; full = 0; }
    full = Math.max(full, view.height);
    const c = document.activeElement, open = full - view.height > 120 && c && c.matches("input");
    root.classList.toggle("typing", Boolean(open));
    root.style.setProperty("--pan", `${open ? Math.max(0, view.offsetTop) : 0}px`);
  };
  view.addEventListener("resize", () => { update(); settle(); });
  view.addEventListener("scroll", update);
  document.addEventListener("focusin", () => { update(); settle(); });
  document.addEventListener("focusout", () => setTimeout(update, 50));
  update();
})();
