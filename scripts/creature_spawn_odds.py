"""생명체 문서의 '등장 확률'·'시간대' 절을 희귀도 대신 확률과 그래프로 다시 쓴다.

입력 (모두 위키 자체)
  - docs/moons/<위성>.md            : 몬스터별 희귀도, 시각별 '뽑힐 확률'(%)
  - docs/creatures/index.md          : 몬스터 시간 곡선, 주간 몬스터 떠나는 시각
  - docs/javascripts/spawn-forecast-data.js : 하루 동안 한 마리 이상 나올 확률
    (먼저 scripts/spawn_forecast.py 를 돌려 두어야 함)

출력
  - docs/creatures/<몬스터>.md : '## 등장 확률'(옛 '## 등장 위성')과 '## 시간대' 절
  - docs/creatures/index.md     : '## 등장 확률'(옛 '## 등장 위성') 절
    ('## 시간대' 표는 spawn_forecast.py 가 읽는 원본이라 건드리지 않는다)

사용: python scripts/creature_spawn_odds.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
CRE = DOCS / "creatures"
HOURS = [6, 8, 10, 12, 14, 16, 18, 20, 22]

MOONS = [
    ("experimentation", "익스페리멘테이션", "익스"), ("assurance", "어슈어런스", "어슈"), ("vow", "보우", "보우"),
    ("offense", "오펜스", "오펜"), ("march", "마치", "마치"), ("adamance", "애더먼스", "애더"),
    ("rend", "렌드", "렌드"), ("dine", "다인", "다인"), ("titan", "타이탄", "타이"),
    ("artifice", "아터피스", "아터"), ("embrion", "엠브리온", "엠브"),
]
KINDS = [("inside", r"^## 실내 몬스터", "실내"), ("outside", r"^## 외부 몬스터", "외부"), ("daytime", r"^## 주간 몬스터", "주간")]


# ---------------------------------------------------------------- 표 읽기
def section_span(text, title_re):
    """제목 줄 시작 ~ 다음 '## ' 직전까지의 (start, end). 없으면 None."""
    m = re.search(title_re, text, re.M)
    if not m:
        return None
    n = re.search(r"^## ", text[m.end():], re.M)
    return m.start(), (m.end() + n.start()) if n else len(text)


def section(text, title_re):
    sp = section_span(text, title_re)
    return text[sp[0]:sp[1]] if sp else ""


def table_rows(block):
    rows = []
    for line in block.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if set(cells[0]) <= set("-: "):
            continue
        rows.append(cells)
    return rows


def strip_link(s):
    return re.sub(r"\[(.*?)\]\(.*?\)", r"\1", s).replace("*", "").strip()


# 몬스터 시간 곡선 (index.md 의 '## 시간대')
index_text = (CRE / "index.md").read_text(encoding="utf-8")
CURVE, LEAVE = {}, {}
for row in table_rows(section(index_text, r"^## 시간대")):
    if row[0] == "몬스터":
        continue
    name = strip_link(row[0])
    CURVE[name] = [float(v) for v in row[1:10]]
    if len(row) > 10 and re.match(r"\d+:\d+", row[10]):
        LEAVE[name] = row[10]

# 위성별 희귀도·뽑힐 확률
SPAWN = {}  # 몬스터 이름 -> {"kind":..., "moons": [(slug, rarity, [%...]), ...]}
FIRST = {}  # 위성 -> 항상 먼저 나오는 실내 몬스터 이름 (기본 정보의 '실내 첫 몬스터')
for slug, _, _ in MOONS:
    t = (DOCS / "moons" / f"{slug}.md").read_text(encoding="utf-8")
    for row in table_rows(section(t, r"^## 기본 정보")):
        if row[0] == "실내 첫 몬스터":
            FIRST[slug] = strip_link(row[1]).split(" · ")[0]
    for kind, title, _ in KINDS:
        for row in table_rows(section(t, title)):
            if row[0] == "몬스터":
                continue
            name = strip_link(row[0])
            pct = [int(v.rstrip("%")) for v in row[4:]]
            e = SPAWN.setdefault(name, {"kind": kind, "moons": []})
            e["moons"].append((slug, int(row[1]), pct))

# 하루 동안 나올 확률 (몬테카를로 결과)
_js = (DOCS / "javascripts" / "spawn-forecast-data.js").read_text(encoding="utf-8")
FORECAST = {m["slug"]: m for m in json.loads(_js[_js.index("{"):_js.rindex("}") + 1])["moons"]}


def chance(slug, kind, cond, name):
    """cond 조건에서 시각별 '이미 나왔을 확률' 목록과 시각 목록."""
    block = FORECAST[slug]["conditions"][cond][kind]
    for m in block["monsters"]:
        if m["name"] == name:
            return block["hours"], m["chance"]
    raise KeyError((slug, kind, cond, name))


# ---------------------------------------------------------------- 형식
def pct(p, day=False):
    """0~1 확률 -> '53%' / '1% 미만' / '0%'.

    day=True 는 그 위성 표에 있는(희귀도 > 0) 몬스터의 하루 확률이다.
    시뮬레이션에서 한 번도 안 나왔어도 불가능은 아니므로 '1% 미만'으로 적는다."""
    if p <= 0 and not day:
        return "0%"
    if p < 0.005:
        return "1% 미만"
    return f"{round(p * 100)}%"


def pct_range(a, b):
    lo, hi = min(a, b), max(a, b)
    a, b = pct(lo, True), pct(hi, True)
    return a if a == b else f"{a} ~ {b}".replace("% ~", " ~")


def int_range(vals):
    lo, hi = min(vals), max(vals)
    if hi == 0:
        return "1% 미만"
    if lo == hi:
        return f"{lo}%"
    return f"{lo} ~ {hi}%"


def pick_cell(slug, name, vals):
    """'한 번 뽑을 때' 칸. 항상 먼저 나오는 몬스터는 확률로 뽑히지 않으므로 따로 적는다."""
    return "첫 마리로 항상" if FIRST.get(slug) == name else int_range(vals)


def heat(p, day=False):
    """확률 칸: 진하기로 크기를 보여 주는 표시. 숫자는 그대로 글자로 남긴다."""
    # 낮은 확률끼리도 차이가 보이도록 제곱근으로 진하기를 정한다
    return f'<span class="lc-heat" style="--p:{p ** 0.5:.2f}">{pct(p, day)}</span>'


def moon_link(slug, up="../moons/"):
    name = next(n for s, n, _ in MOONS if s == slug)
    return f"[{name}]({up}{slug}.md)"


# ---------------------------------------------------------------- 몬스터 문서: 등장 확률
def odds_section(name):
    e = SPAWN[name]
    kind = e["kind"]
    label = next(l for k, _, l in KINDS if k == kind)
    order = [s for s, _, _ in MOONS]
    # 하루 동안 나올 확률이 높은 위성부터
    moons = sorted(e["moons"], key=lambda x: (-chance(x[0], kind, "normal-3", name)[1][-1], -x[1], order.index(x[0])))
    out = ["## 등장 확률", ""]
    if kind == "daytime":
        out += [
            "- **하루 동안**: 그날 한 마리 이상 나올 확률입니다. 주간 몬스터는 날씨·마감과 관계없습니다.",
        ]
    else:
        out += [
            "- **하루 동안**: 그날 한 마리 이상 나올 확률입니다. 마감 첫날(D-3) ~ 마감날(D-0) 범위이며, 마감이 가까울수록 높습니다.",
        ]
    out += [
        f"- **한 번 뽑을 때**: {label} 몬스터를 한 마리 뽑을 때 이 몬스터가 나올 확률입니다. (희귀도 × [시간 곡선](#시간대)) 시각에 따라 달라지면 범위로 적었습니다.",
        "- 몬스터를 죽이지 않았다고 보고 계산했습니다. 계산 방법은 [시간대별 기대 스폰](../moons/forecast.md#계산-방법)에 있습니다.",
        "- 표에 없는 위성에는 나오지 않습니다.",
        "",
    ]
    if kind == "daytime":
        out += ["| 위성 | 하루 동안 | 한 번 뽑을 때 | 희귀도 |", "|---|--:|--:|--:|"]
        for slug, rar, p in moons:
            day = chance(slug, kind, "normal-3", name)[1][-1]
            out.append(f"| {moon_link(slug)} | {pct(day, True)} | {int_range(p)} | {rar} |")
    else:
        out += ["| 위성 | 하루 동안 | 하루 동안 (일식) | 한 번 뽑을 때 | 희귀도 |", "|---|--:|--:|--:|--:|"]
        for slug, rar, p in moons:
            n3 = chance(slug, kind, "normal-3", name)[1][-1]
            n0 = chance(slug, kind, "normal-0", name)[1][-1]
            ecl = FORECAST[slug]["eclipseMin"]
            if ecl:
                e3 = chance(slug, kind, "eclipse-3", name)[1][-1]
                e0 = chance(slug, kind, "eclipse-0", name)[1][-1]
                ecl_s = pct_range(e3, e0)
            else:
                ecl_s = "일식 없음"
            out.append(f"| {moon_link(slug)} | {pct_range(n3, n0)} | {ecl_s} | {pick_cell(slug, name, p)} | {rar} |")

    # 시각별로 이미 나왔을 확률 (평상시, 마감 첫날)
    hours = chance(moons[0][0], kind, "normal-3", name)[0]
    cond = "주간 몬스터는 날씨·마감과 관계없습니다" if kind == "daytime" else "일식 아님, 마감 첫날(D-3) 기준"
    out += [
        "",
        "### 시각별로 이미 나왔을 확률",
        "",
        f"그 시각의 스폰 배치까지 한 마리 이상 나왔을 확률입니다. 색이 진할수록 높습니다. ({cond})",
        "",
        "| 위성 | " + " | ".join(f"{h:02d}시" for h in hours) + " |",
        "|---|" + "--:|" * len(hours),
    ]
    for slug, _, _ in moons:
        ch = chance(slug, kind, "normal-3", name)[1]
        out.append(f"| {moon_link(slug)} | " + " | ".join(heat(c) for c in ch) + " |")
    out += [
        "",
        "시각은 스폰 배치의 곡선 시각이라 실제로 나오는 시각과 조금 다릅니다. ([그래프 읽는 법](../moons/forecast.md#그래프-읽는-법))",
        "",
    ]
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------- 몬스터 문서: 시간대 그래프
def curve_svg(values, leave=None):
    W, H = 560, 210
    L, R, T, B = 46, 16, 14, 34
    ymax = 1.0 if max(values) <= 1.0 else 1.2
    pw, ph = W - L - R, H - T - B

    def x(h):
        return L + (h - 6) / 16 * pw

    def y(v):
        return T + (1 - v / ymax) * ph

    s = [f'<svg class="lc-curve" viewBox="0 0 {W} {H}" role="img" '
         f'aria-label="시간 곡선: ' + ", ".join(f"{h}시 {round(v * 100)}%" for h, v in zip(HOURS, values)) + '">']
    ticks = [0, 0.5, 1.0]
    for tv in ticks:
        cls = "lc-curve__base" if tv == 1.0 else "lc-curve__grid"
        s.append(f'<line class="{cls}" x1="{L}" x2="{W - R}" y1="{y(tv):.1f}" y2="{y(tv):.1f}"/>')
        s.append(f'<text class="lc-curve__tick" x="{L - 6}" y="{y(tv) + 4:.1f}" text-anchor="end">{round(tv * 100)}%</text>')
    for h in HOURS:
        s.append(f'<text class="lc-curve__tick" x="{x(h):.1f}" y="{H - 12}" text-anchor="middle">{h:02d}시</text>')
    if leave:
        hh, mm = map(int, leave.split(":"))
        lh = hh + mm / 60
        if lh <= 22:
            s.append(f'<line class="lc-curve__leave" x1="{x(lh):.1f}" x2="{x(lh):.1f}" y1="{T}" y2="{T + ph}"/>')
            anchor = "end" if lh > 18 else "start"
            dx = -5 if anchor == "end" else 5
            s.append(f'<text class="lc-curve__note" x="{x(lh) + dx:.1f}" y="{T + 12}" text-anchor="{anchor}">{leave} 떠남</text>')
    pts = " ".join(f"{x(h):.1f},{y(v):.1f}" for h, v in zip(HOURS, values))
    s.append(f'<polyline class="lc-curve__line" points="{pts}"/>')
    for h, v in zip(HOURS, values):
        s.append(f'<g class="lc-curve__pt"><title>{h:02d}시: {round(v * 100)}%</title>'
                 f'<circle class="lc-curve__hit" cx="{x(h):.1f}" cy="{y(v):.1f}" r="11"/>'
                 f'<circle class="lc-curve__dot" cx="{x(h):.1f}" cy="{y(v):.1f}" r="4"/></g>')
    s.append("</svg>")
    return "".join(s)


def curve_summary(values):
    lo, hi = min(values), max(values)
    if lo == hi == 1.0:
        return "하루 내내 **100%**(그대로)입니다. 시각에 따라 달라지지 않습니다."
    first, last = values[0], values[-1]
    i_lo, i_hi = values.index(lo), values.index(hi)
    if hi - lo <= 0.05:
        return (f"하루 내내 거의 그대로입니다. 가장 낮을 때도 **{round(lo * 100)}%**({HOURS[i_lo]:02d}시)입니다."
                if hi <= 1.0 else f"하루 내내 **{round(lo * 100)}~{round(hi * 100)}%**로 거의 일정합니다.")
    parts = []
    if hi > 1.0:
        parts.append(f"가장 높을 때 **{round(hi * 100)}%**({HOURS[i_hi]:02d}시)로 평소보다 더 잘 뽑힙니다.")
    if 0 < i_hi < len(values) - 1 and hi - first > 0.05 and hi - last > 0.05:
        parts.append(f"{HOURS[0]:02d}시 **{round(first * 100)}%**에서 올라가 {HOURS[i_hi]:02d}시에 가장 높고"
                     f"(**{round(hi * 100)}%**), {HOURS[-1]:02d}시에는 **{round(last * 100)}%**로 떨어집니다.")
    elif last < first and lo > 0:
        parts.append(f"늦을수록 낮아져 {HOURS[-1]:02d}시에는 **{round(last * 100)}%**입니다.")
    elif last > first:
        parts.append(f"이른 시간에는 **{round(first * 100)}%**로 낮고, 늦을수록 올라갑니다.")
    if lo == 0:
        zero_from = next(h for h, v in zip(HOURS, values) if v == 0)
        parts.append(f"{zero_from:02d}시부터는 **0%**라 새로 뽑히지 않습니다.")
    return " ".join(parts)


def time_section(name):
    values = CURVE[name]
    leave = LEAVE.get(name)
    out = [
        "## 시간대",
        "",
        "그 시각에 희귀도가 몇 %로 적용되는지입니다. (100% = 그대로, 0% = 안 나옴) 자세한 설명은 [생명체](index.md#시간대)에 있습니다.",
        "",
        curve_summary(values),
        "",
    ]
    if not (min(values) == max(values) == 1.0) or leave:
        out += [curve_svg(values, leave), ""]
    out += ['??? note "시각별 값"', ""]
    head = [f"{h:02d}시" for h in HOURS] + (["떠남"] if leave else [])
    vals = [f"{round(v * 100)}%" for v in values] + ([leave] if leave else [])
    out += ["    | " + " | ".join(head) + " |",
            "    |" + "--:|" * len(HOURS) + ("---|" if leave else ""),
            "    | " + " | ".join(vals) + " |", ""]
    if leave:
        out += ["주간 몬스터는 \"떠남\" 시각이 지나면 떠나고, 그 뒤로는 스폰되지도 않습니다.", ""]
    return "\n".join(out) + "\n"


def replace_section(text, title_re, new):
    sp = section_span(text, title_re)
    if not sp:
        return text
    return text[:sp[0]] + new + text[sp[1]:]


# ---------------------------------------------------------------- index.md: 위성별 비교
def index_odds_section():
    groups = {"inside": "실내", "outside": "외부", "daytime": "주간"}
    out = [
        "## 등장 확률",
        "",
        "그 위성에서 **하루 동안 한 마리 이상 나올 확률**입니다. 색이 진할수록 높고, 빈칸은 안 나옵니다.",
        "",
        "- 실내·외부는 일식 (Eclipsed) 아님, 마감 첫날(D-3) 기준입니다. 마감이 가깝거나 일식이면 더 높습니다.",
        "- 몬스터를 죽이지 않았다고 보고 계산했습니다. ([시간대별 기대 스폰](../moons/forecast.md#계산-방법))",
        "- 희귀도와 시각별 뽑힐 확률은 각 몬스터 문서와 [위성](../moons/index.md) 문서에 있습니다.",
        "",
    ]
    old = section(index_text, r"^## 등장 (위성|확률)")
    # 기존 절의 몬스터 순서·링크를 그대로 쓴다
    for kind, label in groups.items():
        sub = re.search(rf"^### {label} \{{#등장-{label}\}}\n(.*?)(?=^### |\Z)", old, re.M | re.S)
        rows = [r for r in table_rows(sub.group(1)) if r[0] != "몬스터"] if sub else []
        out += [f"### {label} {{#등장-{label}}}", "",
                "| 몬스터 | " + " | ".join(s for _, _, s in MOONS) + " |",
                "|---|" + "--:|" * len(MOONS)]
        for r in rows:
            name = strip_link(r[0])
            cells = []
            for slug, _, _ in MOONS:
                if any(m[0] == slug for m in SPAWN.get(name, {"moons": []})["moons"]):
                    cells.append(heat(chance(slug, kind, "normal-3", name)[1][-1], True))
                else:
                    cells.append("")
            out.append(f"| {r[0]} | " + " | ".join(cells) + " |")
        out.append("")
    tail = re.search(r"^### 은폐 수풀 \{#등장-은폐-수풀\}.*", old, re.M | re.S)
    if tail:
        out.append(tail.group(0).rstrip() + "\n")
    return "\n".join(out) + "\n"


def eol(path):
    """원래 파일의 줄바꿈(CRLF/LF)을 유지한다."""
    return "\r\n" if b"\r\n" in path.read_bytes() else "\n"


def main():
    changed = []
    for path in sorted(CRE.glob("*.md")):
        if path.name == "index.md":
            continue
        text = path.read_text(encoding="utf-8")
        m = re.match(r"# (.+)", text)
        name = m.group(1).strip() if m else ""
        new = text
        if name in SPAWN:
            new = replace_section(new, r"^## 등장 (위성|확률)\n", odds_section(name))
        if name in CURVE:
            new = replace_section(new, r"^## 시간대\n", time_section(name))
        if new != text:
            path.write_text(new, encoding="utf-8", newline=eol(path))
            changed.append(path.name)
    new_index = replace_section(index_text, r"^## 등장 (위성|확률)\n", index_odds_section())
    if new_index != index_text:
        (CRE / "index.md").write_text(new_index, encoding="utf-8", newline=eol(CRE / "index.md"))
        changed.append("index.md")
    print(len(changed), "files:", ", ".join(changed))


if __name__ == "__main__":
    main()
