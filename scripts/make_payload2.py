import json

content = """🔍 **오늘의 관심 종목** — 신규 발굴
━━━━━━━━━━━━━━━━━━━━

▪ **LS일렉트릭** 010120 173,400원 (▲14.30%, 5일간+51.7%)
 ├ 美전력망법안(BAAJA) 트럼프 서명기대·키움목표가19만·북미매출27%
 └ ⚠️ 5일 급등 과열 우려, 법안 실제 서명·시행 여부 재확인 필요

▪ **AMD** AMD 데이터 미확보 (2026년 +100%)
 ├ 엔비디아 CEO공백 속 반사수혜 부각, 리사수 CEO가 후임후보로도 거론
 └ ⚠️ 목표가 $220~$550 극심한 편차, 엔비디아와 생태계 격차 여전

▪ **브로드컴** AVGO $303.54 (7월고점대비 -25%)
 ├ 11/20 단일거래일 -12.2%, 앤트로픽 $630억 칩계약 순환금융 논란
 └ ⚠️ AI밸류에이션 재평가 지속시 추가하락, 목표가$533 괴리 과도"""

print("length:", len(content))
assert len(content) <= 1800

with open("payload2.json", "w", encoding="utf-8") as f:
    json.dump({"content": content, "username": "M.A.V.I.S."}, f, ensure_ascii=False)
