import json

content = """⚠️ **정정 안내 — 엔비디아(NVDA)**
1차 브리핑에서 엔비디아 CEO 상태를 "돌발사임+청문회"로만 서술했으나, 본 저장소에 이미 확인된 사실(2026-11-23 SEC 8-K 공시, nvidianews.nvidia.com)에 따르면 **젠슨 황 CEO는 11/23부로 대표이사에 공식 복귀**했습니다. 경영권 공백 리스크는 해소됐으나, 12/1·12/3 의회 청문회(수출통제·Megaspeed 의혹)와 SEC 조사 등 규제 리스크는 여전히 진행 중입니다. 투자매력도를 🟡 중립 → 🟢 긍정적으로 상향 정정하며, 첨부 report.md도 함께 정정했습니다."""

print("length:", len(content))
assert len(content) <= 1800

with open("payload3.json", "w", encoding="utf-8") as f:
    json.dump({"content": content, "username": "M.A.V.I.S."}, f, ensure_ascii=False)
