# 분당 굿모닝펫동물병원 — 공식 홈페이지

분당 굿모닝펫동물병원의 공식 안내 페이지입니다.
GitHub Pages로 배포됩니다: <https://t01051327575-bit.github.io/goodmorningpet-home/>

## 구성

- `index.html` — 한 장짜리 안내 페이지 (병원 소개 · 평생주치의 카드 · 작은 팀과 G-시리즈 A~Z(보기 전용) · 진료 안내 · 내원 전 준비 · 수상·언론 · 오시는 길 · 문의 · FAQ)
- `styles.css` — 아이보리 `#F7F5F0` · 딥 네이비 `#1E3A5F` · 민트 `#2D7A6E` 팔레트, 모바일 우선 반응형
- `class-apply.html` — 보호자 원데이 클래스 신청 페이지 (신청 버튼 → Google Form `1nwauyz5…` 응답 전송)
- `app.js` — 헤더 상태, 모바일 메뉴, 카카오톡 ID 복사, 한국 시간 기준 오늘 진료 상태, 스크롤 등장
- `assets/img/` — 실제 병원 사진(수상·방문단·강연·봉사·오픈 수술실), 병원 소개 영상(29초), OG 이미지
  - `open-surgery-room.jpg`(1400×1050, 202KB) / `open-surgery-room-700.jpg`(700×525, 59KB) — 병원 소개 ‘오픈 수술실’ 카드용. 원본은 2026-11-29 유리창 너머에서 촬영한 사진이고, 어둡게 찍힌 것을 gamma 1.55·대비 1.12로만 밝게 보정했다.
  - `lifelong-doctor.jpg`(1200×1680, 109KB) / `lifelong-doctor-700.jpg`(700×980, 42KB) — 병원 소개 ‘평생주치의’ 카드용. 2026-11-30에 장봉환 대표원장의 의사 가운 프로필 사진(원본 1463×2048, 가슴에 ‘굿모닝PET동물병원 원장 장봉환’ 자수)으로 교체했다.

## 링크

| 항목 | 주소 |
| --- | --- |
| 내원 전 건강관리표 (GHN) | https://t01051327575-bit.github.io/petmate-guide/ghn.html |
| 수의사·병원 참관 신청 (GEN) | https://t01051327575-bit.github.io/petmate-guide/gen.html |
| 카카오맵 | http://place.map.kakao.com/8218269 |

> G-시리즈 A~Z 그물망 포털(`petmate-guide/net.html`)은 **내부 운영용**이라 보호자용 페이지 어디에도 링크하지 않는다. `index.html`의 26칸은 보기 전용(클릭 불가)이고, 참관 신청 배너도 메인에서는 뺐다(`vet-apply.html`은 수의사 공유용으로 유지).

## 문의처

- 카카오톡 ID `goodpet` (병원 일반 유선전화는 페이지에 넣지 않습니다)
- 유희진 경영부원장 직통 010-5132-7575

## 수정 방법

`index.html`의 문구를 고치고 커밋한 뒤 푸시하면 GitHub Pages에 1~2분 안에 반영됩니다.
**현재 Pages 게시 소스는 `gh-pages` 브랜치(`/`)** 이므로 `main`과 `gh-pages` 두 곳에 푸시합니다.

```
git add -A && git commit -m "문구 수정" && git push origin main
git push origin main:gh-pages
```

(저장소 Settings → Pages에서 Source를 `main` / `(root)`로 바꾸면 `main` 한 곳만 푸시해도 됩니다.
다만 Pickle의 GitHub 앱에는 Pages 설정 권한이 없어 자동으로 바꾸지 못해 `gh-pages`로 게시 중입니다.)

사진을 바꾸려면 `assets/img/`에 같은 파일명으로 덮어쓰면 됩니다.
