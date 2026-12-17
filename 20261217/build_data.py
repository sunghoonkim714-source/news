import json
c=json.load(open("candidates.json",encoding="utf-8"))
def L(prefix):
    for x in c:
        if x["title"].startswith(prefix): return x["link"], x["published_kst"][:10], x["title"]
    raise SystemExit("not found: "+prefix)
A=[]
def add(key,src,title,summary,cat,also,featured=False):
    url,pub,orig=L(key)
    A.append(dict(title=title,original_title=orig,summary=summary,source=src,tier=1,url=url,published=pub,category=cat,also_reported=also,featured=featured))
add("States Sue A.I. Companies","The New York Times","美 4개 주, AI 빅테크에 '초위험 활동' 소송",
 ["로드아일랜드·켄터키·뉴햄프셔·뉴멕시코 주가 OpenAI·Anthropic·구글·메타와 딥시크 등 중국 기업을 연방법원에 제소했다.",
  "최첨단 AI 개발을 '초위험 활동'으로 규정하고, 독립 감시기관이 안전을 판정할 때까지 고위험 모델 학습·출시 금지를 요구했다.",
  "금전 배상 없이 개발 중단을 노린 첫 주 정부 공동소송으로, 가처분 인용 여부가 프런티어 AI 개발 속도를 좌우할 수 있다."],
 "정책",["Reuters","BBC","Associated Press","The Guardian","Axios"],True)
add("Google Agrees to Pay $1 Billion","The New York Times","구글, 10억 달러 내고 학교에 'AI 끄기' 허용",
 ["구글이 FTC와 합의해 10억 달러를 내고, 학교가 검색의 AI 모드를 끌 수 있게 하기로 했다.",
  "어린이·학교에 AI 기능을 밀어붙였다는 혐의에 대한 합의로, BBC는 이를 '기록적' 금액이라고 전했다.",
  "학생이 AI 없이 검색할 권리가 처음 제도화된 사례로, 교육 시장의 AI 기본 탑재 관행에 제동이 걸렸다."],
 "정책",["Reuters","Financial Times","BBC","Bloomberg","Associated Press"])
add("Letitia James, NY Attorney General","The New York Times","뉴욕 검찰총장, 엔비디아 조사 착수",
 ["레티샤 제임스 뉴욕주 검찰총장이 젠슨 황 CEO 스캔들과 관련해 엔비디아 조사를 시작했다.",
  "로이터에 따르면 조사는 황 CEO의 사생활 문제를 이사회가 얼마나 알았는지에 초점을 맞추고 있다.",
  "FT는 엔비디아 주가가 10월 최고점 대비 절반으로 떨어졌다고 보도했으며, 상원은 러트닉 상무장관 청문회를 앞두고 있다."],
 "기업",["Reuters","Bloomberg","Associated Press","Financial Times"])
add("Nvidia nears $17bn chip sale","Financial Times","Anthropic, 170억 달러 엔비디아 칩 금융 추진",
 ["Anthropic이 엔비디아 칩 구매를 위해 약 170억 달러 규모 금융을 골드만삭스·아폴로·블랙스톤과 협의 중이다.",
  "블룸버그는 엔비디아가 올해 발표한 5,000억 달러 파트너십에서 나온 첫 거래라고 전했고, 구조는 아직 유동적이다.",
  "공급사가 고객 자금을 뒷받침하는 '순환 금융' 논란이 다시 불거지고 있다고 블룸버그는 지적했다."],
 "투자",["Bloomberg","Reuters","The Information"])
add("EXCLUSIVE: OpenAI faces resistance","Reuters","OpenAI 추가 신용 확보에 은행들 '난색'",
 ["로이터 단독에 따르면 OpenAI가 추가 신용한도를 요청했으나 은행들의 저항에 부딪혔다.",
  "디 인포메이션은 OpenAI 경영진이 내년 봄 IPO 가능성을 논의했다고 보도했다.",
  "FT는 연준 고위 인사가 AI 붐이 금융 안정을 위협할 수 있다고 경고했다고 전해, AI 자금줄에 대한 경계가 커지고 있다."],
 "투자",["The Information","Financial Times"])
add("Cut Off From Nvidia","The New York Times","엔비디아 끊긴 中 AI 기업들, '총알받이' 우려",
 ["NYT는 엔비디아 칩 접근이 막힌 중국 AI 기업들이 경쟁에서 '총알받이'가 될까 우려한다고 보도했다.",
  "로이터는 중국 기업들이 미국과 '숨바꼭질'하며 칩을 확보하려 한다고 전했고, WSJ·WP는 중국군의 금지 칩 조달 정황을 보도했다.",
  "중국은 트럼프·시진핑 만찬에서 칩 '협력'에 합의했다고 밝혔지만 백악관은 정책 변화를 부인해 혼선이 이어진다."],
 "반도체",["Reuters","The Wall Street Journal","The Washington Post","Bloomberg"])
add("EXCLUSIVE: SpaceX developing in-house","Reuters","스페이스X, 브로드컴과 자체 AI 칩 개발",
 ["로이터 단독에 따르면 스페이스X가 브로드컴과 손잡고 자체 AI 칩을 개발 중이다.",
  "디 인포메이션은 이를 '엔비디아 대안' 확보 시도로 규정했다.",
  "구글·아마존·메타에 이어 또 하나의 대형 AI 수요처가 맞춤형 칩으로 이동해 엔비디아 의존 구조에 균열이 생기고 있다."],
 "반도체",["Bloomberg","The Information"])
add("TSMC confirms new $22.6 billion","Reuters","TSMC, 텍사스에 226억 달러 신규 공장",
 ["TSMC가 텍사스에 226억 달러 규모의 신규 반도체 공장 건설을 확정했다.",
  "NYT는 TSMC와 삼성의 증설로 텍사스가 미국 반도체 거점으로 부상하고 있다고 분석했다.",
  "같은 날 마이크론·애플의 85억 달러 미국산 메모리 계약도 나와, AI 수요가 미국 내 제조 투자를 끌어당기는 흐름이 뚜렷하다."],
 "반도체",["The New York Times","The Information"])
add("US Justice Department breached","Reuters","AI 해킹 물결, 美 법무부까지 뚫려",
 ["로이터는 미국 법무부가 AI 기반 해킹 공세의 일환으로 침해당했다고 보도했다.",
  "호주에선 울워스 온라인몰이 2027년까지 재개되지 못하고, 뉴질랜드는 생필품 비축을 권고했으며 올스테이트 장애도 AI 공격 탓으로 지목됐다.",
  "영국 총리는 AI 주도 사이버공격이 은행 계좌 접근을 끊을 수 있다고 경고해, AI 보안이 국가 안보 의제로 올라섰다."],
 "사회",["Bloomberg","Associated Press","BBC","The Guardian"])
add("OpenAI’s Skydive hailed","Financial Times","OpenAI '스카이다이브', 소비자 AI의 새 돌파구",
 ["OpenAI가 14일 말이나 글로 지시하면 AI가 맥 컴퓨터를 직접 조작하는 '스카이다이브'를 ChatGPT에 내놨다.",
  "기존 컴퓨터 조작 기능보다 10배 이상 빠르다는 것이 OpenAI 설명으로, 우선 맥 앱의 Pro·Business Premium 사용자에게 제공된다.",
  "FT는 소비자 AI의 새 돌파구로 평가했고, 더버지는 'AI 컴퓨터의 미래상'이라고 표현했다."],
 "기술",["The Verge"])
data=dict(title="AI 뉴스 클리핑",date_label="2026년 12월 17일 (목)",
 window="2026-12-16 16:00 ~ 2026-12-17 16:00 KST",
 headline_of_day="규제·소송이 AI를 조이는 사이, 칩과 자금을 둘러싼 쟁탈전은 더 거세졌다.",
 articles=A)
json.dump(data,open("clipping_data.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(len(A))
