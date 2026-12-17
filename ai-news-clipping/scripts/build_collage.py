#!/usr/bin/env python3
"""AI 뉴스 클리핑 JSON -> 콜라주 스타일 단일 HTML.

사용법:
    python build_collage.py clipping_data.json -o ai_news_clipping_20261210.html

외부 의존성 없음 (표준 라이브러리만 사용). 출력 HTML도 외부 리소스 없이 열린다.
"""
import argparse
import hashlib
import html
import json
import sys
from pathlib import Path

# 매체별 '종이' 스타일: (배경, 글자색, 강조색, 마스트헤드 폰트 계열)
SOURCE_STYLES = {
    "the economist": ("#ffffff", "#1a1a1a", "#e3120b", "serif"),
    "the new york times": ("#fbfbf8", "#111111", "#111111", "blackletter"),
    "financial times": ("#fff1e5", "#33302e", "#990f3d", "serif"),
    "the wall street journal": ("#f7f3ea", "#222222", "#0274b6", "serif"),
    "bloomberg": ("#111111", "#f5f5f5", "#ff7a00", "sans"),
    "reuters": ("#ffffff", "#222222", "#fa6400", "sans"),
    "associated press": ("#ffffff", "#222222", "#d11a2a", "sans"),
    "the washington post": ("#fcfcfc", "#111111", "#111111", "blackletter"),
    "the guardian": ("#f6f6f6", "#121212", "#052962", "serif"),
    "bbc": ("#ffffff", "#141414", "#bb1919", "sans"),
    "mit technology review": ("#ffffff", "#111111", "#a31f34", "sans"),
    "wired": ("#ffffff", "#000000", "#000000", "sans"),
    "the verge": ("#1d1b1f", "#f2f2f2", "#5200ff", "sans"),
    "the information": ("#fffdf6", "#1b1b1b", "#c4161c", "serif"),
    "axios": ("#ffffff", "#1d1d1d", "#2a62f4", "sans"),
    "nikkei asia": ("#ffffff", "#1d1d1d", "#00205b", "serif"),
}
DEFAULT_STYLE = ("#fffdf7", "#222222", "#555555", "sans")

CATEGORY_COLORS = {
    "기업": "#2f6fde",
    "기술": "#7a3fd1",
    "정책": "#d1493f",
    "투자": "#1f9d68",
    "반도체": "#d98a00",
    "사회": "#c2407e",
}

TAPE_COLORS = ["#f6d860cc", "#9fd3c7cc", "#f4a7b9cc", "#b8c0ffcc", "#c7e9a0cc"]


def esc(s):
    return html.escape(str(s or ""), quote=True)


def seed(text, mod):
    return int(hashlib.md5(text.encode("utf-8")).hexdigest(), 16) % mod


def style_for(source):
    key = (source or "").strip().lower()
    if key in SOURCE_STYLES:
        return SOURCE_STYLES[key]
    for k, v in SOURCE_STYLES.items():
        if k.replace("the ", "") in key:
            return v
    return DEFAULT_STYLE


def card_html(a, idx):
    title = a.get("title", "")
    bg, fg, accent, mast = style_for(a.get("source"))
    rot = (seed(title, 9) - 4) * 0.45  # -1.8deg ~ +1.8deg
    tape = TAPE_COLORS[seed(title + "t", len(TAPE_COLORS))]
    tape_rot = seed(title + "r", 14) - 7
    featured = bool(a.get("featured"))
    # 크기 리듬: featured=2x2, 그 외 일부는 가로 2칸
    size = "feat" if featured else ("wide" if idx % 5 == 2 else "")
    cat = a.get("category", "")
    cat_color = CATEGORY_COLORS.get(cat, "#666")
    tier = a.get("tier", 1)
    summary = a.get("summary", [])[:3]
    also = a.get("also_reported") or []

    lis = "".join(f"<li>{esc(s)}</li>" for s in summary)
    also_html = (
        f'<div class="also">함께 보도 · {esc(", ".join(also))}</div>' if also else ""
    )
    tier_html = '<span class="tier2">Tier 2</span>' if str(tier) == "2" else ""
    orig = (
        f'<div class="orig">{esc(a.get("original_title"))}</div>'
        if a.get("original_title")
        else ""
    )
    return f"""
<article class="clip {size} mast-{mast}" style="--bg:{bg};--fg:{fg};--ac:{accent};--rot:{rot:.2f}deg">
  <span class="tape" style="background:{tape};transform:translateX(-50%) rotate({tape_rot}deg)"></span>
  <header class="clip-head">
    <span class="masthead">{esc(a.get("source"))}</span>
    <span class="cat" style="background:{cat_color}">{esc(cat)}</span>{tier_html}
  </header>
  <h2>{esc(title)}</h2>
  {orig}
  <ol class="sum">{lis}</ol>
  <footer class="clip-foot">
    <a href="{esc(a.get("url"))}" target="_blank" rel="noopener noreferrer">출처: {esc(a.get("source"))} ↗</a>
    <span class="date">{esc(a.get("published"))}</span>
  </footer>
  {also_html}
</article>"""


CSS = r"""
*{box-sizing:border-box;margin:0;padding:0}
:root{--paper:#e9e1d3;--ink:#1d1b18}
body{
  font-family:"Pretendard","Apple SD Gothic Neo","Malgun Gothic","Noto Sans KR",system-ui,sans-serif;
  color:var(--ink);
  background:
    radial-gradient(circle at 20% 10%,rgba(255,255,255,.55),transparent 40%),
    radial-gradient(circle at 80% 70%,rgba(120,90,50,.10),transparent 45%),
    repeating-linear-gradient(45deg,rgba(0,0,0,.018) 0 2px,transparent 2px 6px),
    var(--paper);
  min-height:100vh;padding:48px 28px 80px;
}
.wrap{max-width:1320px;margin:0 auto}
.masthead-top{text-align:center;border-top:4px double var(--ink);border-bottom:4px double var(--ink);padding:18px 0 14px;margin-bottom:12px}
.masthead-top .kicker{letter-spacing:.35em;font-size:12px;text-transform:uppercase;opacity:.7}
.masthead-top h1{font-family:Georgia,"Times New Roman","Noto Serif KR","Batang",serif;font-size:clamp(40px,6vw,76px);font-weight:900;letter-spacing:-.02em;line-height:1.05;margin:6px 0}
.meta{display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px;font-size:13px;border-bottom:1px solid var(--ink);padding:6px 2px 10px;margin-bottom:22px}
.hod{
  font-family:Georgia,"Noto Serif KR","Batang",serif;font-size:clamp(18px,2.2vw,24px);font-style:italic;
  background:#1d1b18;color:#f4efe6;padding:16px 22px;margin:0 auto 34px;max-width:900px;
  transform:rotate(-.6deg);box-shadow:4px 6px 0 rgba(0,0,0,.18)}
.hod b{font-style:normal;color:#f6d860;margin-right:8px}
.board{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));grid-auto-flow:dense;gap:30px 26px;align-items:start}
.clip{
  position:relative;background:var(--bg);color:var(--fg);padding:26px 22px 18px;
  transform:rotate(var(--rot));transition:transform .25s ease,box-shadow .25s ease;
  box-shadow:0 1px 1px rgba(0,0,0,.08),2px 8px 18px rgba(60,40,20,.18);
  border-top:5px solid var(--ac);
  clip-path:polygon(0 1%,3% 0,22% .8%,47% 0,71% 1%,96% 0,100% 1.2%,99.4% 40%,100% 75%,99.2% 100%,72% 99.2%,44% 100%,18% 99.3%,0 100%,.6% 62%,0 30%);
}
.clip:hover{transform:rotate(0) scale(1.025);z-index:5;box-shadow:4px 16px 30px rgba(60,40,20,.28)}
.clip.wide{grid-column:span 2}
.clip.feat{grid-column:span 2;grid-row:span 2;padding:34px 32px 24px}
.tape{position:absolute;top:-11px;left:50%;width:96px;height:24px;z-index:2;box-shadow:0 1px 2px rgba(0,0,0,.12)}
.clip-head{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:12px;padding-bottom:9px;border-bottom:1px solid color-mix(in srgb,var(--fg) 25%,transparent)}
.masthead{font-weight:800;font-size:15px;color:var(--ac);margin-right:auto}
.mast-serif .masthead{font-family:Georgia,"Times New Roman",serif;font-style:italic}
.mast-blackletter .masthead{font-family:"Old English Text MT","UnifrakturMaguntia",Georgia,serif;font-size:18px;font-weight:400;color:var(--fg)}
.mast-sans .masthead{letter-spacing:.04em;text-transform:uppercase;font-size:13px}
.cat{color:#fff;font-size:11px;font-weight:700;padding:3px 8px;border-radius:2px}
.tier2{font-size:10px;border:1px solid currentColor;padding:2px 6px;opacity:.7}
.clip h2{font-family:Georgia,"Noto Serif KR","Batang",serif;font-size:21px;line-height:1.32;font-weight:800;letter-spacing:-.01em;margin-bottom:6px;word-break:keep-all}
.clip.feat h2{font-size:clamp(28px,3vw,38px);line-height:1.22;margin-bottom:10px}
.orig{font-size:12px;font-style:italic;opacity:.6;margin-bottom:12px;line-height:1.4}
.sum{list-style:none;counter-reset:s;margin:10px 0 14px}
.sum li{counter-increment:s;position:relative;padding-left:24px;font-size:14.5px;line-height:1.62;margin-bottom:7px;word-break:keep-all}
.clip.feat .sum li{font-size:16.5px;line-height:1.7}
.sum li::before{content:counter(s);position:absolute;left:0;top:3px;width:17px;height:17px;border-radius:50%;background:var(--ac);color:var(--bg);font-size:11px;font-weight:800;display:flex;align-items:center;justify-content:center}
.mast-blackletter .sum li::before,.wired .sum li::before{color:#fff}
.clip-foot{display:flex;justify-content:space-between;align-items:center;gap:8px;font-size:12.5px;border-top:1px dashed color-mix(in srgb,var(--fg) 35%,transparent);padding-top:10px}
.clip-foot a{color:var(--ac);font-weight:700;text-decoration:none}
.mast-blackletter .clip-foot a{color:var(--fg)}
.clip-foot a:hover{text-decoration:underline}
.date{opacity:.6}
.also{font-size:11.5px;opacity:.65;margin-top:7px}
.note{margin-top:46px;text-align:center;font-size:12px;opacity:.65;line-height:1.7}
@media (max-width:640px){.clip.wide,.clip.feat{grid-column:span 1;grid-row:auto}body{padding:28px 14px 60px}}
@media print{
  body{background:#fff;padding:0}
  .clip{transform:none!important;box-shadow:none;border:1px solid #ccc;border-top:5px solid var(--ac);break-inside:avoid;clip-path:none}
  .tape{display:none}.hod{transform:none}
}
"""


def build(data):
    arts = list(data.get("articles", []))
    # featured를 맨 앞으로
    arts.sort(key=lambda a: 0 if a.get("featured") else 1)
    cards = "".join(card_html(a, i) for i, a in enumerate(arts))
    tier1 = sum(1 for a in arts if str(a.get("tier", 1)) != "2")
    sources = sorted({a.get("source", "") for a in arts if a.get("source")})
    hod = data.get("headline_of_day")
    hod_html = f'<div class="hod"><b>오늘의 한 줄</b>{esc(hod)}</div>' if hod else ""
    title = data.get("title", "AI 뉴스 클리핑")
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} · {esc(data.get("date_label"))}</title>
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
  <div class="masthead-top">
    <div class="kicker">Daily AI Press Clipping · Tier-1 Sources</div>
    <h1>{esc(title)}</h1>
  </div>
  <div class="meta">
    <span>📅 {esc(data.get("date_label"))}</span>
    <span>수집 범위: {esc(data.get("window"))}</span>
    <span>기사 {len(arts)}건 · Tier 1 {tier1}건</span>
  </div>
  {hod_html}
  <main class="board">{cards}</main>
  <div class="note">
    출처 매체: {esc(" · ".join(sources))}<br>
    요약은 각 매체 보도를 바탕으로 재작성한 것이며, 원문은 각 카드의 링크에서 확인하세요.
  </div>
</div>
</body>
</html>"""


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("json_path")
    p.add_argument("-o", "--output", default="ai_news_clipping.html")
    args = p.parse_args()
    data = json.loads(Path(args.json_path).read_text(encoding="utf-8"))
    problems = []
    for i, a in enumerate(data.get("articles", []), 1):
        for f in ("title", "summary", "source", "url"):
            if not a.get(f):
                problems.append(f"기사 {i}: '{f}' 누락")
        if len(a.get("summary", [])) != 3:
            problems.append(f"기사 {i}: 요약이 3줄이 아님 ({len(a.get('summary', []))}줄)")
    if problems:
        print("경고:\n  " + "\n  ".join(problems), file=sys.stderr)
    Path(args.output).write_text(build(data), encoding="utf-8")
    print(f"저장 완료: {args.output} (기사 {len(data.get('articles', []))}건)")


if __name__ == "__main__":
    main()
