# news — AI 뉴스 클리핑

최근 24시간 AI 뉴스를 티어1 매체(Economist, NYT, FT, WSJ, Bloomberg, Reuters 등)에서 10건 골라 콜라주 HTML 한 장으로 만드는 Claude 스킬과 결과물.

- `ai-news-clipping/` — 스킬 원본 (SKILL.md, 수집·렌더링 스크립트)
- `ai-news-clipping.skill` — 설치용 패키지
- `20261217/` — 2026-12-17 클리핑 결과
- `test-run/` — 2026-12-10 테스트 실행 결과

## 실행
```bash
python ai-news-clipping/scripts/fetch_candidates.py -o candidates.json
python ai-news-clipping/scripts/build_collage.py clipping_data.json -o ai_news_clipping_YYYYMMDD.html
```
