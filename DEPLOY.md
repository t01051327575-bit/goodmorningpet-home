# 배포 기록 — goodmorningpet-home

## visit.html 비대기 접수 `08:30–10:30` 통일 — 2026-12-12 02:5x

- 계기: index·preview-v2(`8:30–10:30`)·apply.html(`08:30~10:30`)은 이미 10:30인데 `visit.html`만 `08:30–10:00`으로 남아 있어, 같은 안내가 페이지마다 30분씩 달라 보이던 것.
- 수정 3곳(모두 `08:30–10:00` → `08:30–10:30`): ① `<meta name="description">`(비대기 진료 접수), ② 섹션 05 `.notice .big` "월·화·수 오전 08:30–10:30 접수", ③ 섹션 06 카톡 안내 문구 `#kakaoText` "비대기 진료: 월·화·수 오전 08:30–10:30 접수 (대기 최소 1시간)".
- 글자수는 그대로(10:00→10:30 같은 5자)라 카톡 문구 카운터 `353자 / 400자` 변동 없음. 참관 시간(`화요일 10:00~16:00`, index·preview-v2·llms.txt·vet-apply.html)은 비대기 접수와 무관해 손대지 않음.
- 커밋 `6c6fe57` → main = gh-pages. 라이브 <https://t01051327575-bit.github.io/goodmorningpet-home/visit.html> HTTP 200, md5 로컬 일치 `7d9d45d3ce273a150af80144b999011d`(직전 배포본 `30a7fc7e…`에서 교체 확인).
- 라이브 화면 실측: 섹션 05 "월·화·수 오전 08:30–10:30 접수" 표시, 카톡 문구도 10:30, 페이지 전체 `10:00` 잔존 0건(소스 3→0, 렌더 텍스트 검색 0).
- 스크린샷: `browser/visit_1030_section05-2026-12-12-025132.png`.

## apply.html 상단에 '1부터 올라가는' 카운트업 흐름 카드 — 2026-12-11 추가

- 계기: 사용자가 `apply-full.html`(하늘→핑크 카운트업 카드)과 `apply.html`(정적 한 줄) 화면을 나란히 보내며 **"흐름이 나와야지 1부터 시작해서 올라가는 것으로"** 지시. 이어 **"보호자님의 소개로 이어진 23년의 믿음도 나와야 하고"** 추가 지시.
- 참고 구현: 카운트업 카드는 `petmate-guide/gvn.html`이 아니라 **`apply-full.html` 히어로**(`HSTATS()` + `runCount()`, 연도 2003→2026 · 수술 1→21,425 · 건강검진 1→19,617, `p0~p4` 단계 색 → `done` 흰 상자)에 있었다. `gvn.html`은 정적 4칸 통계 카드뿐.
- 반영: `HOME()` 히어로(`.gmhero`) 바로 아래·누아 영상 카드 위에 `<section class="flw" id="flwCard">` 삽입. 배지 **"보호자님의 소개로 이어져 온 23년의 믿음"** → 연도 → 수술·건강검진 두 칸 → "2003년부터 오늘까지 · 원장님이 직접". 그라데이션은 `apply-full`과 같은 `#CBE8FA→#E3F0FB→#FBE3EC→#F9D3E0`.
- 정적 한 줄(`.gmstats` "2003년 개원 · 23년 같은 자리 · 수술 21,425건 · 건강검진 19,617건")은 카드와 같은 숫자를 두 번 보여주므로 제거.
- 애니메이션: `requestAnimationFrame`, 6초, 이징 `k²(1.6-0.6k)`, 페이지 진입 즉시 `1`·`2003`에서 시작. 홈 재진입·새로고침 때도 다시 1부터. `prefers-reduced-motion: reduce`면 애니메이션 없이 최종값(2026년·21,425·19,617)만.
- 클래스 충돌 정리: 기존 앱 CSS의 `.flow`(2열 그리드)와 `.done`(가운데 정렬 카드)과 겹쳐 처음엔 카드가 2열로 찌그러지고 숫자가 가운데 정렬됐다 → `.flw`·`.flw-s`·`.flw-done`으로 개명, `#flwCard` 사용.
- 실측(라이브 `3b632c8`, `https://t01051327575-bit.github.io/goodmorningpet-home/apply.html`): 390·430·1280px 모두 진입 직후 연도 `2003`·`1`·`1` → 2.5초 `2013`·`5,898`·`5,401`(박스 p2) → 7초 `2026년 · 23년차`·`21,425`·`19,617`(`flw-done`). 가로 스크롤 0(390/430/1280), 콘솔 오류 0, 카드 높이 261/267/312px, 새로고침 시 다시 1부터. 320px에서도 넘침 0(배지만 2줄).
- 스크린샷: `work_1211_flow/live-390-mid.png`·`live-390-final.png`·`live-390-full.png`·`live-1280-final.png`.

- **정식 주소(라이브):** <https://t01051327575-bit.github.io/goodmorningpet-home/> (HTTP 200)
- **저장소:** <https://github.com/t01051327575-bit/goodmorningpet-home> (Public)
- **Pages 게시 소스:** `gh-pages` 브랜치 / `(root)` · build_type `legacy` · `https_enforced: true`
- **첫 배포:** 2026-11-28 22:52 KST (커밋 `12e8e66`)

## 왜 gh-pages로 게시하나

Pickle의 GitHub 앱 설치 토큰에는 Pages/Workflows 쓰기 권한이 없습니다.

| 시도 | 결과 |
| --- | --- |
| `POST /repos/…/pages` (main / /) | 403 `Resource not accessible by integration` |
| `PUT /repos/…/pages` (소스 변경) | 403 `Resource not accessible by integration` |
| `.github/workflows/pages.yml` 푸시 | `refusing to allow a GitHub App to create or update workflow … without workflows permission` |
| `gh-pages` 브랜치 푸시 | ✅ 공개 저장소라 Pages가 자동 활성화됨 (source = gh-pages / root) |

`https://github.com/apps/pickle/installations/new`에서 저장소를 추가하는 것으로는 해결되지 않습니다(앱 자체의 권한 문제).
Pages 소스를 `main / (root)`로 바꾸려면 저장소 **Settings → Pages → Build and deployment → Source: Deploy from a branch → Branch: `main` / `(root)` → Save** 한 번이면 됩니다.

## 상단 메뉴 관절센터·피부센터 + '진료 신청' → apply.html — 2026-12-11 추가

- 계기: 사용자가 `preview-v2.html?v=8` 화면을 보고 ① 우측 상단 ‘진료 신청’이 `apply.html`이 아니라 예전 구글 폼으로 가는 점, ② 상단 메뉴에 `관절센터`·`피부센터`가 빠진 점을 지적 → 두 파일(`preview-v2.html`·`index.html`) 일괄 반영 승인.
- **진료 신청 링크 통일**: 구글 폼(`docs.google…1FAIpQLSeNPZIt6…`) 링크 10곳(미리보기 6 · 정식 4) → `apply.html`. `target="_blank"`·`rel="noopener"` 제거(같은 사이트 페이지라 새 창 불필요), `aria-label` ‘진료 신청서(구글 폼)를 새 창에서 열기’ → ‘진료 신청 페이지로 이동’, 카드 문구 ‘진료 신청서(구글 폼)가 새 창에서 열립니다’ → ‘진료 신청 페이지로 이동합니다’, 26칸 안내문 ‘진료 신청서(구글 폼)가 새 창에서 열리고’ → ‘진료 신청 페이지가 열리고’. 두 파일 모두 구글 폼 링크 0건.
- **상단 메뉴 8 → 10개**: `병원 소개 · 튼튼줄기 · 치과정밀 · 뚜아검진 · 오픈수술센터 · `**`관절센터`**(#care)` · `**`피부센터`**(#stem)` · FMT·장 케어 · 진료 안내 · 커뮤니티`. 두 앵커는 본문 증상 카드(`관절센터`→#care, `피부 레이저 · 줄기세포`→#stem)와 동일. 두 센터의 독립 섹션은 원래 없어(관절은 진료 안내 #care, 피부·레이저는 줄기세포 #stem 안에서 설명) 기존 앵커로 붙였다.
- **한 줄 유지 CSS**: `.nav` gap `clamp(13px,1.55vw,24px)` → `clamp(10px,1.2vw,18px)`, `.nav a` font `clamp(13.5px,1.02vw,14.5px)` → `clamp(13.2px,1.02vw,14.2px)`. 햄버거 전환 기준 `max-width:1080px` → `1179px`(10개는 1024~1080 한 줄에 안 들어감) — 옛 `v13`(1024~1080 한 줄 표시) 규칙 제거, 1180~1319px 구간은 `.head-cta .btn-sm` 좌우 패딩 16→12px. 모바일 펼침 메뉴에 `max-height:calc(100vh - var(--head-h))` + `overflow-y:auto`(항목 10개 대비).
- **실측(라이브, 2026-12-11 22:1x)**: 커밋 `2be3fbf` → main = gh-pages, Pages `built`. 라이브 `index.html` md5 = 로컬 `800f4f2710c53f568574b49493a59daf`, `preview-v2.html` md5 = 로컬 `62f9b9b469d311bac0404880ed43e22e`.
  - 1536px: 내비 744px · 10항목 top 동일(한 줄) · 우측 `.head-cta`까지 여유 133px · 가로 스크롤 0.
  - 1280px: 내비 678px · 한 줄 · 여유 116px(index·preview-v2 동일) · 가로 스크롤 0.
  - 1440px: 컨테이너가 1320px로 고정(1536과 같은 폭)이고 gap만 더 좁아지므로 1536 실측보다 여유가 큼.
  - 1097px·1024px: 내비 숨김 + 햄버거, 펼치면 10항목 세로 목록(스크롤 동작). 384px(휴대폰 폭): 햄버거 → 10항목, 가로 스크롤 0, 세로 스크롤로 모두 접근.
  - `관절센터` 클릭 → `#care`(섹션 top 105px, 고정 헤더 64px 아래), `피부센터` 클릭 → `#stem`(동일). 상단 `진료 신청` 클릭 → `https://t01051327575-bit.github.io/goodmorningpet-home/apply.html`(제목 ‘진료 신청 | 분당 굿모닝펫동물병원’) 착지.
- 스크린샷: `downloads/gmp_home_index_pc_1920_nav10.png`(정식 홈 1920px 뷰포트) · `downloads/gmp_home_index_pc_1280_nav10.png`(정식 홈 1280) · `downloads/gmp_home_preview_v2_pc_1280_nav10.png`(미리보기 1280).

## 숙제를 원장님·직원 각자 + 누르는 SWOT 분석기 — 2026-12-10 추가

- 대상: `vet-apply.html`(단축 <https://is.gd/Ee1oZJ>, 숙제 섹션 `#hw`). 사용자 지시 “원장님도 쓰고 직원도 각자 써야 해” + “SWOT를 누르면서 분석이 나올 수 있게”.
- **각자 작성**: `#hw` 도입문에 “원장님·직원(수의사·실장·테크니션)이 각자 자기 종이에 따로” 명시, `.hw-who` 칩 줄(각자 한 장씩 / 원장님 / 수의사 / 실장·원무 / 테크니션·보건사) 추가. 숙제 1~3 카드에 **원장님이면/직원이면** 분기 문장과 예시 2종을 넣었다(직원은 ‘내 자리 기준’).
- **숙제 4 분기**: `.hw-branch` 블록 2개 — `원장님이면 · 직원 점검`(직원에게 물어 업무 적합 점검) / `직원이면 · 내 업무·적성 점검`(내가 잘하고 좋아하는 것 → 지금 업무와 맞는지, 바꾸거나 배우고 싶은 일 1가지).
- **AI 프롬프트**(`pre#aiPrompt`, 1,460자): `[내 상황]`에 ‘지금 자리’·‘함께 참관 가는 사람’을 넣고, 진행 1번에서 원장님/직원을 먼저 확인한 뒤 `[원장님이면]`(매뉴얼 10줄·강점·SWOT+10년 뒤·직원 점검표) / `[직원이면]`(내 일하는 기준·내 자리 강점·SWOT+10년 뒤 내 모습·업무 적합도 표) 로 갈라 질문하게 바꿨다. 정리 결과도 원장님용·직원용 5종으로 구분.
- **SWOT 분석기**(`<section class="swot" id="swot">`, 숙제 4 카드 아래): S·W·O·T 4그룹 × 실전 칩 6개(2열 그리드, 최소 35px 터치) + 그룹별 ‘직접 적기’ 1줄. 누르면 `#swOut`에 ① S/W/O/T 요약표 ② 교차 전략(강점×기회=밀어붙일 것 / 약점×기회=메울 것 / 강점×위기=지킬 것 / 약점×위기=참관 때 물어볼 것)이 즉시 나온다. 조사(은/는·이/가·을/를·와/과·으로/로)는 받침 계산으로 처리해 “밀림는” 같은 문장을 막았다.
- **연동**: `SWOT 결과 복사`(클립보드) + `숙제 메모에 넣기`(`#hwMemo`에 삽입, 숙제 3 체크 자동, 같은 버튼을 다시 눌러도 마커 `[참관 전 숙제 3 — SWOT]` 뒤만 교체해 중복 없음). ‘지금 자리’ 라디오 선택을 읽어 원장님=병원 전체 / 그 외=내 자리 기준으로 안내.
- 신청서 `05` 체크 라벨·`숙제 목록 복사`(462자)도 원장님/직원 양쪽 문구로 수정. 01 ‘지금 자리’ 아래에 “직원도 각자 이 신청서로 숙제를 적어 오시면 됩니다” 한 줄.
- 검증(로컬 headless Chromium 390·768·1440px): 가로 스크롤 0, 콘솔 오류·경고 0, 칩 넘침 0, 390px 칩 2열 유지, 복사 1,460자/462자 실제 클립보드 확인, 메모 두 번 넣기 시 마커 1개(중복 없음), 제출 payload의 `hw`·`hwMemo`·`learnEtc` 확인(응답은 목, 실제 시트 미기록).
- 라이브 확인: Pages `built`, `vet-apply.html`·`visit.html` HTTP 200·md5 로컬 일치. 실제 배포 페이지에서 칩 선택 → 교차 전략 4줄 → ‘숙제 메모에 넣기’ → 05 메모 삽입 + 숙제 3 체크 + 토스트까지 확인. `visit.html` 풋터 링크 문구도 `참관 신청 · 사전 숙제 4가지(원장님·직원 각자)`로 바꿨다. 숙제 4 카드의 `</p>` 짝을 맞추는 마크업 정리 커밋 포함.

## 참관 전 사전 숙제 + AI 인터뷰 프롬프트 — 2026-12-10 추가

- 대상: `vet-apply.html`(참관 신청서, 단축 <https://is.gd/Ee1oZJ>). `visit.html`은 거래처·업체 담당자용 **외부 방문·미팅 안내**라 숙제는 넣지 않고, 풋터 링크만 `vet-apply.html#hw`로 바꿨다.
- 헤더 facts 다음, `<form id="apply">` 앞에 `<section class="hw" id="hw">`를 넣었다. 도입 질문 제목 “원장님, 병원에 매뉴얼이 있나요?” + 숙제 4가지 카드.
  1. 내가 좋아하는 것·싫어하는 것(잘하는 것은 신청서 03 ‘잘하는 것 3가지’ 칸으로 안내)
  2. 우리 병원 강점(자랑거리)
  3. 우리 병원 SWOT + 10년 뒤 모습·가장 걱정되는 것(신청서 04 ‘10년 뒤의 나’·‘걱정되는 것’ 칸으로 안내)
  4. 직원에게 “무엇을 잘하고, 무엇을 좋아하나요?” 물어 지금 맡은 업무와 맞는지 점검
- 기존 신청서 칸(03 잘하는 것/어려운 것, 04 1년·10년 뒤·걱정)과 중복되지 않게, 숙제 설명에서 그 칸으로 넘겨 적게 안내했다. 03·04 hint에도 숙제 연결 한 줄을 넣었다.
- `.aibox`: ChatGPT·Claude 새 대화창에 붙여넣는 인터뷰 프롬프트(900자, `pre#aiPrompt`) + `AI 질문 복사`·`숙제 목록 복사` 버튼(Clipboard API + `execCommand` 폴백, `.toast`로 결과 안내). 프롬프트는 ① 기본 매뉴얼 초안 ② 강점 5가지 ③ SWOT+10년 뒤 ④ 직원 점검표 ⑤ 참관 전 질문 3가지를 표로 뽑게 되어 있고, 기존 병원·개원 준비 모두에 쓰인다.
- 신청서에 `05 참관 전 숙제(선택)` fieldset(체크 4개 `name="hw"` + `hwMemo` 메모·공유 링크)을 넣고 동의를 `06`으로 밀었다. 접수 시 `hw`·`hwMemo` 키를 그대로 보내고, 시트에 해당 열이 없으므로 `learnEtc`(그 밖에 궁금한 것) 끝에 `[참관 전 숙제] …` 한 줄로 붙여 `그밖에궁금한것`·`신청서전체` 열에 남게 했다.
- 검증(로컬 headless Chromium, 360·390·768·1440px): 가로 스크롤 0, 콘솔 오류·경고 0, 복사 900자/278자, `#apply` 이동 정상. 제출 payload에 `hw`·`hwMemo`·`learnEtc` 확인(응답은 목으로 대체, 실제 시트에는 쓰지 않음). 라이브 md5 = 로컬 일치(vet-apply.html·visit.html).

## 수정 → 배포

```bash
git add -A && git commit -m "문구 수정"
git push origin main
git push origin main:gh-pages   # 현재 Pages 소스
```

반영 확인: 1~2분 뒤 `curl -s -o /dev/null -w "%{http_code}" https://t01051327575-bit.github.io/goodmorningpet-home/`

## 절대 주소가 들어간 곳 (2026-11-28 교체 완료)

`index.html` 5곳 — `og:image`, `og:url`, `canonical`, JSON-LD `url`, JSON-LD `image`.
이전 임시 주소 `https://t01051327575-bit.github.io/petmate-guide/home/` → `https://t01051327575-bit.github.io/goodmorningpet-home/`.
(`petmate-guide/ghn.html`·`gen.html` 링크는 그대로 둔다. `net.html`은 2026-11-29부터 보호자용 페이지에서 링크하지 않는다.)


## 보호자 원데이 클래스 신청 페이지 (class-apply.html) — 2026-11-28 추가

- 페이지: <https://t01051327575-bit.github.io/goodmorningpet-home/class-apply.html> (단축 <https://is.gd/MZFG8P>)
- 원본: ChatGPT가 만들어 준 단일 HTML(`attachments/2026-11-28/Index-5b70a85…html`). 포스터가 base64 2.9MB로 박혀 있어 `assets/img/class-apply-poster.jpg`(298KB)로 분리했다.
- 신청 접수: **Google Form** `1nwauyz5rYHnlB_q4VeQ0_gHz_b5cv9bMcA-f5r9MgOY`
  - 응답 페이지: <https://docs.google.com/forms/d/e/1FAIpQLSc20V1fXjBVDYwqwe-HkXeDKm1RFRx0r-fM78Uq76oZkmkauw/viewform>
  - 응답 시트: `1TNtEbsFv6DYKYi7hdKsUbSWRe-5Hf4KFnDlB3rhSRms` (`시트1`)
- 페이지의 `<form>` 은 GAS가 아니라 이 폼의 `formResponse` 로 `method=post` + 숨은 iframe 전송을 한다. 필드 이름(`entry.1156570607` 등)은 폼 질문의 entry ID와 1:1이다.
- **질문을 고치면 entry ID가 바뀔 수 있으니**, 폼 편집 후 `viewform` HTML의 `FB_PUBLIC_LOAD_DATA_` 에서 entry ID를 다시 확인해 `class-apply.html` 의 `name="entry.…"` 를 맞춰야 한다.
- 새 응답 알림: `scheduled-actions/📋-보호자-클래스-신청-알림` (15분 간격, 시트 기록 + 채팅 보고). 메일 알림은 구글 폼 `응답 → ⋮ → 새 응답 이메일 알림 받기` 를 켜면 Google이 직접 보낸다.

## 오픈 수술실 실제 사진 반영 — 2026-11-29

- `index.html` 병원 소개 섹션의 ‘오픈 수술실’ 안내 상자를 텍스트 박스 → 사진 카드(`figure.open-surgery`)로 바꿨다.
- 사진 원본: `attachments/2026-11-29/temp_1795908933929.-956235407-7f48eeb650dd4fb7948c11473c5c94e7.jpg` (2048×1536, 유리창 너머에서 촬영 — ‘최첨단 오픈 수술실 OPERATION ROOM’ 문구·무영등·수술 현미경·마취 모니터·장봉환 원장님 집도).
- 보정: 평균 밝기가 66/255 로 어두워 gamma 1.55 · 대비 1.12 · 채도 1.10 만 적용(구도·인물·장비는 손대지 않음).
- 웹 자산: `assets/img/open-surgery-room.jpg` 1400×1050 (202KB) · `open-surgery-room-700.jpg` 700×525 (59KB), JPEG q82 progressive. `srcset`+`sizes`(데스크톱 540px 슬롯 / 모바일 100vw)로 390px 폰에서는 1400w, 데스크톱 1x 에서는 700w 를 받는다.
- 표시: `aspect-ratio: 4/3` + `object-fit: cover` — 원본이 4:3 이라 잘림 0. 좌하단 ‘실제 수술실’ 배지, 아래 `os-body` 에 기존 안내문 + “사진은 유리창 너머에서 촬영한 실제 오픈 수술실입니다.” 한 줄.
- 테마: 카드 배경 `#fff` 고정이라 핑크·하늘 / 아이보리·네이비 양쪽에서 동일하게 읽힌다(테두리만 `--line`).

### 실측 (2026-11-29, 커밋 `2985e1c` → main·gh-pages)
- 라이브 index.html·styles.css md5 = 로컬과 일치, 이미지 2종 HTTP 200(202,063 / 59,043 bytes).

## 보호자용 페이지 정리 + 평생주치의 반영 — 2026-11-29

- **A to Z 진입 차단:** `index.html`의 26칸 타일을 `<a href=…net.html>` → 클릭 불가 `<li>`(cursor: default)로 바꿨다. 하단 `A~Z 그물망 포털 열기` 버튼과 안내문, 푸터 `G-시리즈 포털` 링크를 지우고, 26칸 아래에 “보기 전용” 한 줄을 남겼다. 03 섹션·타일·내비 `G-시리즈` 앵커는 그대로 유지.
- **참관 배너 제거:** `index.html`의 `FOR VETERINARIANS / 수의사·병원 참관 신청` 배너와 푸터 `참관 신청` 링크를 뺐다. `vet-apply.html`은 수의사 공유용으로 그대로 배포한다.
- **평생주치의:** 병원 소개 섹션에 `figure.lifetime` 카드(사진 + “아이의 건강, 그리고 보호자와의 소통” + 진료·검사·수술·경과 확인을 원장이 직접 본다는 본문)를 넣고, 히어로에 `.hero-philosophy` 한 줄을 추가했다. 사진은 `assets/img/lifelong-doctor.jpg`(생성 이미지).
- **진료 시간표 정정:** 09:00–12:00 = 진료·검진(월·화·수), 14:00–18:00 = 수술(월·화), **수요일 오후 휴진**. 옆 설명(휴진 안내·섹션 도입문)과 JSON-LD `openingHoursSpecification`도 같이 고쳤다.
- **키오스크 안내 정정:** “모든 제품이 상시 비치되어 있지는 않다”는 조건을 진료 안내 카드와 FAQ 두 곳에 반영.
- 메타 설명(description·og:description·JSON-LD)에서 G-시리즈 A~Z 문구를 빼고 평생주치의 메시지로 교체.
- 폭 320·360·390·414·600·768·900·1024·1280·1920px 전부 `scrollWidth == innerWidth`(가로 스크롤 0), 사진 박스 비율 4:3 유지.
- 콘솔 오류·실패 요청 0건. 390px 캡처: `downloads/goodmorningpet-home-surgery-390.png`.

## 수의사·병원 참관 신청 페이지 (vet-apply.html) — 2026-11-29 추가

- 페이지: <https://t01051327575-bit.github.io/goodmorningpet-home/vet-apply.html> (단축 <https://is.gd/Ee1oZJ>)
- 홈페이지 `FOR VETERINARIANS` 카드(`#vetTitle`)와 풋터 `참관 신청` 이 이 페이지로 바로 연결된다. 이전에는 `petmate-guide/gen.html` 로 보냈고, 그 페이지 맨 위 큰 버튼이 `class.html`(보호자 클래스)이라 수의사가 보호자 안내로 떨어졌다.
- 신청 접수: 기존 참관 신청 결과 시트 `1zG0FRYddx83a-O0UBV1ciegQQs1kk4QIzgo0SZBVH0g`의 `신청` 탭에 그대로 쌓인다 — 2026-11-21 배포한 Apps Script 저장 서버(`.../AKfycbyH07bAIOhfGeQ2.../exec`)에 `{fn:'submitApply'}` 를 POST 한다. 참관코드(4자리)는 서버가 발급.
- 전송은 `Content-Type: text/plain;charset=utf-8`(사전 요청 없이 보내는 simple request) + `fetch`. Apps Script 응답에는 `Access-Control-Allow-Origin: *` 가 붙어 있어 GitHub Pages에서 바로 읽힌다(2026-11-29 실측).
- 칸 구성은 `참관신청_Code.txt`의 `H_APPLY` 머리줄과 맞췄다(이름·연락처·병원·자리·연차·희망일·함께 오는 분·배우고 싶은 것·가장 보고 싶은 것·그 밖에 궁금한 것·잘하는 것/어려운 것 3·나를 한 문장으로·1년/10년 뒤·가져가고 싶은 것·하루 일과·참관 전 마음·걱정·개인정보/사진 동의).
- `have`(우리 병원에 있는 것)·`bingo`·`ix` 는 이 페이지에서 비워 보낸다. 참관 뒤 코칭 리포트에서 채우는 칸이다.
- 날짜는 `type=date` + `min=2026-12-01`. 화요일이 아니면 경고만 보이고 막지는 않는다(다른 요일 요청은 ‘그 밖에 궁금한 것’으로 받는다).
- 신청서를 보내면 참관코드와 준비물·주차 안내가 나오는 완료 화면으로 바뀐다.

## 확인 체크리스트 (2026-11-28 실측)
- [x] 정식 주소 HTTP 200, 라이브 HTML = 커밋본과 동일(md5 일치)
- [x] 자산 12종 200 — css·js·폰트·favicon·이미지 6장(og·hero·hospital-front·lecture·award·volunteer·video-poster)·영상 2.0MB
- [x] 외부 링크 3종(petmate-guide ghn/gen/net) 200, 카카오맵 302(정상 리다이렉트)
- [x] 내부 앵커 9개 전부 대상 id 존재
- [x] 영상: H.264(avc1)+AAC, 29.3초, faststart(moov 선행) → 모바일 즉시 재생 가능
- [x] 카카오톡 ID 복사 버튼 → 클립보드 `goodpet`, 토스트 "카카오톡 ID goodpet 을 복사했습니다"
- [x] 모바일 390px 가로 스크롤 0(scrollWidth 390), 메뉴 열림 동작, PC 1440px 가로 스크롤 0
- [x] 콘솔 오류 0건, 실패 요청 0건
- [x] 단축 링크 <https://is.gd/RvjTCn> → 정식 주소 301

## 색상 테마 선택 (핑크·하늘 / 아이보리·네이비) — 2026-11-28 추가

- `index.html` 헤더 우측 상단 알약 버튼(`.theme-switch`)으로 두 팔레트를 고른다. 기본값은 **핑크·하늘**.
- `html[data-theme="pink" | "ivory"]` 로 CSS 변수만 갈아 끼우고, 고른 값은 `localStorage['gmp-theme']` 에 남는다.
  GitHub Pages 가 `t01051327575-bit.github.io` 한 호스트라 `petmate-guide/class.html`·`class-apply.html` 과 같은 키를 공유한다.
- 주소 파라미터: `?theme=pink`(또는 `pink-sky`) / `?theme=navy`(=`ivory`, `default` 도 같은 뜻).
  파라미터는 **그 방문에만** 적용하고 저장값을 덮어쓰지 않는다. 버튼으로 직접 고르면 주소의 `?theme=` 를 지워 새로고침해도 유지된다.
- 첫 페인트 전에 `<head>` 인라인 스크립트가 `data-theme` 을 붙여 색이 깜빡이지 않는다.
- 테마를 바꾸면 `meta[name=theme-color]` 도 함께 바뀐다(핑크 `#FDF2F5` / 아이보리 `#F7F5F0`).
- pink 팔레트: 배경 `#FDF2F5`, 카드 `#fff`, 본문 `#1F2A37` 딥 차콜, 포인트 `#2A7EA6`(하늘 `#7EC8E3` 를 눌러 흰 글자 대비 확보), 장식 `#F6B8C8`.
- `class-apply.html` 은 같은 파일 안에서 CSS 변수(`--accent` 등)로 테마를 처리한다.

## class-apply.html 링크 미리보기(OG) 이미지 — 2026-11-28 교체

- 기존에는 본 홈페이지와 같은 `assets/img/og.jpg`(네이비 + ‘스무 살까지, 함께 걷는 병원’)라서 링크를 붙이면 두 페이지가 구분되지 않았다.
- `assets/img/class-apply-poster.jpg` 를 잘라 **`assets/img/og-class-apply.jpg`(1200×630, 151KB)** 를 새로 만들고 `og:image`·`twitter:image` 만 교체했다. `index.html` 의 `og.jpg` 는 그대로 둔다.
- 다시 만들 때: 저장소 루트에서 `python3 tools/make_og_class.py` (포스터 크롭 범위는 스크립트의 `box` 값). 같은 파일이 바이트까지 같게 나온다.


## 오시는 길 표준 안내 반영 — 2026-11-29

- `index.html`(07 오시는 길), `vet-apply.html`(참관 신청), `class-apply.html`(보호자 클래스 신청)에 같은 기준의 오시는 길 안내를 넣었다.
- 표준: 위치(경기 성남시 분당구 정자일로 55, 분당두산위브 108동 110호 · 금곡동) / 대중교통(신분당선·수인분당선 미금역 7·8번 출구, 걸어서 약 10분 · 약 0.9km) / SRT(수서역 → 수인분당선 미금역 직통 약 25분) / KTX(서울역·용산역 → 환승 → 미금역) / 자가용(경부고속도로 판교IC 또는 분당수서로 금곡IC → 5~10분, 내비 '굿모닝펫동물병원' 또는 '분당두산위브 상가주차장') / 주차(단지 내 상가 주차장, 3시간 무료).
- 도보 시간은 카카오맵 실측(미금역 7·8번 출구 → 병원 0.9km)을 근거로 '약 10분'으로 통일했다(2026-11-29 희진 님 확인).
- `vet-apply.html`에는 참관 안내(화요일 10:00~16:00 · 오전 외래 진료 + 오후 수술·원내 시스템 투어)를 머리 카드에, 오시는 길 카드를 신청서 아래에 새로 넣고 eyebrow를 '굿모닝펫 동물병원 · 진심 참관'으로 바꿨다.

## 평생주치의 사진을 장봉환 대표원장 실제 사진으로 교체 — 2026-11-30

- **사진:** 희진 님이 보내준 원장님 프로필 사진(`attachments/2026-11-30/temp_1796009986136…jpg`, 1463×2048 세로형, 하얀 의사 가운·가슴 자수 ‘굿모닝PET동물병원 원장 장봉환’)을 `assets/img/lifelong-doctor.jpg`(1200×1680, 109KB)와 `lifelong-doctor-700.jpg`(700×980, 42KB)로 만들어 기존 생성 이미지 자리에 넣었다(JPEG q84 progressive, PIL LANCZOS, 원본 비율 그대로).
- **잘림 방지:** 세로형이라 모바일은 `.lt-photo img`를 `aspect-ratio: 4/5` + `object-fit: cover` + `object-position: 50% 14%`로, 데스크톱(≥900px)은 사진 칸이 본문 높이에 맞춰 늘어나므로 `position:absolute; inset:0` 에 `object-position: 50% 10%`를 주어 머리 위 여백만 조금 지우고 얼굴·가슴 자수는 그대로 보이게 했다. `width/height` 속성도 1200×1680으로 고쳐 비율 예약(CLS)이 맞는다.
- **문구:** `lt-meta`의 “이미지는 병원의 진료 분위기를 담아 제작한 이미지입니다.”를 “사진은 굿모닝펫동물병원 장봉환 대표원장입니다.”로 바꿨다(실제 인물 사진이므로 생성 이미지 고지를 뺀다). `alt`도 프로필 사진 설명으로 교체.

## V(진료 신청) 칸 링크 연결 — 2026-12-06

- `03 — G-시리즈 A~Z` 26칸 중 **V 진료 신청** 칸만 `<a>`(새 탭) 로 바꿔 `https://t01051327575-bit.github.io/petmate-guide/gvn.html` 로 연결했다. 나머지 25칸은 그대로 보기 전용 `<li>`.
- 클릭 가능 표시: 칸 오른쪽 위 `↗`, hover/focus 시 배경 밝아짐 + 화살표 이동, `:active` 축소, 키보드 `:focus-visible` 테두리. 터치 기기(`@media (hover:none)`)에서는 화살표를 항상 보이게 했다.
- 하단 문구: “위 26칸은 병원 안에서 이렇게 쓰이고 있습니다 — V(진료 신청) 칸을 누르면 진료 신청 안내로 바로 이동합니다.” 안내 문구 안의 `V(진료 신청)` 도 같은 주소 링크.
- **연결 주소를 고른 근거(2026-12-06 실측):** 병원의 진료 신청 입구는 두 개인데 둘 다 지금 공개 링크로 쓰기 어려웠다. (1) 네이버 폼 `form.naver.com/response/yq-Imw5UCockjl2Piki1Cg` — 실제 접수·메일 감시가 도는 유일한 통로지만 **네이버 로그인 필수**이고 표지가 “26 얼리버드 예약 마감, 비예약 대기만 접수”라 홈페이지의 ‘진료 신청’과 정면으로 어긋난다. (2) 새 구글 폼 `1FAIpQLSeNPZIt…` — 로그인 불필요·9문항이지만 2026-11-29 테스트 3건뿐이고 **응답 감시가 아직 연결되지 않아** 제출해도 병원이 모른다. 그래서 지금은 보호자용 진료 신청 안내(GVN) 페이지로 보낸다. 폼을 공개 입구로 쓸 때는 감시 연결(또는 네이버 폼 표지 정정)이 먼저다.

## V 칸을 진료 신청 구글 폼 직행으로 교체 + 진심경영멘토 페이지 게시 — 2026-12-06 (밤)

사용자 승인("응 모두 진행해줘")에 따라 위 ‘GVN 안내 페이지’ 링크를 **구글 폼 직행**으로 바꾸고, 대표 소개 페이지를 함께 올렸다.

- **V 칸:** `https://docs.google.com/forms/d/e/1FAIpQLSeNPZIt6aPBGthw7cKAaVHEenQu8TTjJ2moXBPiYzPc4xH17w/viewform` (새 탭). 26칸 중 V만 링크, 나머지는 보기 전용. 하단 문구 “위 26칸은 병원 안에서 이렇게 쓰이고 있습니다 — V(진료 신청) 칸을 누르면 진료 신청서로 바로 이동합니다.”
- **폼 상태(2026-12-06 23:40 실측):** 로그인 없이 열리고, 제목 ‘굿모닝펫 진료 신청’, 필수 3문항(보호자 성함·연락처·아이 이름) 포함. 응답 시트 감시는 별도 작업(`🏥 진료 신청 구글 폼 시트 감시`)이 등록 준비 중 — **등록 전까지는 제출해도 자동 알림이 없다.**
- **mentor.html:** `work/jinsim-mentor-hub/index.html` 초안을 배포본으로 옮겨 게시. 아이해듀 `1~5기` → **`1~6기`**(본문·표·카드·meta description), FAQ 화면 문장과 FAQPage 스키마 문장 6/6 글자 단위 일치. `og:url`·`canonical`·`og:image`·`twitter:image`를 절대 주소로 채웠다.
- **참관 신청 버튼:** 히어로 ‘무료 참관 신청’, 05 나눔 CTA 밴드 ‘무료 참관 신청하기 →’, 푸터 ‘참관 신청(GEN)’ — 모두 `https://t01051327575-bit.github.io/petmate-guide/gen.html`(새 탭). 무료 원칙 문구 유지.
- **OG 이미지:** `assets/img/og-mentor.png` 1200×630(PNG, 75KB). 크림·딥그린·골드 카드, 하단 띠에 `굿모닝펫동물병원 유희진 진심경영멘토`. 생성 스크립트 `work/mentor_deploy/make_og_mentor.py`.
- **홈 ↔ 멘토 연결:** 홈 G-시리즈 26칸 아래 “이 26칸과 운영 방식을 만든 사람 — 유희진 진심경영멘토 소개 →”, 푸터 ‘진심경영멘토 소개’. 멘토 페이지 헤더 브랜드는 `./`(홈)로.
- **라이브 검수(2026-12-06 23:45):** index·mentor 모두 HTTP 200, 1440·390 가로 스크롤 0, 콘솔 에러 0, V 클릭 → 구글 폼 새 탭, 참관 버튼 → GEN 새 탭, OG 이미지 1200×630 확인. main·gh-pages 동일 커밋.

## preview-v2: 진료 신청 링크 → GVN, 연말 예약 마감·감사 인사 — 2026-12-07

- **진료 신청 6곳 전부 GVN으로 교체:** 헤더 CTA·히어로 CTA·다섯 칸(GVN)·26칸 V칸·보호자용 커뮤니티 카드·문의 섹션 버튼의 `docs.google.com/forms/1FAIpQLSeNPZIt…` 링크를 `https://t01051327575-bit.github.io/petmate-guide/gvn.html`(새 탭)로 바꿨다. 문구도 ‘진료 신청 안내(GVN) 페이지가 새 창에서 열립니다’, 버튼 ‘진료 신청 안내(GVN) →’로 맞췄다. 구글 폼 링크는 preview-v2.html에 0건.
- **연말 인사 배너(섹션 #letter):** 오시는 길과 문의 사이에 ‘보호자님께 드리는 글’ 카드 추가 — 네이버 진료 신청 폼(`naver.me/5NM19PEH` → `form.naver.com/response/yq-Imw5UCockjl2Piki1Cg`) 표지 편지를 바탕으로 2026년 예약 마감·비예약 대기 접수·감사 인사·최상/최선의 진료 원칙·응급(해마루 031-781-2992)·당일 접수 안내를 담았다. 서명 ‘장봉환 대표원장 · 유희진 경영부원장 올림’.
- **히어로 안내문:** CTA 아래 “2026년 진료·검진 예약은 마감되었습니다 · 비예약 당일 접수와 내년 일정 문의는 카카오톡 goodpet”.
- **검수(2026-12-07 13:34, 1440·390):** 가로 스크롤 0, 콘솔 에러 0, 진료 신청 링크 6/6 `petmate-guide/gvn.html`, 구글 폼 링크 0. main·gh-pages 동일 커밋(`bfde9d7`).

## preview-v2: 병원 철학·루이첸 방문 사진·소개 영상 카드·히어로 배경 영상 — 2026-12-07

- **병원 철학 문단 (#about):** index.html `01 — 병원 소개`의 두 문단(2003년 분당에서 첫 진료… 23년입니다 / 수술은 원칙과 기본에 충실합니다…)을 `sec-lede` 아래 `.phil` 블록(왼쪽 2px 규칙선)으로 옮겼다. 「내 아이라면, 나라면.」 제목과 첫 문장은 preview-v2에 이미 있어 그대로 두고 아래에 붙였다.
- **중국 루이첸 방문 사진:** `assets/img/hospital-front.jpg`(1200×709, index.html과 같은 파일)를 소개 섹션 마지막에 폭 전체 `figure.visit-photo`로 넣었다. `height:auto`로 원본 비율 유지(실측 1176×695 = 1.693, 원본 1200/709 = 1.693 — 왜곡 0). 캡션 `2026년 9월, 중국 루이첸 동물병원 수의사 35명이 병원을 찾았습니다.`
- **소개 영상 다크 카드:** index.html의 `video-block`을 preview-v2 팔레트로 옮겨 `.video-card`(다크 #26211D, radius 26px)로 추가. 왼쪽 300px 9:16 영상(controls·preload=none·poster `video-poster.jpg`), 오른쪽 「병원 소개 영상 · 29초」·「숫자는 자랑이 아니라 경험의 깊이입니다.」·설명·숫자 3개. 숫자는 히어로 다크 바와 통일 — **23년 한 자리(2003년 개원) / 21,425건 원장님이 직접 집도한 수술 / 19,617건 원내에서 직접 한 건강검진**.
- **히어로 배경 영상:** `.hero-media`에 `hospital-intro.mp4`를 `autoplay muted loop playsinline preload=metadata poster=hero.jpg`로 깔고, 정지 이미지 `hero.jpg`를 그 아래 fallback으로 남겼다. 가독성 때문에 `filter: blur(2.6px) saturate(.92) brightness(.9)` + 추가 어두운 오버레이(`.hero-video-veil`)를 얹어 ‘은은한 배경’으로만 보이게 했다(모바일 blur 1.8px).
  - 원본 29초에는 10.5~16.5초 암전 장면과 25.5~29초 엔드 카드가 있어, **0.4~5.6초(따뜻한 첫 장면)만 반복**하도록 `timeupdate`에서 currentTime을 되돌린다. 전체 영상은 다크 카드에서 소리 켜고 볼 수 있다.
  - `prefers-reduced-motion` 또는 `navigator.connection.saveData`면 재생하지 않고 정지 이미지(hero.jpg)를 보여 준다. 히어로가 화면 밖으로 나가면 일시정지하고, 돌아오면 다시 재생.
- **검수(2026-12-07 14:0x, 1280·390):** 라이브 preview-v2.html md5 로컬과 일치, 가로 스크롤 0, 콘솔 에러 0, 4xx/5xx 0, 히어로 영상 `readyState 4 · paused false · 720×1280`(반복 재생 확인: 5.6초→0.4초 리셋), reduced-motion에서 paused·정지 이미지. main·gh-pages 동일 커밋(`414adb6`).

## preview-v2: 첫 화면 2단 분할 — 좌측 키메시지 · 우측 장봉환 대표원장 실사 카드 — 2026-12-07

사용자가 3안 중 **2안(첫 화면 2단 분할)**을 골라 반영했다. `preview-v2.html`만 수정했고 `index.html` 정식 메인은 건드리지 않았다.

- **2단 분할:** 히어로를 `.hero-split` 그리드로 바꿨다. 901px 이상은 좌측 키메시지(아이브로·제목·서브·진료 신청/진료 안내 CTA·실시간 상태 배지·연말 마감 안내)와 우측 원장님 실사 카드(최대 460px, radius 26px)의 좌/우 2단. 900px 이하(태블릿·390 모바일)는 상/하 스택으로, **사진을 먼저** 보여 주고 그 아래 키메시지가 이어진다.
- **원장님 사진:** `assets/img/lifelong-doctor.jpg`(1200×1680)에서 머리·상반신이 크게 보이도록 4:5로 잘라 `assets/img/hero-doctor.jpg`(940×1175, 79KB)와 `hero-doctor-640.jpg`(640×800, 37KB)를 새로 만들었다. 원본 파일과 소개 섹션의 사진은 그대로. 카드에는 `object-fit:cover; object-position:center 25%`로 얼굴이 잘리지 않게 했고, 하단에 `장봉환 대표원장 / 23년 한결같은 평생 주치의` 캡션과 그라데이션 스크림을 얹었다.
- **실시간 배지:** 우측 하단 absolute 배지 → 좌측 키메시지 안 인라인 칩(CTA 아래)으로 이동. `#statusPill`·`#statusDot`·`#statusText` ID와 점심·수술·운영 판정 로직은 손대지 않았다.
- **높이 맞춤:** 카드 높이를 `calc(100svh - --sbh - --bar-h - 146px)`로 잡아 다크 숫자 바와 첫 화면 안에서 함께 들어오게 했다. 1440×900 = 히어로 861 + 바 208, 바 하단이 정확히 900(뷰포트 바닥). 1366×768·1280×720·1024×768도 히어로가 뷰포트 안에 정확히 들어온다(각 729·681·729 = innerHeight - 공지 39). 1920×1080은 카드가 560px 상한.
- **보존 확인:** 다크 숫자 바 카운트업·타임라인, 시간표 목요일 물품구매 분리, 실시간 배지, GVN 링크 6곳, `#letter` 감사 인사, 「내 아이라면, 나라면.」, 29초 소개 영상 카드, 루이첸 35명 방문 사진, 오픈 수술실 3장, 줄기세포·FMT 섹션 모두 그대로(전체 페이지 스크롤 검수).
- **라이브 검수(2026-12-07 14:55, 1440×900·390×844):** 라이브 `preview-v2.html` md5 = 로컬 `4bedf758b7c2ef218bcbeed922810e7a`, `hero-doctor.jpg` HTTP 200(80,578B). 가로 스크롤 0(1440/390), 깨진 이미지 0(전체 스크롤 후 포함), 콘솔 에러 0, 4xx/5xx 0, 배지 `현재 오후 2:54 · 수술 중`(is-open), 히어로 배경 영상 `readyState 4 · paused false`, 진료 신청 GVN 링크 6/6. main·gh-pages 동일 커밋(`62c1b1a`). 스크린샷 `downloads/pv2_hero2_pc.png`·`downloads/pv2_hero2_mobile.png`.

## preview-v2 02섹션: 보호자 관점으로 개편 — '한 아이를, 끝까지 한 사람이' — 2026-12-07

사용자 지시 **"보호자들엔 사람 셋이라는 것보다 한 사람이 직접 끝까지 케어한다는게 더 중요할것 같아"** 에 따라 02섹션을 인원 자랑 → 보호자 관점의 케어 메시지로 바꿨다. `preview-v2.html`만 수정(`index.html`·`mentor.html` 무변경).

- **아이브로:** `02 — 작은 팀, 빈틈없는 하루` → `02 — 평생 주치의, 빈틈없는 케어`
- **큰 제목:** `사람은 셋, 일은 그물망으로.` → `한 아이를, 끝까지 한 사람이.`
- **본문:** `원장 1명, 근무자 2명…` 인원 설명 → "처음 진료부터 검사·수술, 퇴원 후 경과 확인까지 장봉환 대표원장이 직접 봅니다. 그 진료가 중간에 끊기지 않도록, 진료검사·원무 전담 팀과 26가지 전산 기록이 앞뒤를 빈틈없이 이어 줍니다."
- **카드 3장 → 2장** (`.team-grid--two`, 901px 이상 2열 591+591px, 900px 이하 1열):
  1. `평생 주치의 직접 케어` — 내원 전 기록 확인부터 진료·수술·퇴원 후 경과까지 주치의가 바뀌지 않고 끝까지 직접 봅니다.
  2. `빈틈없이 이어지는 케어 시스템` — 진료검사·원무 전담 팀과 26가지 디지털 기록이 원장님 진료를 앞뒤로 받쳐, 작은 변화도 놓치지 않고 이어 갑니다.
  - 기존 `2.5일 진료` 카드는 뺐다. 진료일 안내는 히어로 배지·진료 안내(03) 섹션에서 그대로 나온다(중복 제거).
- **유지:** `한 번의 방문을 오래 이어 주는 다섯 칸`(GVN·GHN·GCN·GTN·GSN), G-시리즈 A~Z 26칸 그물망, V칸 GVN 링크, 멘토 소개 링크 — 손대지 않았다. `mentor.html`(전문가용)도 그대로.
- **라이브 검수(2026-12-07 15:5x, 1440×1500 · 390×2700):** 라이브 `preview-v2.html?v=9` md5 로컬과 일치(`f143d6bdccf5af0ccaf657c0a258a801`), 가로 스크롤 0(1440·390), 깨진 이미지 0(라이트박스 빈 `#lbImg` 제외), 콘솔 에러·경고 0, 리소스 12건 전부 200/206, 카드 2장·다섯 칸 5개·26칸 26개 확인. main·gh-pages 동일 커밋(`e70c6a5`). 스크린샷 `downloads/pv2_sec02_pc.png`·`downloads/pv2_sec02_mobile.png`(섹션 캡처용으로 고정 헤더·하단 퀵바만 숨김), 전체 페이지 `downloads/pv2_full_pc.png`.

## preview-v2: 줄기세포 팩트 박스 · 증상 카드 센터 분리 · 비예약 대기 안내 · 전화 제거 / mentor: 참관 명단 — 2026-12-07 (오후)

사용자 요청 4건을 이어서 반영했다. `mentor.html`은 참관 명단 건만 손댔고(전화 제거 포함), 나머지는 모두 `preview-v2.html`.

### 1) 줄기세포 섹션 다크 팩트 박스 (`#stem`)
- FMT 섹션의 `숫자로 보는 굿모닝펫`(`.fmt-facts`)과 같은 톤으로 `aside.fmt-facts.stem-facts`를 제목 바로 아래에 추가(4열 → 모바일 2열).
- 수치(사용자 전산 집계): **268건** 누적 줄기세포·엑소좀 처치(튼튼프로그램·튼튼수액·튼튼주사 포함) / **105마리** / **43.8%(46마리)** 2회 이상 반복·경과 / **23년**. 요약 "105마리 중 46마리(43.8%)는 첫 처치 뒤에도 같은 원장님과 경과를 보며 2회 이상 이어 갔습니다." / 기준일 "2024.12~2026.11 원내 전산 기록 · 고유 방문일 225회 · 최근 한 달(11/2~12/3) 튼튼수액·튼튼주사 영수증 9건 별도 확인".
- 첫 캡션이 3줄로 늘어 구분선에 겹쳐, "튼튼프로그램·수액·주사 포함"으로 줄이고 방문일 수치는 기준일 줄로 옮겼다(겹침 0 실측).

### 2) `#symptom` 카드 → 센터 명칭 (6 → 7장)
- `건강검진·초음파` → **뚜아검진센터**, `수술·치과` → **수술센터**(#about) + **치과정밀케어센터**(스케일링·불소·치주염, 링크는 상담 `#contact` — 페이지에 치과 상세 섹션이 없음).
- 3열 그리드에 7장이 되어 마지막 `처음 내원`은 3열 전체 폭 가로 카드(`.symptom-card--wide`, 900px 이하 2열·390 1열 반응형).

### 3) 진료 안내에 `비예약 대기 안내` 박스
- `#care` 제목 아래 `aside.nonres`. 강조 배너 2줄: **대기 최소 1시간 이상** / **당일 예약·대기 상황에 따라 조기 마감**(방문 전 카톡 goodpet 확인). 4항목: 대상·운영일 / 진료 순서(① 응급 ② 확정 예약 ③ 비예약 대기, 08:30–11:00 선착순) / 빠른 접수 팁 / 응급(서현 해마루이차진료동물병원 24시간 031-781-2992).
- 중복되던 `당일 접수(비대기)`·`진료 순서` 노트 카드는 박스로 통합해 삭제.

### 4) 병원 대표 전화 제거 + 네이버 지도
- `031-715-7119`·`tel:` 링크를 preview-v2 전체에서 0건으로 정리(헤더 CTA → `카카오톡 문의`, 비예약 배너, `병원 정보 한눈에`, 문의 섹션 phone-card는 `운영·참관·협업 문의 010-5132-7575`로, 푸터, 퀵바는 카톡 버튼 하나, JSON-LD `telephone`은 010-5132-7575로 교체·`진료 중 전화` 카드 삭제). **응급 협력 031-781-2992는 유지(4곳)**.
- `카카오맵` 2곳 → **네이버 지도**: <https://map.naver.com/p/entry/place/11570703>(플레이스 11570703, 실측 열림). JSON-LD `hasMap`·`sameAs`도 같은 주소.
- `mentor.html` 푸터·JSON-LD의 031-715-7119도 제거(카톡 GoodPet·네이버 톡톡 표기).

### 5) mentor.html 참관 명단
- `함께 쓰고 있는 병원`의 익명 카드 4개 삭제 → 한 줄 설명으로 대체.
- `참관 다녀간 곳`에 `downloads/굿모닝펫_참관자_42명.vcf`의 42명 중 **12/15 참관 예정 3명(바오밥) 제외 39명**을 `병원·성함 가운데 글자 ●` 칩으로 나열(`ul.obs-list`, 12.5px). 학교는 경북대·충남대·건국대 그대로, 병원명은 첫 글자만 남기고 둘째 글자 마스킹.

### 라이브 검수 (2026-12-07 16:3x, 1440·390)
- 라이브 md5 = 로컬 : `preview-v2.html` `67718f5c210ba57b533e6b84dd8014ba`, `mentor.html` `0d61dc7cea742389c2f70b2a82663c08`.
- 가로 스크롤 0(전 폭), 콘솔 에러·경고 0, `031-715-7119`·`tel:` 0건, 카카오맵 링크 0건, 네이버 지도 링크 2건, 031-781-2992 4건 유지, 참관 칩 39개. 깨진 이미지 0(라이트박스 빈 `#lbImg` 제외).
- 스크린샷: `downloads/pv2_sec02_pc.png`·`pv2_sec02_mobile.png`(02섹션), `pv2_stem_pc.png`·`pv2_stem_mobile.png`, `pv2_sym_pc.png`·`pv2_sym_mobile.png`, `pv2_nonres_pc.png`·`pv2_nonres_mobile.png`, `pv2_contact_pc.png`, `pv2_observers_pc.png`·`pv2_observers_mobile.png`. 섹션 캡처용으로 고정 헤더·하단 퀵바만 숨겼다.

## 외부 방문·거래처·미팅 안내 페이지 (visit.html) — 2026-12-07 (16:5x)

사용자 요청: "외부에서 오시는 분들을 위한 안내도 하나 필요해. 업체분이나 거래처 사장님이나 미팅을 위한 분들이나."

- 페이지: <https://t01051327575-bit.github.io/goodmorningpet-home/visit.html> (단축 <https://is.gd/gmpvisit>)
- 성격: 보호자용 `index.html`·`preview-v2.html`과 분리된 **외부 방문자 전용** 한 장 안내. `preview-v2.html`은 손대지 않고 새 파일만 추가했다.
- 구성: 히어로(외부 방문·미팅 안내 + 4칸 요약: 방문 가능/주차/가까운 역/도착 전 연락) → 01 주소(네이버 지도 · 티맵 · 주소 복사) → 02 주차 STEP 3(인터폰 멘트 · 상가 주차장 · 원무과 인증 3시간 무료) → 03 오시는 길(미금역 7·8번 출구 도보 10분 / SRT 수서역 25분+도보 10분 / 판교·금곡IC 5~10분) → 04 방문·미팅 시간(월–목 09:00–17:00, 목요일 여유, 금·토·일·공휴일 휴무) + 도착 전 연락(010-5132-7575 · 카톡 goodpet) → 05 카톡 400자 복사 박스.
- 카톡 문구: 297자, 앞뒤 따옴표 없이, 문단 사이 빈 줄. 끝줄 링크는 이 페이지로 가는 `https://is.gd/gmpvisit`.
- 디자인: `vet-apply.html`과 같은 아이보리·네이비·민트 토큰에 GMP Serif 제목. 자체 CSS(외부 의존 없음). 복사 버튼은 Clipboard API + `execCommand` 폴백, 토스트로 결과 표시.
- `031-715-7119`·`카카오맵` 링크 0건. 지도는 네이버 플레이스 11570703, 내비는 사용자가 준 티맵 공유 링크(`surl.tmap.co.kr/850df45b`).

### 라이브 검수 (2026-12-07, 1440·390)
- 라이브 md5 = 로컬. 가로 스크롤 0(320·360·390·414·600·768·900·1024·1280·1440·1920). 콘솔 에러·실패 요청 0.
- 버튼 실측: 네이버 지도 → `map.naver.com/p/entry/place/11570703`(굿모닝펫동물병원 플레이스 열림) / 티맵 → `poi.tmobiweb.com` 장소 공유 페이지(같은 주소) / 전화 → `tel:01051327575` / 카톡 ID·주소·안내문 복사 모두 클립보드 297자 확인.
- 스크린샷: `downloads/visit_pc.png`(full), `downloads/visit_mobile.png`(full), `downloads/visit_mobile_top.png`.
- 남은 것: 티맵 공유 페이지에는 2020년에 만들어진 장소 정보라 **031-715-7119가 버튼으로 남아 있다**(우리 페이지 HTML에는 0건). 티맵 지도 정보 자체를 고치지 않는 한 없애기 어렵다.
## preview-v2 v11: 상단 공지 바 · PC 풀스크린 히어로 · 배경 영상 선명도 · 첫 화면 선명도 — 2026-12-07 17:2x

사용자 지시 4건(모바일 사진 "골라 보세요 글씨가 흐려짐" → PC 사진 "뒤에가 안보여" → 장튼튼 비교 "사이즈 다시 확인" → 상단 공지 바)을 `preview-v2.html` 한 파일에 반영했다.

### 1) 상단 공지 바 (`.notice`) — 헤더 위 고정 띠
- 기존 `.notice`는 문서 맨 위 정적 띠라 고정 헤더에 가려 화면에서 보이지 않았다. `position:fixed;top:0;z-index:120`으로 올리고 헤더를 `top:var(--sbh)`, `body`에 `padding-top:var(--sbh)`를 줘 겹침 0(실측 notice 35px/모바일 30px = header top).
- 12월 주요 소식 2건: `🏆 원장님 대상 수상 기념, 12월 내원하시는 분들께 감사 떡 증정`(→ `#letter`) / `📢 12월 22일(화)은 세미나 일정으로 휴진합니다`(→ `#care`).
- PC는 두 건을 가운데 정렬로 나란히(구분선 1px). 모바일은 30px 높이에 한 건씩 5초마다 크로스페이드(`.is-on`), 모바일용 짧은 문구(`.nt-short`)로 교체해 줄바꿈 없이 한 줄. `prefers-reduced-motion`이면 `.is-static`으로 두 건을 10.5px 두 줄로 모두 보여 준다.
- `#letter` 감사 인사 첫 항목에 "원장님 대상 수상 기념 12월 내원하시는 보호자님께 감사 떡을 드립니다.(2026 대한민국 반려동물 문화대상 교육 부문 대상 · 뉴스1 대표이사상)"를 추가해 공지 클릭 지점과 내용을 맞췄다.
- `section[id]` scroll-margin-top에 `--sbh`를 더해 앵커 이동이 공지 바+헤더 아래(모바일 100px, PC 105px)에 정확히 안착. 모바일 메뉴(`.nav.is-open`)는 헤더가 backdrop-filter로 fixed 자식의 기준이 되므로 `top:var(--head-h)`만 유지(중복 계산 금지).

### 2) PC(≥960) 풀스크린 히어로 복원
- v10의 첫 화면 컴팩트 규칙(`.hero{min-height:0}` 등)을 `@media (max-width:959px)`로 가두고, PC는 `min-height:calc(100svh - var(--sbh))` + `.hero-bar{margin-top:auto}`로 **숫자 바가 화면 바닥에 딱 붙게** 복원(1440×900 실측: hero 35→900, bar 709→900, `#symptom`은 900부터 = 스크롤해야 나옴).
- 제목 `clamp(44px,4.7vw,66px)`, 히어로 inner 여백 head-h+26/22, 키메시지 칩(PC에 스타일이 없어 맨글자로 보이던 것) 기본 스타일을 공통 규칙으로 승격.

### 3) 배경 영상 — 어둡게 덮지 않고 환하게
- `.hero-video`: `blur(2.6px) brightness(.9)` 제거 → `saturate(1.05) contrast(1.02) brightness(1.05)`, `transform:scale(1.02)`.
- `.hero-video-veil`: 0.78 방사형 + 0.55 세로 그라데이션 → 위 0.34/중앙 0.02~0.08/아래 0.24의 얇은 가장자리만. `.hero-veil`: 좌측 0.34→0(52%) 소프트 스크림 + 0.14 비네트.
- 가독성은 전체 막 대신 글자 그림자로: `.hero-title/sub/note/eyebrow-keys`에 `text-shadow` 2겹, 칩·eyebrow·아웃라인 버튼은 반투명 알약 배경.
- 재생: `<video autoplay muted loop playsinline webkit-playsinline preload="auto">` + `heroVideo.muted=true` 확정, `loadedmetadata/loadeddata/canplay/canplaythrough`·`load`·`DOMContentLoaded`·`visibilitychange`·`pageshow`·첫 터치/포인터에서 `play().catch()=>{}` 재시도(카톡 인앱·절전 대응).
- 모바일은 9:16 영상이 화면을 거의 다 채워 영상 자체 자막("SINCE 2003 · 23년차 / 분당 굿모닝펫동물병원…")이 히어로 글자와 겹쳤다. `transform:scale(1.85);transform-origin:50% 16%`로 인물·아이 장면만 잡아 자막대를 화면 밖으로 보냈다(1.0/3.0/5.2초 프레임 확인).

### 4) 첫 화면 하단 `#symptom` 선명도·여백
- `#symptom .sec-head`·`.symptom-grid`의 `.reveal`(opacity 0 → 0.7s 페이드)을 제거해 첫 화면에서 100% 불투명으로 즉시 표시. 나머지 섹션 reveal은 `threshold 0.01 + rootMargin -6%`로 완화(빠른 스크롤에서도 놓치지 않게).
- 모바일: `#symptom` padding-top 44→18px, head margin 34→12px, 모바일에서는 `.sec-lede` 숨김, kicker 13.5px/700/`--brown-2`로 진하게. 히어로 여백·숫자 바 패딩도 조금 줄여 **390×844에서 첫 증상 카드 상단이 68px 걸쳐 보인다**(776px에서 시작). 780px 높이 화면은 `@media (max-height:800px)`에서 히어로 부제를 접어 67px 확보.

## preview-v2 v11 추가: 대표 센터 내비 · 오픈 수술실 영상 · 원장님 카드 비율 — 2026-12-07 17:3x

### 1) 상단 내비게이션에 대표 센터 4곳
- `병원 소개 · **튼튼줄기** · **치과정밀** · **뚜아검진** · **오픈수술센터** · 진료 안내 · 커뮤니티` 7개로 교체(간격 34→24px, 센터 4곳은 `--brown-2` 굵게).
- 링크: 튼튼줄기 `#stem` / 치과정밀 `#dental` / 뚜아검진 `#care3`(진료·검진 설명 블록) / 오픈수술센터 `#surgery`(수술실 영상 figure에 새 id).
- `scroll-margin-top` 규칙을 `section[id],main[id],div[id],figure[id]`로 넓혀 `#care3`·`#surgery`도 공지 바+헤더 아래(PC 105px·모바일 100px)에 정확히 안착 — 네 곳 모두 실측 확인.
- 모바일 햄버거 메뉴는 같은 `#nav`를 쓰므로 자동 반영. 헤더 폭 1080~1440에서 넘침 없음(실측 `navRight` 951 < 1380).

### 2) 오픈 수술실 — 사진 → 실제 영상(`assets/video/open-surgery.mp4`)
- `surgery/outside.jpg` → `inside-wide.jpg` → `close.jpg` → `open-surgery-room.jpg` 4장을 ffmpeg `zoompan`(켄번즈) + `xfade`(0.8초 크로스페이드)로 16:9 · 1280×720 · 25fps · 13.6초 · H.264(CRF 26, 1.6MB, `+faststart`, 무음).
- 페이지: 정지 사진 figure를 `#surgery` 영상 figure로 교체. `<video autoplay muted loop playsinline webkit-playsinline controls preload="metadata" poster="open-surgery-room.jpg">`, 배지 `실제 수술실 · 영상`. 캡션에 "13초 · 무음 반복 재생" 명시.
- 재생: 화면에 25% 이상 보일 때 재생, 벗어나면 정지(IntersectionObserver) — 히어로 영상과 동시 재생으로 인한 부담 완화. 모바일 실측 `readyState 4 · playing`, 렌더 359×202(16:9).

### 3) 원장님 카드가 잘리지 않게
- 원본 `hero-doctor.jpg`가 940×1175 = **4:5**. PC는 `object-position:center 25%→6%`로 머리 위 여백 확보(1440×900 카드 460×523에서 위 잘림 0).
- 모바일은 배너 크롭이 아니라 **원본 비율 4:5 카드**(`width:min(150px,42%);aspect-ratio:4/5;justify-self:end`)로 바꿔 머리 위 여백과 상반신이 모두 보이게 했다(390×844 카드 150×188, 잘림 0). 이름표는 카드 하단 그라데이션 위로.
- 그만큼 첫 화면이 길어져, 모바일 히어로 위 여백(12→6px)과 `#symptom` 위 여백(18→14px)을 줄여 **390×844에서 증상 카드 상단 26px 노출** 유지.

### 4) 노트북(높이 880px 이하) 히어로
- PC 풀스크린 규칙 때문에 1366×768·1280×800에서 숫자 바가 화면 밖으로 밀리던 문제 수정: `@media (min-width:960px) and (max-height:879px)`에서 제목·여백·카드 높이를 압축. 1024×768·1280×720·1366×768·1536×864·1440×900·1920×1080 모두 `heroBottom = 뷰포트` (넘침 0) 실측.

### 라이브 검수 (2026-12-07 17:4x)

### 라이브 검수 (2026-12-07 17:2x, 1440×900 · 390×844)
- 라이브 md5 = 로컬 `preview-v2.html` `f8a6158280e80098824a8635d4756869`. main·gh-pages 동일 커밋.
- PC: 공지 바 35px·헤더 top 35 / hero 35→900(화면 꽉 참) / 숫자 바 709→900(바닥에 붙음) / `#symptom` 900부터(아래로 스크롤해야 나옴).
- 모바일: 공지 바 30px·헤더 top 30 / hero 30→643 / 바 543→643 / `#symptom` 643 / 증상 카드 776에서 시작 → 390×844에서 카드 상단 68px 노출. 360×740은 제목까지 보이고 카드 4px, 390×670은 제목까지.
- 배경 영상: `paused=false readyState=4`(PC·모바일), 3초 사이 currentTime 1.76→4.77초로 실제 재생 확인. 필터 `saturate(1.05) contrast(1.02) brightness(1.05)`(모바일 brightness 1.03), opacity 1.
- `#symptom` sec-head·grid opacity 1 즉시 표시, 가로 스크롤 0, 콘솔 에러 0, 실패 요청 0.
- 공지 클릭: `#letter` 착지 105px(공지+헤더 아래), 모바일 공지 2건 5초 크로스페이드 실측(`[1,0]→[0,1]`).
- 스크린샷: `downloads/pv2_v11_pc.png`(1440×900), `downloads/pv2_v11_mobile.png`(390×844).

## preview-v2 v12: 뚜아검진센터(#care3) 신설 · 치과 후 약·가정 관리 카드 · 원장님 사진 상단 여백 — 2026-12-07 17:5x

사용자 지적(`[#123981]`) "상단 메뉴 뚜아검진을 클릭하면 `?v=11#care3`로 이동하는데 `01 — 병원 소개` 자리로 가고 뚜아검진 내용이 안 나온다"의 원인은 `id="care3"`가 `#about` 안 원장님 카피(`div.doctor-copy`)에 잘못 붙어 있던 것이었다.

### 1) 뚜아검진센터 섹션 신설 (`#care3`)
- `#dental`(치과정밀케어센터) 다음, `#care`(진료 안내) 앞에 `sec` 섹션 추가 — 제목 `한 번의 방문으로 몸속까지, 굿모닝펫 No.1 뚜아검진`, 소제목 `대표 검진 · 뚜아검진센터`.
- 내용: ① 대학병원급 원내 자체 검사(혈액검사 45종·방사선·초음파·소변·대변을 외부 의뢰 없이 원내에서, 장봉환 대표원장 직접 판독) ② 연령·증상 맞춤 세분화(5세 이상 성인병 감별 — 심장·당뇨·호르몬, 치과·비강·심장·비뇨기·소화기·알레르기·VDI·장내미생물·항체가) ③ 결과보고서 PDF·카톡 소견·처방제 원내 픽업/택배 후속 케어.
- 구성: `dental-flow` 5단계(문진·신체검사 → 혈액검사 45종 → 방사선·초음파 → 소변·대변 → 원장님 판독) + `dental-card` 3장 + `fmt-facts` 팩트 박스(19,617건 / 218건·203마리 / 45종 / 1년) + 안내 링크 2개(`http://good.pet-mate.net/hc2/` 뚜아검진 상세, `http://good.pet-mate.net/hc/` 전체 건강검진 가이드, 새 창) + `care3-note` 안내.
- `#symptom`의 `뚜아검진센터` 카드와 상단 내비 `뚜아검진` 모두 `#care3` — 이제 이 섹션으로 착지.
- **착지 위치:** `#care3{scroll-margin-top:calc(var(--sbh) + var(--head-h) - 67px)}`(모바일 `-49px`)로 섹션 상단 여백 104px을 미리 당겨, 클릭 직후 소제목이 헤더 바로 아래(PC 38px·모바일 24px)에 온다. `01 — 병원 소개`의 `div.doctor-copy`에 붙어 있던 `id="care3"`는 제거.

### 2) 원장님 사진(`lifelong-doctor.jpg`) 상단 여백
- `#about`의 원장님 카드는 크롭이 없어(원본 5:7 그대로) `object-position`만으로는 여백이 늘지 않는다. `object-position:center top` + 카드 상단에 사진 배경색과 같은 18px 띠(`.doctor-photo{background:#8A817C;padding-top:18px}`)를 두어 머리 위 여백을 44→62px로 넓혔다(이음새 없음 확인).

### 3) `#dental` 치과 처치·수술 후 약·가정 관리 카드
- `그림으로 보는 치과 안내`(dental-links) 아래, `안내.`(dental-note) 위에 `.dental-meds` 카드 — 3줄 요약 + `수술 후 상세 안내문 보기 →`(`https://m.pet-mate.net/g8uofgk7`, 새 창).
- ① 복용 약: 진통소염제 식후 30분 · [조제약] 오랄리스(구강 관리)·밸런스(면역·장 회복)는 안내대로 ② 치아 관리: 덴탈벡스 매일 · 인터페론 3일 1회(실온) · 덴탈필름 1주 뒤부터 3일분 ③ 마취 후: 눈 젖음(액상 겔)·1~2일 침·켁켁거림·수액 후 소변 변화는 자연스러운 회복 과정.

### 검수 (로컬 file:// · 1440×900 / 1280×800 / 390×844)
- 내비 `뚜아검진` 클릭 → `#care3` 착지: PC 소제목 top 137(헤더 bottom 99)·제목 top 172, 모바일 118(94). 증상 카드 `뚜아검진센터` 클릭도 동일(137).
- 가로 스크롤 0(전 해상도), 중복 id 0, 끊긴 앵커 0, 콘솔 에러 0(폰트 CORS는 `file://` 한정).
- `.dental-meds` PC 1200×297 · 모바일 1열(라벨 88px + 본문) 가로 넘침 0.

## 정식 메인 교체: preview-v2 v12 → index.html — 2026-12-07 18:2x

사용자 지시(`[#124168]`) "정식 홈페이지(`index.html`)를 v12 시안(`preview-v2.html`)으로 교체·배포" + 같은 시각 추가 문구 "아이들 스트레스 없게 안전하게 신속하게 검사한다" 반영.

### 1) 백업
- 기존 메인 `index.html`(49,791B, md5 `f74be578fd9c7e29f6ef8402acbf2324`)을 **`index-legacy.html`** 로 보존. 저장소에 기존 백업 파일이 없어 새로 만들었고, 덮어쓴 파일은 없음.

### 2) index.html = preview-v2 v12 내용
- `preview-v2.html`(v12, 2026-12-07 17:5x) 전문을 그대로 `index.html`로 옮기고, 아래 4곳만 정식 메인 기준으로 정리.
  - `robots` `noindex, nofollow` → `index, follow, max-image-preview:large` (이전 메인과 동일)
  - `og:url` `…/preview-v2.html` → `…/goodmorningpet-home/`
  - `canonical` `…/preview-v2.html` → `…/goodmorningpet-home/`
  - 상단 주석의 "프리뷰 페이지" 문구 → 정식 홈페이지·백업 안내로 교체
- 앵커는 그대로: `#top #main #stem #dental #care3 #care #surgery #fmt #about #letter #community #contact` — 12개 모두 대상 id 존재, 중복 id 0, 끊긴 앵커 0.
- `preview-v2.html`은 저장소에 그대로 남겨 두고, 같은 문구 변경만 동기화(내용은 index.html과 헤더 주석·메타 4곳 외 동일).

### 3) 뚜아검진센터(#care3) 문구
- 리드 문단(`#care3 .sec-lede`)에 **"아이들이 스트레스 받지 않도록, 안전하고 신속하게 검사합니다."** 문장을 원장님 판독 설명 뒤에 추가. 3장 카드·팩트 박스·안내 문구는 손대지 않음(같은 문장 중복 방지).

### 4) 추가 반영 (사용자 지시 `[#124198]`, 2026-12-07 18:3x)
- **#care3 리드 문구 보강:** "아이들이 스트레스 받지 않도록, 안전하고 신속하게 검사합니다." → **"25년 경력의 원장님 신의 손으로, 아이들이 스트레스 받지 않도록 안전하고 신속·정확하게 검사합니다."**
- **#dental 약·홈케어 카드(`.dental-meds`)에 30일 체크표 링크:** `수술 후 상세 안내문 보기 →` 옆에 **`📋 30일 복약·홈케어 체크표 열기 →`** (`https://t01051327575-bit.github.io/petmate-guide/care30.html`, 새 창) 추가. 지시받은 앵커에 사이트 기본 버튼 클래스(`btn btn-sm btn-ghost`)만 붙여 기존 버튼과 같은 모양으로 두었고, 두 버튼은 `.dm-btns`(flex·wrap, gap 10px)로 감싸 PC는 한 줄·모바일은 두 줄로 자연스럽게 접히게 했다.
- care30.html 라이브 확인: HTTP 200, 33,149B, `<title>30일 복약·홈케어 체크표 | 굿모닝펫 G-시리즈</title>`.
- 가로 스크롤 0(파일:// 1440·390), `.dental-meds` PC 1200×297 · 모바일 359×456, 버튼 겹침 0.

### 라이브 검수 (2026-12-07 18:1x, https://t01051327575-bit.github.io/goodmorningpet-home/)
- 커밋 `45d2903` (main = gh-pages 동일). 라이브 `index.html` md5 = 로컬 `590e5f6dac0cd33a979a42650fb06e5e`, HTTP 200.
- PC 1440×900 / 모바일 390×844(DPR2): 콘솔 에러 **0**, pageerror **0**, 4xx/5xx **0**, 가로 스크롤 **0**. 히어로 PC 35→900(화면 꽉 참)·모바일 30→689.
- 메타: `robots` = `index, follow, max-image-preview:large`, `canonical`·`og:url` = `https://t01051327575-bit.github.io/goodmorningpet-home/`.
- `#care3` 리드에 새 문장 라이브 확인(PC·모바일 동일). 내비 착지: 뚜아검진 112(헤더 99)·치과정밀 198·튼튼줄기 188 (모바일 176·189·193 / 헤더 94).
- `.dental-meds` `📋 30일 복약·홈케어 체크표 열기 →` → 새 창 `care30.html` 실제 열림(`<title>30일 복약·홈케어 체크표 · G-시리즈</title>`, 가로 스크롤 0).
- 단축 주소 `https://is.gd/xp82l7` → 301 → 정식 홈페이지, 새 문장·care30 링크 노출, 콘솔 에러 0.
- `index-legacy.html` 라이브 200(49,791B, md5 `f74be578fd9c7e29f6ef8402acbf2324` = 교체 전 index.html), `preview-v2.html` 라이브 md5 로컬 일치. mentor·class-apply·vet-apply·visit·og.jpg·sitemap·robots 모두 200.
- 스크린샷: `downloads/index_live_pc.png`(1440×900), `downloads/index_live_mobile.png`(390×844), `downloads/index_live_shortlink.png`, `downloads/index_live_care3.png`, `downloads/index_live_dmeds.png`.

## v13: PC 히어로 강아지 머리 잘림 수정 + 상단 메뉴 FMT·장 케어 복구 — 2026-12-07 18:4x

사용자 지시 두 건을 한 커밋(`e29254b`, main = gh-pages)으로 반영.

### 1) PC 히어로 배경 잘림 (`[#124294]`)
- 원인: 배경 영상 `hospital-intro.mp4`는 **세로 720×1280**인데 PC 히어로는 가로로 넓다(1440×865). `object-fit:cover`는 폭 기준으로 2배 확대되어 세로의 약 1/3(≈305px)만 창에 들어온다. `object-position:center 44%`에서는 그 창이 강아지 코에 걸려 눈·이마가 헤더(하단 99px)에 가려졌다.
- 수정: `@media (min-width:900px)`에서 영상 `object-position` **44% → 22%**, 정지 이미지 `hero-still` **30% → 50%**. 모바일(≤640)은 자체 `transform:scale(1.85)` 크롭을 쓰므로 영향 없음(변경 전후 동일).
- 검증(정지 프레임 고정 촬영): 1440×900·1280×800·1920×1080·1024×768에서 강아지 두 눈·이마·코가 헤더 아래에 들어옴. 영상 8개 장면(0.5~28s) 전수 프레임 대조로 22%가 장면별 얼굴이 가장 안정적(20% 이하=코가 스탯바에 걸림, 27% 이상=이마가 헤더에 걸림).

### 2) 상단 메뉴 `FMT·장 케어`(`#fmt`) 복구 (`[#124306]`)
- 7개로 줄면서 빠졌던 `#fmt` 링크를 `오픈수술센터` 뒤에 복구 → 8개(`병원 소개·튼튼줄기·치과정밀·뚜아검진·오픈수술센터·FMT·장 케어·진료 안내·커뮤니티`). 대표 센터와 같은 `nav-center` 굵기.
- 8개가 한 줄에 들어오도록 `.nav` gap `24px → clamp(13px,1.55vw,24px)`, `.nav a` font `14.5px → clamp(13.5px,1.02vw,14.5px)`.
- 측정: 1440=667×36(1줄), 1280=615, 1100=595, 1081=593 (가용 709) — 1024~1440 전 구간 줄바꿈 0.
- `@media (max-width:1080px)`가 내비를 햄버거로 바꾸므로, **1024~1080 구간에만** 내비를 다시 보이게 하는 미디어쿼리를 추가(`.nav{display:flex}`·`.menu-btn{display:none}`). 1024 실측 내비 587·양옆 여백 34px, 가로 스크롤 0. 1023 이하는 기존대로 햄버거(같은 8개).

### 3) 라이브 검수 (2026-12-07 18:3x, https://t01051327575-bit.github.io/goodmorningpet-home/)
- 라이브 `index.html` md5 `e0a0dd6f827a32dae412bb6b2898575e` = 로컬 일치(154,470B). HTTP 200.
- PC 1440×900: 내비 8개 1줄(667×36), `object-position` 50% 22% 적용, 콘솔 에러 0, 4xx/5xx 0.
- 앵커 착지(클릭): `#about`·`#stem`·`#dental`·`#surgery`·`#fmt`·`#care`·`#community` 전부 섹션 top 105(헤더 bottom 99), `#care3`는 설계값 32. 끊긴 앵커 0.
- 모바일 390×844(DPR2): 햄버거 8개 노출, `FMT·장 케어` 클릭 → `#fmt` 착지(top 100 / 헤더 94, kicker 172), 메뉴 자동 닫힘, 콘솔 에러 0.
- 스크린샷: `downloads/index_live_pc_v2.png`(1440×900, 강아지 얼굴 온전), `downloads/index_live_pc_v2_closeup.png`, `downloads/index_live_pc_nav_v2.png`, `downloads/index_live_mobile_menu_v2.png`, `downloads/index_live_mobile_fmt_landed.png`, `downloads/index_live_pc_fmt_landed.png`.
- 최종 빌드(1024~1080 내비 노출 추가, `3251ba1`) 라이브 `index.html` md5 `91b6aa55bf339190f11945d7e5a0a50c` = 로컬 일치. 라이브 재검수: 1024·1440 내비 8개 1줄, 768·390 햄버거 8개 → `FMT·장 케어` 클릭 시 `#fmt` 착지(100/105, 헤더 94/99), 콘솔 에러 0, 가로 스크롤 0.
- 스크린샷 추가: `downloads/index_live_pc_1024_v2.png`(1024×768).

## 세미나 휴진 공지 12/22·23 확대 + 히어로에 `뚜아검진` — 2026-12-08 21:2x

사용자 지시 두 건. `index.html`·`preview-v2.html` 동일하게 수정(정식 메인과 v2 시안은 헤더 주석·메타 4곳 외 동일 유지).

### 1) 상단 공지 바 — `12월 22일(화)은 세미나 일정으로 휴진합니다` → 22·23일 병기 (`7f1d010`)
- 새 문구: `12월 22일(화)·23일(수) 세미나 일정으로 휴진합니다` (→ `#care`).
- 모바일은 한 줄 nowrap이라 넘침을 막으려고 PC와 같은 `nt-full`/`nt-short` 구조를 이 항목에도 적용 — 모바일 문구 `12월 22(화)·23(수) 세미나로 휴진`.
- 실측(로컬): 1440(공지 2건 합 666px/1320)·1280·1024(973px)·900·768(739px/730 컨테이너, 넘침 0)·390·360 모두 가로 스크롤 0, 모바일 짧은 문구 잘림 0. 공지 바 높이 PC 35px / 모바일 30px(변화 없음).

### 2) 히어로 문구 — `분당 굿모닝펫동물병원 · 노령견·만성질환·FMT` → `분당 굿모닝펫동물병원 · 뚜아검진 · 노령견·만성질환·FMT` (`e056e49`)
- `hero-sub` 둘째 줄, 다른 페이지 동일 문구 없음(grep: index·preview-v2 2곳뿐).
- 실측: 1440 두 줄 그대로, 1024·768·430·390 한 줄 유지(390에서 줄바꿈 0), 360×780은 기존 규칙대로 `hero-sub` 숨김. 히어로 높이 증가 없음(390 히어로 bottom 689 / 뷰포트 844).

### 3) 라이브 검수 (2026-12-08 21:3x, https://t01051327575-bit.github.io/goodmorningpet-home/)
- main = gh-pages = `e056e49`. 라이브 md5 = 로컬: `index.html` `2abd0aaddb696276b261e12c712ab828`(154,820B), `preview-v2.html` `e9c04693293baca4d6cd7fa70e01dcdf`(154,913B). HTTP 200.
- 라이브 1440·1024·390: 공지 바 PC `12월 22일(화)·23일(수) 세미나 일정으로 휴진합니다` / 모바일 `12월 22(화)·23(수) 세미나로 휴진`, 히어로 `분당 굿모닝펫동물병원 · 뚜아검진 · 노령견·만성질환·FMT`, 가로 스크롤 0, 콘솔 에러 0, 4xx/5xx 0. 옛 문구 `22일(화)은` 잔존 0.
- 스크린샷: `downloads/live_pv2_1440_top.png`·`live_pv2_1024_top.png`·`live_pv2_390_top.png`, `live_idx_*` 동일 3종, 공지 바 확대 `live_pv2_1440_notice.png`·`live_pv2_390_notice.png`, 로컬 대조 `hero_pc1440.png`·`hero_tab768.png`·`hero_m390.png`.

## visit.html — 방문·미팅 시간 `월·화·수 오후`로 변경 + 비대기 진료 안내 추가 — 2026-12-09 13:3x

사용자 지시: `미팅 월화수 오후만 가능` → 추가 지시 `비대기 안내도 넣어야지. 비대기는 월화수 8시반-10시 사이 접수하고 대기하시는 것으로 최소 1시간 걸립니다.`

### 1) 방문·미팅 시간 (`93ac162`)
- `월–목 09:00–17:00` → `월·화·수 오후 13:00–17:00` (상단 요약 카드·04 섹션 제목·본문·요일표·안내 목록·카톡 문구·meta description·og:description 7곳).
- 04 섹션 제목 `목요일이 가장 여유롭습니다` → `미팅은 월·화·수 오후만 가능합니다`. 요일표: 월·화·수 `오후`(mint), 목 `불가`, 금·토·일 `휴무`. 옛 `목요일 여유` 항목 삭제.

### 2) 비대기 진료 안내 (`1c90cf9`)
- 05 섹션 신설 — 제목 `비대기 진료는 월·화·수 오전에 접수합니다`, 민트 박스(`.notice`)에 `월·화·수 오전 08:30–10:00 접수` + `접수 순서대로 대기, 진료까지 최소 1시간 이상`.
- 06 카톡으로 보내기 = 기존 05에서 번호만 이동. 카톡 문구에 `· 비대기 진료: 월·화·수 오전 08:30–10:00 접수 (대기 최소 1시간)` 추가 → **353자 / 400자**.

### 3) 모바일·문구 보정 (`79722b2`)
- `@media (max-width:760px)`에 `.notice` 패딩 16px·`.notice .big` 20px→17px 추가.
- 히어로 리드에 `비대기 진료 접수 시간` 추가.

### 4) 라이브 검수 (2026-12-09 13:33 KST)
- main = gh-pages = `79722b2`. 라이브 `visit.html` md5 `b6a9cd38cf4fbb5bf732a3d18c7cb105` = 로컬 일치, HTTP 200.
- 라이브 확인: 상단 카드 `월·화·수 오후 13:00–17:00 / 오전·목·금·토·일·공휴일 불가`, 04 요일표 월·화·수 `오후`·목 `불가`, 05 박스 `월·화·수 오전 08:30–10:00 접수`, 카톡 문구 `353자 / 400자`. 옛 문구 `월–목 09:00–17:00`·`목요일이 가장 여유` 잔존 0. 가로 스크롤 0, 콘솔 에러 0.
- 스크린샷: `downloads/visit_1209_hero.png`, `downloads/visit_1209_sec0405.png`.
- 참고: `index.html`·`preview-v2.html`·`llms.txt`의 `운영 월–목 09:00–17:00 (직원 업무 시간)`은 **직원 업무 시간**으로 방문·미팅 시간과 별개라 그대로 둠.

## 홈페이지(preview-v2) 증상 카드 4종 추가 + 비예약 대기 문구 + 프로그램·이용 안내 섹션 — 2026-12-11 11:4x

사용자 지시: 스크린샷(`preview-v2.html?v=8`)의 진료/센터 카드에 `피부 레이저·줄기세포 치료·관절센터·교육센터·소화기(캡슐) 내시경` 추가 → 이어서 `비예약 대기 조기 마감 시 안내` 문구 보완 → 이어서 `good.pet-mate.net/1st/`의 굿케어·얼리버드·미용실·수술장비 4건 연결.

### 1) 증상 카드 10장(9+전폭 1) 재구성 (`bd55bf1`)
- 기존 6장 + 전폭 1장 → 9장 + 전폭 1장. 새 카드: `평생주치의 · 만성질환`(#team)·`관절센터`(#care)·`피부 레이저 · 줄기세포`(#stem)·`소화기 · 캡슐 내시경`(#care3)·`교육센터`(#community).
- 기존 1번 카드의 `관절`을 관절센터로 분리하고, 1번은 만성질환(신장·심장)·평생주치의로 정리. `노령견` 배지는 `평생주치의 · 만성질환`으로 교체(카드 안 나이 라벨 0).
- 모든 `href`는 페이지에 실제 존재하는 섹션 ID만 사용(없는 앵커 0). 2열 구간(641~1080px)에서 9번째 카드가 홀수로 남지 않도록 `nth-child(9){grid-column:1/-1}` 추가(`7db797f`).
- 데스크톱 3열 카드 높이 185px 균일(3행) + 전폭 73px, 1024·768 2열(9번째 전폭), 390 1열.

### 2) 비예약 대기 안내 두 번째 줄 (`bd55bf1`)
- `당일 예약·대기 상황에 따라 조기 마감될 수 있으니, 방문 전에 카카오톡 goodpet으로 먼저 확인해 주세요.`
- → `당일 예약·대기 상황에 따라 조기 마감될 수 있으며, 조기 마감 시에는 바로 안내해 드립니다. 방문 전 카카오톡 goodpet으로도 확인하실 수 있습니다.`

### 3) `프로그램 · 이용 안내` 섹션 신설 + 수술장비 바로가기 (`5ad9f50`)
- `#program` 섹션(커뮤니티 04와 오시는 길 05 사이)에 `commu-card` 4장 — 굿케어 프로그램(223818576959)·얼리버드 예약시스템(223818574816)·미용실 사용설명서(223818573476)·대학병원급 수술장비(223818573545). 모두 `target=_blank rel=noopener`.
- 수술센터/오픈 수술실 공개 자료 바로 아래에 `dental-links` 박스로 `수술장비 라인 보기 →`(같은 223818573545) 링크를 두어 수술 문맥과 연결.

### 4) 라이브 검수 (2026-12-11 11:50 KST, `?v=11`)
- main = gh-pages = `7db797f`. 라이브 `preview-v2.html` md5 `6cd0f3e7a7272cf5174e512f8af76017` = 로컬 일치, HTTP 200.
- 1440·1024·768·390: 가로 스크롤 0, 콘솔 에러·경고 0, 4xx/5xx 0, 깨진 이미지 0.
- 카드 9장 클릭 → `#team`·`#care`·`#care3`·`#about`·`#dental`·`#fmt`·`#stem`·`#care3`·`#community` 전부 실제 섹션 착지. 프로그램 4장 + 수술장비 링크 → 네이버 블로그 4건 새 탭 정상(HTTP 200).
- 스크린샷: `downloads/pv2_1211_desk_grid1.png`·`pv2_1211_desk_grid2.png`·`pv2_1211_desk_full.png`·`pv2_1211_tab_rows.png`·`pv2_1211_mo_grid.png`·`pv2_1211_desk_program.png`·`pv2_1211_desk_alert.png`·`pv2_1211_mo_surgbox.png`.

### 5) 남긴 것
- `index.html`(정식 메인)은 헤더 주석·메타 4곳·진료신청 링크만 다른 동일 본문이나, 이번 지시가 `preview-v2.html`이어서 건드리지 않음.
- 카드 밖 본문(meta description·히어로·FMT/줄기세포 섹션·진료 안내 노트)의 기존 `노령견` 표현 8곳은 이번 범위 밖이라 그대로 둠 — 별도 지시 시 정리 필요.

## apply.html — 특화케어 6종(치과센터 포함)·지방 대중교통 오시는 길·비대기 08:30~10:30·요약 값 굵기 통일 — 2026-12-11 23:2x

사용자 지시: ① 3/7단계 `✨ 굿모닝펫 시그니처 특화 케어`를 보호자 눈높이 톤 5종으로 확장(이어서 `치과센터` 추가로 6종) ② `FIRST()`에 `🚅 지방 · 대중교통으로 오실 때` 추가 ③ 마지막 요약 박스 값 굵기 통일 ④ 7/7단계 `오기 편한 요일`을 `선착순 원내 비대기 08:30~10:30`으로 수정 ⑤ `눈` 설명 보강.

### 1) 특화 케어 6종 (`80e1f5c`)
- `WANT` 시그니처 그룹: `stem` `튼튼 줄기세포 수액 · 다시 힘나게`, `fmt` `FMT 장내미생물이식 · 장부터 튼튼하게`(제목 톤 통일) + 신설 `skin_center` `피부센터 · 가렵지 않게`, `joint_center` `관절센터 · 신나게 놀게`, `gi_center` `소화기센터 · 속 편하게`, `dental_center` `치과센터 · 잘 씹게`.
- `SIGK`를 6키로 확장 → `sigNames()`·`wname()`·제출 요약·`saveFields()`·`applyText()` 모두 한글 제목으로 정상 출력(키 문자열 노출 0).
- 기존 `아픈 곳` 카드(`skin`·`leg`·`gut`·`teeth`)는 그대로 두고, 특화 케어와 같은 증상이면 하나만 남기도록 `WPAIR`(피부센터↔피부·귀, 관절센터↔다리·관절, 소화기센터↔구토·설사·식욕, 치과센터↔구강·치아) 적용. 그룹 아래 안내 `✨ 카드를 고르면 다른 칸의 같은 증상은 겹치지 않게 정리돼요`.
- `eye`(눈) 설명 `눈곱 · 충혈 · 뿌연 눈 · 안압 · 눈물량 · 검안경 정밀 안과`로 보강.
- 카드 폭 320px(390 뷰포트) 전폭 6장, 가로 스크롤 0.

### 2) `FIRST()` 지방·대중교통 (`80e1f5c`)
- `🚗 차로 오실 때` 바로 아래 `🚅 지방 · 대중교통으로 오실 때` — SRT 수서역 수인분당선 환승 없이 미금역 직통 25분 / 미금역(수인분당·신분당) 7·8번 출구 도보 약 5분 / 경부고속도로 판교IC·분당수서로 금곡IC 진출 5~10분. `infoCard()`의 기존 사실만 사용.
- `nopark` 조건 **밖**에 두어 `FIRST(true)`(홈 `2. 첫 진료 날 안내`)에서도 노출. 차로 카드는 기존대로 `nopark`에서 숨김.

### 3) 마지막 요약 박스 굵기 통일 (`80e1f5c`)
- `유희진 보호자님, 마지막 한 번만 눌러 주세요` 아래 `.sum` — 진료 희망·시그니처·요일·올해 챙길 것·꼭 듣고 싶은 것 **값 전체를 `<b>`로 감싸** 계산 굵기 900으로 통일(기존에는 진료 희망만 `<b>`).

### 4) 비대기 접수 시간 08:30~10:30 (`80e1f5c`)
- 7/7단계 `오기 편한 요일` 안내 `월 · 화 · 수 오전 9시~12시` → `월 · 화 · 수 · 선착순 원내 비대기 08:30~10:30 (진료 09:00~12:00)`.
- 같은 페이지 내 모순 정리: `MUSTREAD()` 접수 시간 `오전 8:30 ~ 11:00` → `오전 8:30 ~ 10:30 (오전만 · 선착순)`, 홈 `.gmfacts` `비대기 접수 오전 8:30 ~ 11:00` → `오전 8:30 ~ 10:30`, `meta description` `비대기 접수 오전 8:30~11:00` → `8:30~10:30`.
- 진료 시간 `월 · 화 · 수 오전 9:00~12:00`(infoCard)은 진료 시간이라 그대로.

### 5) 라이브 검수 (2026-12-11 23:3x KST, 390×844 · dsf2)
- main = gh-pages = `80e1f5c`. 라이브 `apply.html` md5 `69e205a72cab0e3fb75451e204bb8ee2` = 로컬 일치, HTTP 200.
- 3/7단계: 특화 케어 카드 6장(`.wt.sig` 6) 노출, `눈` 카드 설명 보강 확인, 가로 스크롤 0.
- 중복 정리 실측: `피부·귀`→`피부센터` 선택 시 `skin` 해제, `다리·관절`→`관절센터` 시 `leg` 해제, `구강·치아`→`치과센터` 시 `teeth` 해제. 6종 전부 선택 시 `sigNames()` 6개 한글 제목.
- 1→7단계 실제 클릭 통과 → `applied` 도달, page error 0. `saveFields()` `진료 희망`·`시그니처 케어 상담 희망` = `피부센터 · 가렵지 않게, 치과센터 · 잘 씹게`, `applyText()` 동일.
- `.sum` 4줄 값 굵기 계산값 900 동일(진료 희망·시그니처·요일·꼭 듣고 싶은 것).
- `FIRST()`: 차로+지방 두 카드 모두 노출(신청 완료 화면), `FIRST(true)`는 지방 카드만 — `SRT 수서역`·`직통 25분`·`7·8번 출구`·`판교IC`·`금곡IC` 4문구 모두 확인.
- 전 화면 가로 스크롤 0, 콘솔 에러 0, 4xx/5xx 0.
- 스크린샷: `downloads/apply_3step_sig6.png`(6장)·`apply_3step_eye.png`(눈 카드)·`apply_3step_full.png`, `apply_last_summary.png`·`apply_last_sum_box.png`, `apply_first_way.png`(차로+지방)·`apply_first_mode.png`(`2. 첫 진료 날 안내` 화면), `apply_7step_days.png`(요일 안내).

### 6) 남긴 것
- `index.html`·`preview-v2.html`은 비대기 접수를 아직 `8:30 – 11:00`(9곳), `visit.html`은 `8:30–10:00`으로 안내 — 이번 지시 범위(apply.html) 밖이라 그대로 둠. 10:30으로 통일할지는 확인 필요.
- `apply.html` 홈 상단 '2. 첫 진료 날 안내'는 설계상 `FIRST(true)`라 `차로 오실 때` 카드가 없고(주차·오시는 길은 `infoCard`), 신청 완료 화면의 `FIRST()`에만 차로 카드가 있음 — 이번에 지방 카드는 두 화면 모두 노출.

## apply.html 7가지 개선 일괄 반영 + 비대기 접수 10:30 통일 — 2026-12-11 23:4x

사용자 지시: ① 5/7단계 필수 날짜 3칸 빠른 버튼 ② 6/7단계 성격 점수 `*` 필수 ③ 상단 안내 `파란 칸` 현실화 ④ 7/7단계 날짜 예시 ⑤ 6/7단계 중복 항목 제거 ⑥ 첫 화면·마지막 요약 일관성/중복 정리 ⑦ index·preview-v2 비대기 `10:30` 통일.

### 1) 5/7단계 빠른 날짜 버튼 (`49c9718`)
- `qfBtns()`·`qfRow()`·`syncQF()` 추가. ① `lastCheck` `안 했어요·모름`, ② `lastAb` `안 했어요·모름`, ③ `heartworm` `안 해요·모름`을 각 입력칸 바로 아래에 배치. ④ `lastVax`는 기존 `모름·미접종`을 같은 컴포넌트로 교체(📅 날짜 고르기 유지).
- 동작: 누르면 입력칸 값 채움 + `.chip.on`(진한 teal) 표시, 같은 버튼 다시 누르면 해제, 직접 타이핑하면 `input` 이벤트에서 활성 표시 해제. 클릭 시 `A[f]`·localStorage 동시 저장.
- `.chips.qf` CSS로 글자 15px·여백 축소해 입력칸과 붙여 읽히게.

### 2) 6/7단계 `*` 필수 (`49c9718`)
- `scaleRow()` `.ixt` 뒤 `<span class="req">*</span>` — `처음 보는 사람에게 *` / `병원 · 진료대 위에서 *` / `몸을 만질 때 *`.
- 기존 필수 체크 로직 그대로: 미입력 시 `아직 안 누른 칸이 3개 있어요`(라이브 실측).

### 3) 1~7단계 안내 문구 (`49c9718`)
- `파란 칸: 눌러서 고르기` → `눌러서 고르기`(t1 스와치 유지) / `흰 칸: 글 쓰기`. 실제 칩은 크림색 테두리 버튼이라 '파란'이 사실과 달랐음.

### 4) 7/7단계 날짜 예시 (`49c9718`)
- `예: 11월 16일 월요일 / 이번 주 안` → `예: 다음 주 월요일 / 이번 주 안`.

### 5) 6/7단계 중복 항목 (`49c9718`)
- `CARE`에서 `발톱 · 귀 만지는 걸 싫어해요` 삭제(6→5개). `TOUCH`에 `발 · 발톱`·`귀`가 이미 있어 중복.

### 6) 첫 화면·마지막 요약 (`49c9718`)
- `YEARCARD()` `✨ 굿모닝펫 시그니처 케어` 2종 → 6종. 3단계와 같은 이름·톤: 피부센터 · 가렵지 않게 / 관절센터 · 신나게 놀게 / 소화기센터 · 속 편하게 / 치과센터 · 잘 씹게.
- 마지막 `.sum`: `✨ [시그니처 케어 상담 희망]` 별도 줄 삭제, `sumWantList()`로 `🩺 진료 받고 싶은 것:` 한 줄에 특화 케어만 `✨` 접두. 급한 것(`tops`)이 있으면 급한 것 먼저 + 나머지 희망 순으로 한 줄에 모두 표시(정보 손실 없음).

### 7) 비대기 접수 `10:30` 통일 (`49c9718`)
- `index.html`·`preview-v2.html` 각 7곳: `8:30–11:00`·`08:30–11:00`·`08:30 – 11:00 (선착순)`·JSON-LD `description` → `10:30`.
- 같은 사실이 적힌 `llms.txt` 2곳, `apply-full.html` 1곳도 10:30으로 맞춤(apply.html 하단 `전체 안내 한 장으로 보기` 링크로 열리는 페이지).
- 진료 시간 `09:00~12:00`은 그대로. `index-legacy.html`은 미링크 레거시라 두었고 `11:00` 6곳 남아 있음.

### 8) 라이브 검수 (2026-12-11 23:4x KST, 390×844 · dsf2)
- main = gh-pages = `49c9718`. 라이브 md5 = 로컬 일치: `apply.html` `fd1693aea8aee766179070529f4bcb3d`, `index.html` `146f8c1b…`, `preview-v2.html` `4e66f987…`, `llms.txt` `9059aaba…`, `apply-full.html` `fec9e05a…`. 모두 HTTP 200.
- 5/7단계: 빠른 버튼 4줄(①안 했어요·모름 ②안 했어요·모름 ③안 해요·모름 ④📅·모름·미접종) 노출, 3개 동시 클릭 시 값·`A`·활성 표시 모두 일치.
- 6/7단계: `*` 3개, `알아 두면 좋은 것` 5개(발톱·귀 항목 없음), `만지면 싫어하는 곳` 7개 유지.
- 7/7단계: placeholder `예: 다음 주 월요일 / 이번 주 안`.
- 마지막 요약: `.sum` 3줄(진료 희망/요일/꼭 듣고 싶은 것), `시그니처` 문자열 0회(중복 제거 확인), 진료 희망 값 `✨ 피부센터 · 가렵지 않게, ✨ 관절센터 · 신나게 놀게`.
- index·preview-v2: 본문 `10:30` 표시, `11:00` 0회, `당일 접수 08:30 – 10:30 (선착순)` 카드 확인.
- 전 화면 콘솔 에러 0, 페이지 에러 0, 4xx/5xx 0, 가로 스크롤 0.
- 스크린샷: `downloads/apply_5step_quick.png`·`apply_5step_quick_view.png`, `apply_6step_fixed.png`, `apply_yearcard_sig6.png`, `apply_last_summary.png`·`apply_last_sum_box.png`, `home_index_1030_section.png`·`home_preview-v2_1030_section.png`.

### 9) 남긴 것
- `visit.html`은 `8:30–10:00`(3곳) — 이번 지시가 '확인만 보고'라 그대로. index와 30분 차이 통일 필요 여부 확인 대기.
- `applyText()`(병원 전송 글)·`saveFields()` 시트 열은 `■ 진료 희망`과 `✨ [시그니처 케어 상담 희망]`이 함께 남아 있음 — 시트에서 특화 케어만 따로 보기 위한 구조라 유지. 화면 요약만 통합.

## vet-apply.html 수의대생·동물보건과 학생 트랙 추가 — 2026-12-12 15:4x

사용자 지시: "내용들이 원장만을 위한 내용인것 같은데 학생을 위한 내용도 있어야지" / "아 ^^ 수의대생 내용도 넣어줘 내용 점검해보고".

### 1) 반영 (`208f70a`)
- head: `title`·`meta description`·`og:title`·`og:description`에 `수의대생·동물보건과 학생` 추가. topbar `FOR VETERINARIANS` → `VET · STAFF · STUDENTS`.
- header: lede에 "원장님·직원은 우리 병원을 점검하는 기준 / 수의대생·동물보건과 학생은 앞으로 어떤 병원에서 일하고 싶은지 정하는 기준" 문장 추가. 신규 `.hw-who` '참관 대상' 배지(학생은 amber `span.student`), `.facts`에 `참관 대상 — …참관은 무료입니다` 행 추가, 준비물 `원장님·직원·학생 각자 한 장`.
- 숙제(`#hw`): hw-lede에 학생 기준 문장, hw-who에 `수의대생·학생` 배지. 숙제 1·2·3에 `학생이면` 안내 + 학생 예시 1줄씩, 숙제 4에 `.hw-branch.stu`(`학생이면 · 진로·적성 점검` — 진료·수술·보호자 상담·입원·간호 케어 중 강점 분야 + 참관 당일 질문 1가지) 추가.
- SWOT(`#swot`): swot-lede "(직원은 내 자리, **학생은 내가 일하고 싶은 병원과 나**)", JS 자리 문구 `학생 — 진로·나의 기준으로 고르는 중`(원장님 `병원 전체`, 그 외 `내 자리`), `buildText()` 마지막 줄을 학생이면 `10년 뒤 수의사·동물보건사로서의 모습과 가장 걱정되는 것`으로.
- AI 인터뷰 프롬프트: `지금 자리` 목록에 학생 추가, 첫 질문 "원장님인지, 직원인지, 학생인지", `[학생이면 — 채울 것]`(①~④) · `[정리해서 보여 줄 것]` 학생 5줄 · `[주의]`에 학생 인터뷰 지침(성적·스펙 대신 재미·어려움) 추가.
- 숙제 목록 복사(`data-copy`): 제목·도입·1~4번 각 줄에 학생 기준 추가.
- 02 배울 점: `개원` → `개원·진로`(…1인 동물병원 운영과 앞으로의 진로·임상 기준), `진로 · 학생` 항목 신설(총 10개, value `진로·적성(학생)`).
- 03·04 힌트에 학생 안내, `함께 오시는 분` placeholder에 "(학생은 혼자 오셔도 됩니다)", 05 숙제 4 라벨에 `학생: 진로·적성`.
- 오타 수정: SWOT 교차 전략 강점×위기 문장 `버팉니다` → `버팁니다`.
- 유지: 기존 원장님·직원 내용, 참관 일시(화요일 10:00~16:00), 폼 엔드포인트(Apps Script `submitApply`), `is.gd/Ee1oZJ` 링크(→ vet-apply.html 301 확인).

### 2) 라이브 검수 (2026-12-12 15:4x KST)
- main = gh-pages = 내용 커밋 `208f70a`. Pages build `built`. 라이브 `vet-apply.html` md5 `e72c367fc09d0e28592d55efb630332f` = 로컬 일치, HTTP 200.
- 실제 Chrome 라이브: `학생` 선택 → `지금 자리 — 학생 — 진로·나의 기준으로 고르는 중`. SWOT 칩 S·W·O·T 각 1개 클릭 → 표 4행·교차 전략 4줄(조사 처리 정상, `버팁니다` 확인), `4개를 골랐습니다`. `숙제 메모에 넣기` → 05 숙제 메모에 SWOT 전문(`자리: 학생`, `10년 뒤 수의사·동물보건사로서의 모습…`) + 숙제 3 체크 + 토스트. `숙제 목록 복사`·`AI 질문 복사` → 복사 성공 토스트.
- 390×844(dsf2) 실측: `documentElement.scrollWidth` 390 = innerWidth(가로 스크롤 0), topbar 우측 370<390, 헤더 '참관 대상'·숙제 배지·학생 분기 노출, pageerror 0. 같은 화면에서 학생 선택·칩·메모·복사 재확인. 필수값 비운 제출은 `이름, 연락처, 병원 이름, … 아직 비어 있어요`로 차단(전송 없음).
- 스크린샷(`downloads/`): `vet_apply_student_check.png`(상단·참관 대상 배지), `vet_apply_student_hw4.png`(숙제 4 학생 분기), `vet_apply_student_swot.png`(자리 문구·칩·표), `vet_apply_student_ai.png`(AI 프롬프트), `vet_apply_student_full.png`(전체), `vet_apply_student_desktop.png`(Chrome 라이브).

### 3) 남긴 것
- 숙제 섹션 h2 `원장님, 병원에 매뉴얼이 있나요?`는 이 시리즈의 제목이라 그대로 두었음 — 학생용 제목 병기 여부는 확인 필요.
- `visit.html` 429행 `참관 신청 · 사전 숙제 4가지(원장님·직원 각자)`는 이번 지시 범위(vet-apply.html) 밖이라 그대로.
- `index.html`은 이미 `수의사 · 동물보건사 · 학생용`·`관련학과 학생`으로 안내 중이라 손대지 않음.
- 02 '배울 점'이 10개로 늘어 신청 시트 `learn` 값에 `진로·적성(학생)`이 새로 들어옴(기존 항목 value 문자열은 유지).
