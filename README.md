# news — AI 뉴스 클리핑

최근 24시간 AI 뉴스를 티어1 매체(Economist, NYT, FT, WSJ, Bloomberg, Reuters 등)에서 10건 골라 콜라주 HTML 한 장으로 만드는 Claude 스킬과 결과물.

- `ai-news-clipping/` — 스킬 원본 (SKILL.md, 수집·렌더링 스크립트)
- `ai-news-clipping.skill` — 설치용 패키지
- `20261217/` — 2026-12-17 클리핑 결과
- `20261218/` — 2026-12-18 클리핑 결과
- `test-run/` — 2026-12-10 테스트 실행 결과

## 실행
```bash
python ai-news-clipping/scripts/fetch_candidates.py -o candidates.json
python ai-news-clipping/scripts/build_collage.py clipping_data.json -o ai_news_clipping_YYYYMMDD.html
```

## 매일 자동 실행 (GitHub Actions)
`.github/workflows/daily-clipping.yml`이 **매일 06:00 KST**에 실행되어 `YYYYMMDD/ai_news_clipping_YYYYMMDD.html`을 만들고 이 저장소에 커밋한다.

1. 저장소 **Settings → Secrets and variables → Actions → New repository secret**에 아래 중 하나를 추가
   - `ANTHROPIC_API_KEY` — Anthropic Console에서 발급한 API 키, 또는
   - `CLAUDE_CODE_OAUTH_TOKEN` — Claude 구독 사용자: 터미널에서 `claude setup-token` 실행 후 나온 토큰
2. **Actions → Daily AI News Clipping → Run workflow**로 한 번 수동 실행해 확인
