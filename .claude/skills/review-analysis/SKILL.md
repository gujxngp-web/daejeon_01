---
name: review-analysis
description: MVP_개선 1단계용. 제품 리뷰를 찾아 페인·와우 키워드와 퍼소나를 JSON으로 저장하고 MVP_개선.html 에 넣고 커밋한다. "/review-analysis 브랜드 - 제품 | 시장 | 리뷰 기준" 형식으로 부른다.
---

# 리뷰 분석 (구독 안에서, API 요금 없이)

인자 예: `넘버즈인 - 3번 패드 | 한국 | 자사몰 + 올리브영·네이버·쿠팡`

1. 규칙과 출력 형식은 `work/MVP_kr/01_기획/리뷰분석_프롬프트.md` 의 시장·리뷰 기준에 맞는 버전을 그대로 따른다 (근거 등급, n 은 실제로 센 수, core/k 두 층, 의약 표현 금지, 자사몰 저점·체험단 따로).
2. WebSearch·WebFetch 로 리뷰를 찾는다. 못 찾은 값은 "못 찾음", 지어내지 않는다.
3. 저장: `work/MVP_kr/02_분석결과/<브랜드>_<제품>_VOC.json` (같은 제품이면 덮어쓴다)
4. `python3 work/MVP_kr/03_MVP/build/embed_results.py` → `work/MVP_kr/HANDOFF.md` 3줄 → 민감정보 검사 → 바꾼 파일만 커밋(`MVP_kr: <브랜드> <제품> 리뷰 분석`) → push.
5. 채팅에는 JSON을 붙이지 않고 3줄 보고.
