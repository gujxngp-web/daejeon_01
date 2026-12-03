---
name: json-output-to-file
description: 분석 결과 JSON은 파일로만 저장하고 채팅에 다시 붙이지 않는다. 대시보드가 폴더에서 자동으로 읽는다
type: feedback
updated: 2026-12-03
---
- 사용자는 채팅에 나온 JSON을 복사해서 옮기는 걸 싫어한다 (2026-12-03).
- 그래서 프롬프트가 "출력: JSON 하나만"이라고 해도, JSON은 정해진 폴더에 파일로 저장하고 채팅에는 3줄 보고만 한다. 사용자가 내용을 보여 달라고 하면 그때 보여 준다.
- apr 대시보드는 `python3 work/apr/05_MVP/mvp_build/build.py` 를 돌리면 아래 JSON을 자동으로 읽는다.
  - `work/apr/04_퍼소나/*.json` 중 `keywords` 가 있는 파일 → 1단계 퍼소나 화면 "리뷰 VOC 키워드"
  - `work/apr/02_경쟁사조사/*.json` 중 `cells` 가 있는 파일 → 2단계 경쟁사 화면 "우리 키워드를 경쟁사도 말하나"
- JSON을 저장한 뒤에는 build.py 를 돌려서 mvp.html 까지 같이 커밋한다.
