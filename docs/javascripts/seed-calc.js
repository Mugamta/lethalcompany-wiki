// 시드 계산기 (moons/seed.md). 데이터: seed-data.js
// 게임과 같은 난수(System.Random)로 그날 정해지는 값을 계산한다.
(function (root) {
  "use strict";

  var MBIG = 2147483647;

  function Rng(seed) {
    var a = new Array(56).fill(0), i, k, ii, mj, mk = 1, v;
    mj = 161803398 - Math.abs(seed);
    a[55] = mj;
    for (i = 1; i < 55; i++) {
      ii = (21 * i) % 55;
      a[ii] = mk;
      mk = mj - mk;
      if (mk < 0) mk += MBIG;
      mj = a[ii];
    }
    for (k = 1; k < 5; k++) {
      for (i = 1; i < 56; i++) {
        v = (a[i] - a[1 + ((i + 30) % 55)]) | 0;
        a[i] = v < 0 ? v + MBIG : v;
      }
    }
    this.a = a;
    this.n = 0;
    this.p = 21;
  }
  Rng.prototype.unit = function () {
    this.n = this.n + 1 < 56 ? this.n + 1 : 1;
    this.p = this.p + 1 < 56 ? this.p + 1 : 1;
    var r = this.a[this.n] - this.a[this.p];
    if (r === MBIG) r--;
    if (r < 0) r += MBIG;
    this.a[this.n] = r;
    return r * (1 / MBIG);
  };
  Rng.prototype.next = function (lo, hi) {
    return Math.trunc(this.unit() * (hi - lo)) + lo;
  };

  // 유니티 AnimationCurve. 키 = [시각, 값, 들어오는 기울기, 나가는 기울기, 가중 방식, 들어오는 가중치, 나가는 가중치]
  function curve(keys, t) {
    if (t <= keys[0][0]) return keys[0][1];
    var last = keys[keys.length - 1];
    if (t >= last[0]) return last[1];
    for (var i = 1; i < keys.length; i++) {
      var a = keys[i - 1], b = keys[i];
      if (t > b[0]) continue;
      if (a[3] === "inf" || b[2] === "inf") return a[1];
      var dt = b[0] - a[0], s = (t - a[0]) / dt;
      var wo = a[4] & 2 ? a[6] : 1 / 3, wi = b[4] & 1 ? b[5] : 1 / 3;
      var lo = 0, hi = 1, x = s;
      for (var n = 0; n < 50; n++) {
        x = (lo + hi) / 2;
        var f = 3 * (1 - x) * (1 - x) * x * wo + 3 * (1 - x) * x * x * (1 - wi) + x * x * x;
        if (f < s) lo = x; else hi = x;
      }
      return Math.pow(1 - x, 3) * a[1] + 3 * (1 - x) * (1 - x) * x * (a[1] + wo * dt * a[3]) +
        3 * (1 - x) * x * x * (b[1] - wi * dt * b[2]) + x * x * x * b[1];
    }
    return last[1];
  }

  // 게임의 Math.Round는 0.5를 짝수 쪽으로 반올림한다.
  function roundTen(v) {
    var q = v / 10, f = Math.floor(q), d = q - f;
    return (d > 0.5 || (d === 0.5 && f % 2 !== 0) ? f + 1 : f) * 10;
  }

  function dungeonOf(moon, seed) {
    var x = Math.fround(new Rng(seed).unit()), sum = 0, acc = 0, i;
    for (i = 0; i < moon.d.length; i++) sum += moon.d[i][1];
    if (moon.d.length === 1) return moon.d[0][0];
    for (i = 0; i < moon.d.length; i++) {
      acc += moon.d[i][1] / sum;
      if (acc >= x) return moon.d[i][0];
    }
    return moon.d[moon.d.length - 1][0];
  }

  // 전 위성의 날씨. -1 = 없음
  function weatherAll(D, seed) {
    var out = D.moons.map(function () { return -1; });
    var left = D.moons.map(function (_, i) { return i; });
    var r = new Rng(seed + 35);
    var chance = Math.min(1, Math.max(0, curve(D.wc, r.unit())));
    var count = Math.trunc(chance * (D.moons.length - 3));
    for (var j = 0; j < count; j++) {
      var at = r.next(0, left.length), i = left[at], w = D.moons[i].w;
      if (w.length) out[i] = w[r.next(0, w.length)];
      left.splice(at, 1);
    }
    return out;
  }

  // 이륙할 때 뽑는 할인. null = 새로 뽑지 않음
  function salesOf(D, seed) {
    var r = new Rng(seed + 90), n = Math.max(r.next(-10, 5), 0);
    if (n <= 0) return null;
    var price = D.items.map(function () { return 100; }), size = D.items.length;
    for (var k = 0; k < n; k++) {
      var i = r.next(0, size);
      price[i] = roundTen(100 - r.next(0, D.items[i][1]));
      size--;
    }
    return price.map(function (p, i) { return [D.items[i][0], 100 - p]; })
      .filter(function (x) { return x[1] > 0; });
  }

  // 폐기물 개수와, 전부 한 종류인 날이면 그 종류
  function scrapOf(D, moon, r, dungeon, extra) {
    var count = r.next(moon.min, moon.max) + (dungeon === 4 ? 6 : 0), single = null;
    if (extra) count += r.next(10, 30);
    if (r.next(0, 500) <= 20) {
      var i = r.next(0, moon.S.length), ok = false;
      for (var t = 0; t < 2; t++) {
        if (moon.S[i][1] < 5 || moon.S[i][2]) { i = r.next(0, moon.S.length); continue; }
        ok = true;
        break;
      }
      if (ok || r.next(0, 100) >= 60) single = D.scrap[moon.S[i][0]];
    }
    return { count: count, single: single };
  }

  // 그날 시드로 정해지는 값
  function day(D, index, seed) {
    var moon = D.moons[index], out = { sales: salesOf(D, seed), mood: new Rng(seed + 164).next(0, 3), weather: weatherAll(D, seed) };
    if (!moon.time) return out;
    var r;
    out.dungeon = dungeonOf(moon, seed);
    var scrap = scrapOf(D, moon, new Rng(seed + 5), out.dungeon, false);
    out.scrap = scrap.count;
    out.single = scrap.single;
    out.dark = new Rng(seed + 3).unit() < 0.08;
    r = new Rng(seed + 28);
    out.meteor = r.next(0, 1000) < 7 ? r.next(5, 80) / 100 : null;
    r = new Rng(seed + 5781);
    out.rush = null;
    if (r.next(0, 1000) < 4) {
      out.fog = r.next(0, 100) < 20;
      out.rush = r.next(0, 100) < 25 && moon.E.indexOf("호두까기 인형") >= 0 ? "호두까기 인형" : "비축 벌레";
    } else {
      out.fog = r.next(0, 150) < 3;
    }
    out.hazard = Math.max(0, Math.trunc(curve(moon.hc, Math.fround(new Rng(seed + 587).unit()))));
    out.fogDistance = moon.fog ? new Rng(seed + 101).next(moon.fog[0], moon.fog[1]) : null;
    if (moon.w.indexOf(1) >= 0) {
      r = new Rng(seed + 2);
      out.mud = r.next(5, 15);
      if (r.next(0, 100) < 7) out.mud = r.next(5, 30);
    }
    return out;
  }

  // ── 주간 챌린지 문 ──
  var WEEK = 7 * 86400000, WEEK0 = Date.UTC(2023, 11, 11);

  function weekName(week) {
    var r = new Rng(week), cons = "BCDFGKLMNPSTVZHRW".split(""), vow = "AEIOU".split("");
    var rare = ["Y", "J", "X", "Q"], c = "a", same = 0, streak = 1, s = "", reset, prev, left, pick;
    function drop(list, ch) { var i = list.indexOf(ch); if (i >= 0) list.splice(i, 1); }
    var len = r.next(0, 100) >= 40 ? r.next(3, 8) : r.next(3, 5);
    for (var i = 0; i < len; i++) {
      var k = 5;
      if (cons.indexOf(c) >= 0) k -= 2;
      if (c === "O" || c === "E") k--;
      if (r.next(0, k) > streak) {
        if (r.next(0, 100) < 40) {
          if (cons.indexOf("Y") < 0) cons = cons.concat(rare);
        } else if (cons.indexOf("Y") >= 0) {
          rare.forEach(function (q) { drop(cons, q); });
        }
        reset = false; prev = c.toUpperCase(); left = cons.length;
        while (left > 0) {
          pick = cons[r.next(0, cons.length)];
          if (cons.length === 1 || same > 1 || r.next(0, 100) < 33 || prev === "Q" || prev === "K" ||
              (prev === "H" && pick === "P") || (prev === "I" && pick === "W")) {
            drop(cons, pick); left--; same = 0; reset = true;
            continue;
          }
          c = pick;
          break;
        }
        if (reset) cons = "BCDFGJKLMNPSTVZHRW".split("");
        if (c === prev) same++;
        streak++;
      } else {
        reset = false; prev = c.toUpperCase(); left = vow.length;
        while (left > 0) {
          pick = vow[r.next(0, vow.length)];
          if ((vow.length === 1 && prev === "U" && pick === "U") || (prev === "I" && pick === "I") ||
              (prev === "I" && pick === "U" && i === 1)) {
            drop(vow, pick); left--; reset = true;
            continue;
          }
          c = pick;
          break;
        }
        streak = 1;
        if (reset) vow = "AEIOU".split("");
      }
      if (i !== 0) c = c.toLowerCase();
      s += c;
    }
    return s + "-" + r.next(1, 99);
  }

  function challenge(D, week) {
    var r = new Rng(week + 2), orbit = r.next(0, 100000000);
    var open = D.moons.map(function (m, i) { return i; }).filter(function (i) { return D.moons[i].time; });
    var index = open[r.next(0, open.length)], moon = D.moons[index];
    var seed = new Rng(week + 51016).next(0, 100000000);
    var c = new Rng(orbit + 1), credits = c.next(0, 100) < 50 ? c.next(20, 900) : c.next(20, 300);
    var a = new Rng(seed + 5), hit = [], i;
    for (i = 0; i < 5; i++) hit.push(a.next(0, 100) < 45);
    var up = {};
    if (hit[0]) {
      up.inside = moon.E[a.next(0, moon.E.length)];
      if (up.inside === null) up.inside = moon.E[a.next(0, moon.E.length)];
    }
    if (hit[1]) up.outside = moon.O[a.next(0, moon.O.length)];
    if (hit[2]) up.hazard = moon.H[a.next(0, moon.H.length)];
    if (hit[3]) a.next(0, moon.P);
    if (hit[4]) up.scrap = D.scrap[moon.S[a.next(0, moon.S.length)][0]];
    var dungeon = dungeonOf(moon, seed), scrap = scrapOf(D, moon, a, dungeon, true);
    return {
      week: week, start: new Date(WEEK0 + week * WEEK), name: weekName(week), moon: index,
      weather: weatherAll(D, orbit)[index], seed: seed, dungeon: dungeon, credits: credits,
      scrap: scrap.count, single: scrap.single, up: up,
    };
  }

  var API = { Rng: Rng, day: day, challenge: challenge, weekName: weekName };
  if (typeof module !== "undefined" && module.exports) { module.exports = API; return; }

  // ── 화면 ──
  var DUNGEON = { 0: "공장", 1: "저택", 3: "공장", 4: "광산" };
  var WEATHER = { "-1": "맑음", 1: "비", 2: "뇌우", 3: "안개", 4: "홍수", 5: "일식" };
  var MOOD = ["조용히 있고 싶음", "코 고는 거인", "소리에 예민함"];

  function el(tag, attrs, text) {
    var e = document.createElement(tag);
    if (attrs) for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (text != null) e.textContent = text;
    return e;
  }
  function table(head, rows) {
    var t = el("table"), tr = el("tr"), body = el("tbody"), h = el("thead");
    head.forEach(function (x) { tr.appendChild(el("th", null, x)); });
    h.appendChild(tr);
    t.appendChild(h);
    rows.forEach(function (row) {
      var r = el("tr");
      row.forEach(function (x) { r.appendChild(el("td", null, String(x))); });
      body.appendChild(r);
    });
    t.appendChild(body);
    var wrap = el("div", { class: "sf-table-wrap" });
    wrap.appendChild(t);
    return wrap;
  }
  function clock(x) {
    var m = Math.max(460, Math.round(360 + x * 1080)); // 하루는 07:40에 시작한다
    return ("0" + Math.floor(m / 60)).slice(-2) + ":" + ("0" + (m % 60)).slice(-2);
  }
  function full(m) { return m.no + "-" + m.name; }

  function todayRows(moon, r) {
    var rows = [
      ["던전", DUNGEON[r.dungeon]],
      ["폐기물 개수", r.scrap + "개" + (r.dungeon === 4 ? " (광산 +6개 포함)" : "")],
      ["폐기물 종류", r.single ? "전부 " + r.single : "여러 가지"],
      [moon.H[0], r.hazard ? r.hazard + "개" : "없음"],
      ["시설 전원", r.dark ? "꺼진 채로 시작" : "켜짐"],
      ["침공", r.rush ? r.rush + " 침공" : "없음"],
      ["실내 안개", r.fog ? "있음" : "없음"],
      ["운석", r.meteor === null ? "없음" : clock(r.meteor) + "쯤부터"],
    ];
    if (r.fogDistance !== null) rows.push(["안개 날이면 짙기", r.fogDistance + " (작을수록 짙음)"]);
    if (r.mud !== undefined) rows.push(["비 오는 날이면 늪", r.mud + "개"]);
    return rows;
  }

  function renderDay(box, D) {
    var bar = el("div", { class: "sf-filters" }), out = el("div", { class: "sf-columns", "aria-live": "polite" });
    var pick = el("select"), input = el("input", { type: "text", inputmode: "numeric", maxlength: "9", size: "11", placeholder: "예: 88260981" });
    D.moons.forEach(function (m, i) { if (m.go) pick.appendChild(el("option", { value: i }, full(m))); });
    [["위성", pick], ["시드", input]].forEach(function (p) {
      var l = el("label", { class: "sf-control" });
      l.appendChild(el("span", { class: "sf-control-label" }, p[0]));
      l.appendChild(p[1]);
      bar.appendChild(l);
    });
    function note(t) { out.appendChild(el("p", { class: "sf-note" }, t)); }
    function column(parts) {
      var d = el("div");
      parts.forEach(function (p) {
        d.appendChild(el("p", { class: "sf-summary" }, p[0]));
        d.appendChild(p[1]);
      });
      out.appendChild(d);
    }
    function draw() {
      out.textContent = "";
      var text = input.value.trim(), seed = Number(text), moon = D.moons[+pick.value];
      if (!text) { note("시드를 넣으면 결과가 나옵니다."); return; }
      if (!/^\d+$/.test(text) || seed < 1 || seed > 100000000) { note("시드는 1~99999999 사이의 숫자입니다."); return; }
      var r = day(D, +pick.value, seed);
      if (moon.time) column([["오늘", table(["항목", "결과"], todayRows(moon, r))]]);
      var sale = !r.sales ? "새로 안 뽑힘 (있던 할인은 그대로)"
        : r.sales.length ? r.sales.map(function (s) { return s[0] + " " + s[1] + "%"; }).join(", ")
        : "새로 뽑혔지만 0% (있던 할인은 사라짐)";
      var after = [["할인", sale]];
      if (moon.time) after.push(["창구 괴물의 기분", MOOD[r.mood] + " (첫 할당량 동안은 항상 " + MOOD[0] + ")"]);
      var weather = table(["위성", "날씨"], D.moons.map(function (m, i) { return [m, r.weather[i]]; })
        .filter(function (x) { return x[0].time && x[0].go; })
        .map(function (x) { return [full(x[0]), WEATHER[x[1]]]; }));
      column([["이륙한 뒤", table(["항목", "결과"], after)],
        [moon.time ? "내일 날씨" : "내일 날씨 (마감 당일에 떠날 때만)", weather]]);
    }
    pick.addEventListener("change", draw);
    input.addEventListener("input", draw);
    box.appendChild(bar);
    box.appendChild(out);
    draw();
  }

  function renderWeeks(box, D) {
    var now = Math.floor((Date.now() - WEEK0) / WEEK), rows = [];
    for (var w = now; w < now + 12; w++) {
      var c = challenge(D, w), up = [];
      if (c.single) up.push("폐기물이 전부 " + c.single);
      if (c.up.inside) up.push(c.up.inside);
      if (c.up.outside) up.push(c.up.outside);
      if (c.up.hazard) up.push(c.up.hazard + " 2배");
      if (c.up.scrap && !c.single) up.push(c.up.scrap);
      var d = c.start;
      rows.push([
        d.getUTCFullYear() + "-" + ("0" + (d.getUTCMonth() + 1)).slice(-2) + "-" + ("0" + d.getUTCDate()).slice(-2) + (w === now ? " (이번 주)" : ""),
        c.name, full(D.moons[c.moon]), DUNGEON[c.dungeon], WEATHER[c.weather], c.credits, c.scrap + "개", up.join(", ") || "—",
      ]);
    }
    box.appendChild(table(["시작", "이름", "위성", "던전", "날씨", "시작 크레딧", "폐기물", "더 잘 나오는 것"], rows));
  }

  function init() {
    var D = root.SEED_DATA, a = document.getElementById("seed-calc"), b = document.getElementById("seed-weeks");
    if (!D) return;
    if (a) { a.textContent = ""; renderDay(a, D); }
    if (b) { b.textContent = ""; renderWeeks(b, D); }
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})(typeof window !== "undefined" ? window : this);
