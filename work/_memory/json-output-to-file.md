---
name: json-output-to-file
description: 분석 결과 JSON은 파일로만 저장하고 채팅에 다시 붙이지 않는다. 사용자가 쓰는 화면은 MVP_개선.html 이고, 스크립트로 자동 반영한다
type: feedback
updated: 2026-12-03
---
- 사용자는 채팅에 나온 JSON을 복사해서 옮기는 걸 싫어한다 (2026-12-03).
- 사용자가 작업하는 화면은 `work/MVP_kr/03_MVP/MVP_개선.html` 이다 (`mvp.html` 아님).
- 그래서 프롬프트가 "출력: JSON 하나만"이라고 해도, JSON은 파일로 저장하고 채팅에는 짧게 보고만 한다. 보여 달라고 하면 그때 보여 준다.
  - 리뷰 VOC(1단계) → `work/MVP_kr/02_분석결과/*.json` (keywords 포함)
  - 경쟁사 키워드 체크(2단계) → `work/MVP_kr/02_분석결과/*.json` (brand·product·market·cells·evidence·hooks)
- 저장한 뒤 `python3 work/MVP_kr/03_MVP/build/embed_results.py` 를 돌려 MVP_개선.html 안에 넣고 같이 커밋한다. 사용자는 페이지만 열면 된다.
- 2단계 아래 '원래 경쟁사 탭'은 `embed_legacy_comp.py` 로 넣는다 (tpl.html·mvp.html 자료를 고치면 다시 돌림).
- 우리 브랜드는 경쟁사 칸에 넣지 않는다 (페이지도 자동으로 뺀다).
- 사용자는 Claude Console(API)에 따로 돈 내는 걸 원하지 않는다 (2026-12-03). 페이지에서 API를 직접 부르지 않고, 페이지 버튼은 Claude Code 한 줄 명령(`/competitor-check`, `/review-analysis`)을 복사하게 한다.
