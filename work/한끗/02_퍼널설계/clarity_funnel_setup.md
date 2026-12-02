# 한끗 Clarity 퍼널 만들기 따라하기

- 작성일: 2026-11-30
- 근거: Microsoft Clarity 공식 문서 (2026-11-30에 조사)
  - 퍼널: https://learn.microsoft.com/en-us/clarity/setup-and-installation/funnels
  - 스마트 이벤트: https://learn.microsoft.com/en-us/clarity/setup-and-installation/smart-events
  - API(이벤트·태그): https://learn.microsoft.com/en-us/clarity/setup-and-installation/clarity-api
  - 필터: https://learn.microsoft.com/en-us/clarity/filters/clarity-filters
  - 커스텀 태그: https://learn.microsoft.com/en-us/clarity/filters/custom-tags
  - 동의 API v2: https://learn.microsoft.com/en-us/clarity/setup-and-installation/clarity-consent-api-v2
- 사이트 사실(이벤트 이름·화면 순서)은 https://munteok-open.vercel.app/ 의 `js/app.js`를 2026-11-30에 직접 읽고 확인했어요.

## 0. 먼저 알아 둘 것

- 한끗은 주소가 바뀌지 않고 화면만 바뀌어요. 그래서 퍼널 단계는 **"페이지 방문"이 아니라 이벤트(`step_...`)로** 만들어야 해요.
- 사이트는 화면이 바뀔 때마다 `clarity("event", "step_화면이름")`을 보내요. 이런 이벤트는 Clarity의 **Settings → Smart events** 목록에 **API events**로 들어와요.
- 이벤트는 누군가 그 화면을 실제로 지나간 뒤에야 목록에 생겨요. → **먼저 내가 직접 동의하고 예시 경로·직접 입력 경로를 한 번씩 끝까지 해 보세요.** 그래야 단계에 고를 이벤트가 보여요.

## 1. 이벤트가 들어왔는지 확인

1. Clarity 프로젝트 열기 → **Settings → Smart events**
2. API events에 아래 이벤트들이 보이는지 확인
   `step_start`, `step_input`, `step_confirm`, `step_offers`, `step_profile`, `step_compare`, `step_result`, `step_alts`, `step_message`, `step_basis`
3. 안 보이면 1~2시간 뒤 다시 보기 (얼마나 걸리는지는 문서에서 못 찾음)

## 2. 퍼널 만들기 (공통 방법)

1. **Settings → Funnels → New funnel**
2. 왼쪽 목록의 이벤트를 오른쪽으로 **끌어다 놓기** = 단계 추가
3. 순서는 끌어서 바꾸고, 빼려면 단계 옆 **x**
4. 이름 짓고 **Save** → 대시보드에 퍼널 카드가 생겨요

## 3. 만들 퍼널 3개

### 퍼널 A. 직접 입력 경로 (진짜 지표)

| 순서 | 이벤트 | 뜻 |
|---|---|---|
| 1 | `step_start` | 시작 화면 |
| 2 | `step_input` | 조건 직접 넣기 (예시 경로는 여기를 안 지나감) |
| 3 | `step_confirm` | 조건 확인 |
| 4 | `step_profile` | 내 상황 입력 |
| 5 | `step_result` | 결과 보기 ← 핵심 목표 |

이름 예: `A_직접입력_결과도달`

### 퍼널 B. 전체 (예시 + 직접 입력)

`step_start` → `step_confirm` → `step_profile` → `step_result`

이름 예: `B_전체_결과도달`

- **예시 경로 숫자는 B − A로 어림해요.** (어림값: 한 사람이 두 경로를 다 해 보면 겹쳐 세질 수 있음)
- 4번의 코드 한 줄이 들어가면 B에 필터를 걸어 예시 경로만 정확히 볼 수 있어요.

### 퍼널 C. 깊이 쓰기

`step_result` → `step_alts` → `step_message`

이름 예: `C_결과후_시작준비`

## 4. 예시 경로를 정확히 나누는 코드 한 줄 (제안 — 사이트 담당자가 넣을 것)

이 저장소 밖(한끗 사이트 코드)이라 여기서는 고치지 않았어요. `js/app.js`의 `case 'sample':`, `case 'samplePair':`, `case 'mode':` 안에 아래처럼 경로 표시를 붙이면 돼요.

```js
// 예시 버튼 (case 'sample', case 'samplePair')
if (clarityOn) { window.clarity('set', 'path', 'sample'); window.clarity('event', 'path_sample'); }

// 직접 입력 (case 'mode')
if (clarityOn) { window.clarity('set', 'path', 'manual'); window.clarity('event', 'path_manual'); }
```

- 그러면 퍼널을 `step_start → path_sample → step_confirm → step_profile → step_result`처럼 경로별로 깔끔하게 만들 수 있어요.
- `path` 태그는 대시보드 필터 → **Custom tags**에서 고를 수 있어요 (반영까지 30분~2시간). 퍼널 화면 자체에 태그 필터가 걸리는지는 문서에서 못 찾음 → 이벤트(`path_sample`)를 단계로 쓰는 쪽이 확실해요.

## 5. 나눠 보기 (필터)

대시보드 위쪽 **Filters**에서:

| 보고 싶은 것 | 필터 위치 |
|---|---|
| 모바일 vs PC | User info → **Device** |
| 어디서 들어왔나 | Traffic → **Referring site**, Source, Medium, Campaign, Channel |
| 첫 방문 vs 재방문 | User info → 방문 유형 (정확한 메뉴 이름은 대시보드에서 확인) |

- 자주 쓰는 조합은 **Segment로 저장**해 두면 편해요.
- 단계별로 **녹화(recordings) 아이콘**을 누르면 거기서 멈춘 사람의 화면 녹화로 바로 가요. 본문 글자·금액은 가려져 있고 단계 표시와 버튼 이름만 보여요.

## 6. 퍼널 카드에서 볼 숫자

- **Conversion rate**: 퍼널을 끝까지 간 세션 비율
- **Sessions converted**: 끝까지 간 세션 수
- **Median time to convert**: 끝까지 가는 데 걸린 중간 시간 → "3분 만에 끝나요"가 맞는지 확인용
- 단계마다 넘어간 세션과 못 넘어간 세션 수

## 7. 동의율 (Clarity 밖에서)

- 동의율 = A·B 퍼널 1단계 세션 수 ÷ 전체 방문 수
- 전체 방문 수는 Vercel 프로젝트 → **Analytics** 탭에서 Web Analytics를 켜서 봐요 (사이트 담당자 작업).

## 8. 같이 고치면 좋은 것

- 사이트는 지금 `clarity('consent')`(옛날 방식)를 써요. 문서에서는 이 방식이 **곧 없어질 예정**이라고 해서, `consentv2`로 바꾸는 걸 권해요.

```js
window.clarity('consentv2', { ad_Storage: 'denied', analytics_Storage: 'granted' });
```

- 광고는 안 쓰니 `ad_Storage`는 `denied`로 두는 걸 제안해요 (가정).

## 못 찾은 것

- 퍼널 단계 최대 개수
- 단계 순서를 꼭 지켜야 전환으로 세는지
- 이벤트가 목록에 뜨기까지 걸리는 시간
- 퍼널 화면에 커스텀 태그 필터를 바로 걸 수 있는지
