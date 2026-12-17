#!/usr/bin/env python3
"""Google News RSS로 티어1 매체의 최근 N시간 AI 기사 후보를 모은다.

왜 이 스크립트가 필요한가:
  웹 검색 도구는 NYT·FT·Reuters·Economist·WSJ 등의 도메인 필터를 거부하는 경우가 많다.
  Google News RSS는 이 매체들의 헤드라인·매체명·정확한 게재 시각(pubDate)을 주므로
  '24시간 이내 + 티어1' 조건을 기계적으로 검증할 수 있다.

사용법:
    python fetch_candidates.py -o candidates.json            # 기본 24시간
    python fetch_candidates.py --hours 48 -o candidates.json # 뉴스가 적은 날
출력: 게재 시각 역순 JSON 배열 [{title, source, tier, published_utc, published_kst, link}]
"""
import argparse
import re
import json
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime

TIER1 = {
    "reuters.com": "Reuters", "nytimes.com": "The New York Times", "ft.com": "Financial Times",
    "economist.com": "The Economist", "wsj.com": "The Wall Street Journal",
    "bloomberg.com": "Bloomberg", "apnews.com": "Associated Press",
    "washingtonpost.com": "The Washington Post", "theguardian.com": "The Guardian",
    "bbc.com": "BBC",
}
TIER1_TECH = {
    "technologyreview.com": "MIT Technology Review", "wired.com": "Wired",
    "theverge.com": "The Verge", "theinformation.com": "The Information",
    "axios.com": "Axios", "asia.nikkei.com": "Nikkei Asia",
}
# RSS의 <source> 표기 -> 표준 매체명
ALIASES = {
    "reuters": "Reuters", "the new york times": "The New York Times", "new york times": "The New York Times",
    "financial times": "Financial Times", "ft": "Financial Times", "the economist": "The Economist",
    "wsj": "The Wall Street Journal", "the wall street journal": "The Wall Street Journal",
    "bloomberg": "Bloomberg", "bloomberg.com": "Bloomberg", "ap news": "Associated Press",
    "associated press": "Associated Press", "the washington post": "The Washington Post",
    "the guardian": "The Guardian", "bbc": "BBC", "bbc.com": "BBC",
    "mit technology review": "MIT Technology Review", "wired": "Wired", "the verge": "The Verge",
    "the information": "The Information", "axios": "Axios", "nikkei asia": "Nikkei Asia",
}
AI_TERMS = '(AI OR "artificial intelligence" OR OpenAI OR Anthropic OR DeepMind OR Nvidia OR chatbot OR "A.I.")'
KST = timezone(timedelta(hours=9))
# 검색어의 "AI"는 느슨하게 매칭되므로, 제목 기준으로 한 번 더 거른다 (--all 로 끌 수 있음)
TITLE_RE = re.compile(
    r"\b(AI|A\.I\.|artificial intelligence|OpenAI|Anthropic|Claude|ChatGPT|Gemini|DeepMind|"
    r"Nvidia|chip|chips|semiconductor|TSMC|Broadcom|data[- ]cent(er|re)s?|chatbot|LLM|model|"
    r"robot|automation|Huang|Altman|Amodei|xAI|Copilot|Megaspeed|deepfake|hack|cyber)", re.I)


def fetch(query):
    url = "https://news.google.com/rss/search?" + urllib.parse.urlencode(
        {"q": query, "hl": "en-US", "gl": "US", "ceid": "US:en"})
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (news-clipping-skill)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return ET.fromstring(r.read())


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--hours", type=int, default=24)
    ap.add_argument("-o", "--output", default="candidates.json")
    ap.add_argument("--all", action="store_true", help="제목 키워드 필터 끄기")
    args = ap.parse_args()

    window = "1d" if args.hours <= 24 else f"{(args.hours + 23) // 24}d"
    cutoff = datetime.now(timezone.utc) - timedelta(hours=args.hours)
    groups = [(TIER1, 1), (TIER1_TECH, 1)]
    # 매체를 몇 개씩 나눠 질의해야 한 매체(예: Bloomberg)가 결과를 독점하지 않는다
    queries = []
    for domains, tier in groups:
        doms = list(domains)
        for i in range(0, len(doms), 3):
            sites = " OR ".join(f"site:{d}" for d in doms[i:i + 3])
            queries.append((f"{AI_TERMS} ({sites}) when:{window}", tier))

    seen, out = set(), []
    for q, tier in queries:
        try:
            root = fetch(q)
        except Exception as e:  # 한 질의 실패가 전체를 멈추지 않게
            print(f"질의 실패: {q[:60]}... ({e})", file=sys.stderr)
            continue
        for it in root.iter("item"):
            title = (it.findtext("title") or "").strip()
            src_raw = (it.findtext("source") or "").strip()
            # 제목 끝의 " - 매체명" 제거
            if src_raw and title.endswith(" - " + src_raw):
                title = title[: -len(" - " + src_raw)]
            source = ALIASES.get(src_raw.lower(), src_raw)
            try:
                pub = parsedate_to_datetime(it.findtext("pubDate"))
            except Exception:
                continue
            if pub < cutoff:
                continue
            if not title or (not args.all and not TITLE_RE.search(title)):
                continue
            key = title.lower()[:80]
            if key in seen:
                continue
            seen.add(key)
            out.append({
                "title": title,
                "source": source,
                "tier": tier,
                "published_utc": pub.astimezone(timezone.utc).strftime("%Y-%m-%d %H:%M"),
                "published_kst": pub.astimezone(KST).strftime("%Y-%m-%d %H:%M"),
                "link": it.findtext("link"),
            })
    out.sort(key=lambda x: x["published_utc"], reverse=True)
    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print(f"후보 {len(out)}건 저장: {args.output} (최근 {args.hours}시간, 기준 {cutoff.astimezone(KST):%Y-%m-%d %H:%M} KST 이후)")


if __name__ == "__main__":
    main()
