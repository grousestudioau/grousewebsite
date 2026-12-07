/* timetable.js 1. Draws web_timetable_v1 into [data-timetable]. No sign-in, nothing private. */
/*
  Drop-in:
    <div class="tt" data-timetable data-brand="grouse" data-days="7">
      <noscript><p class="tt-note">The weekly times are below.</p></noscript>
    </div>
    <script defer src="/assets/js/timetable.js?v=1"></script>

  Options on the box: data-days (1 to 14, default 7), data-coach="hide", data-full="hide".
  The function only ever gains columns, so this file keeps working with a newer database.
  Change the ?v= number in the same commit as this file.
  The key is Supabase's publishable key, which is public by design: grants and RLS are the guard.
  If that key is ever rotated, this file needs the new one.
*/
(function () {
  "use strict";
  var API = "https://icayzculdzwstwxesvbx.supabase.co/rest/v1/rpc/web_timetable_v1";
  var KEY = "sb_publishable_r1ce5RN48NUsgDyPdxkP_Q_U8Xwu_BC";
  var WAIT_MS = 8000;
  var LOADING = "Loading the timetable.";
  var FAIL = "The live timetable didn't load. The weekly times are below.";

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text; // text only, never parsed as HTML
    return e;
  }

  function say(box, text) {
    box.textContent = "";
    box.appendChild(el("p", "tt-note", text));
  }

  function finish(box) {
    box.classList.add("tt-ready");
    box.removeAttribute("aria-busy");
  }

  function draw(box, rows, days) {
    var showCoach = box.getAttribute("data-coach") !== "hide";
    var showFull = box.getAttribute("data-full") !== "hide";
    box.textContent = "";
    if (!rows.length) {
      say(box, days === 1 ? "No classes on the timetable today."
                          : "No classes on the timetable in the next " + days + " days.");
      return;
    }
    var day = null, list = null;
    for (var i = 0; i < rows.length; i++) {
      var r = rows[i];
      if (r.studio_day !== day) {
        day = r.studio_day;
        var head = el("h3", "tt-day");
        var when = el("time", null, r.day_label);
        when.setAttribute("datetime", String(r.studio_day));
        head.appendChild(when);
        box.appendChild(head);
        list = el("ul", "tt-list");
        list.setAttribute("role", "list"); // Safari drops list semantics from an unstyled list without it
        box.appendChild(list);
      }
      var row = el("li", r.is_cancelled ? "tt-row tt-row--cancelled" : "tt-row");
      row.appendChild(el("span", "tt-time", r.time_label));
      row.appendChild(el("span", "tt-name", r.class_name));
      // Coach and flag share one span, so on a phone they wrap as one line under the name.
      var meta = el("span", "tt-meta");
      if (showCoach && r.coach) meta.appendChild(el("span", "tt-coach", r.coach));
      if (r.is_cancelled) meta.appendChild(el("span", "tt-flag tt-flag--cancelled", "Cancelled"));
      else if (r.is_full && showFull) meta.appendChild(el("span", "tt-flag", "Full"));
      if (meta.firstChild) row.appendChild(meta);
      list.appendChild(row);
    }
  }

  function load(box) {
    var days = Math.min(Math.max(Math.round(+box.getAttribute("data-days")) || 7, 1), 14);
    var drawn = false;
    box.setAttribute("aria-busy", "true");
    say(box, LOADING); // written here, so a browser without JavaScript never shows it
    function fail() {
      if (drawn) return;
      say(box, FAIL);
      finish(box);
    }
    if (!window.fetch || !window.JSON) return fail();
    // A plain setTimeout: the abort-signal timeout helper is missing on iPhones before Safari 16.
    // After 8 s the box says the timetable didn't load; an answer that comes later still draws.
    var timer = setTimeout(fail, WAIT_MS);
    fetch(API, {
      method: "POST",
      headers: { apikey: KEY, "Content-Type": "application/json" },
      body: JSON.stringify({ p_brand: box.getAttribute("data-brand") || "grouse", p_days: days })
    })
      .then(function (res) {
        if (!res.ok) throw new Error("HTTP " + res.status);
        return res.json();
      })
      .then(function (rows) {
        if (!Array.isArray(rows)) throw new Error("not a list");
        clearTimeout(timer);
        draw(box, rows, days);
        drawn = true;
        finish(box);
      })
      .catch(function () {
        clearTimeout(timer);
        fail();
      });
  }

  Array.prototype.forEach.call(document.querySelectorAll("[data-timetable]"), load);
})();
