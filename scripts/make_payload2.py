import json

content = """🔍 **오늘의 관심 종목** — 신규 발굴
━━━━━━━━━━━━━━━━━━━━

▪ **CoreWeave** CRWV 데이터 미확보 (최근 급등↔급락 반복)
 ├ 매출가이던스 상향·백로그 1,325억$ 사상최대(12/1 발표)
 └ ⚠️ 극심한 변동성·미검증 수익성(12/4 장중 -11%대 급락)

▪ **브로드컴** AVGO 데이터 미확보
 ├ 모건스탠리 AI반도체 '탑픽' 지정·12/9 실적발표 앞둠
 └ ⚠️ 임박한 실적 이벤트·고밸류에이션 부담

▪ **레인보우로보틱스** 277810 542,000원 (▼9.06%, 12/4)
 ├ 삼성전자 휴머노이드 양산협력 확대·기관순매수 6배 급증
 └ ⚠️ PER 1,400배 이상 극심한 고평가"""

print("length:", len(content))
assert len(content) <= 1800

with open("payload2.json", "w", encoding="utf-8") as f:
    json.dump({"content": content, "username": "M.A.V.I.S."}, f, ensure_ascii=False)
