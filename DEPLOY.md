## staff-2027 v10 — 캡션 아래 움직이는 진행 바 제거 · 첫 화면 금빛 해 떠오르는 연출 + 낮은 화면 배치 다듬기 — 2027-01-02 14:1x

- 계기(부원장님 01-02 13:5x, 카톡 인앱 스크린샷 `attachments/2027-01-02/1000101043-334174f4643542fdafd994634f194541.jpg` — 08/35 `운영 시스템을 소개하며` 화면): “사진마다 밑에 움직이는 바가 있으니 정신없어 비꾸고… 첫 화면도 해 뜨게 해줘”(정정 “해 뜨게 / 잘 뜨게”).
- **staff-2027/index.html** (59,337B, md5 `75576aed28aa9add030da1b5f6976b01`, 소스 `work/gmp_staff_2027/card_template.html` → `build_html.py` 재빌드, 사진 35장 데이터 그대로):
  - **① 캡션 아래 움직이는 진행 바 완전 제거**: `.bar`/`.bar i` CSS(2px 금빛→분홍 자동 진행선), `<div class="bar"><i id="prog">` DOM, `show()`의 폭 0→100% 전환, 일시정지/이어보기 때 `prog` 폭 보정(`getBoundingClientRect`)을 모두 삭제 → `.bar`·`#prog` DOM에 없음. 일시정지 버튼은 문구 토글(`일시정지`↔`이어보기`) + 이어보기 때 `resetTimer()`만. **상단 `시간의 흐름` 35장 타임라인(`#flow`·`#ftk`·`#scrub` 탭/드래그 스크럽·3구간 범례)과 자동 넘김(기본 1.7s)·속도 칩(0.4/0.85/1.0/1.7s)·좌우 스와이프·‹ › 버튼·`다음으로 →`는 그대로.**
  - **② 첫 화면(`#stage`) 해 뜨는 연출 + 안정 배치**: 기존 능선 SVG(경로·색 그대로)에서 해 `<circle>`·`sunG`를 분리해, `.p-sky`(하단 62%·`overflow:hidden`) > `.p-sky-in`(max-width 640 가운데) 안에 `.ps-glow`(따뜻한 금빛 방사 glow `psGlowIn` 3.2s + `psGlowPulse` 7s), `.ps-rays`(은은한 방사형 빛살 1.6°·10°, `psRaysIn` + `psRaysSpin` 90s), `.ps-sun`(금빛 원반 `clamp(96px,30vw,132px)`, `color #fffbe9→#ffecb4→#ffd078→#ffa552→#f0703c`, `psSunRise` 2.6s — 아래 +92px에서 능선 뒤로 떠오름)을 두고 능선을 그 앞에 배치. 해 원반은 390×844 117px·390×700 117px·360×640 108px.
  - `.stage` 아래 여백으로 해·능선 자리를 확보(`padding-bottom:calc(32svh + 6px)`), `≤760px`는 `31svh+4px` + 연도·제목 줄간격/여백 압축(`.p-years` lh 1.12·`.p-title` lh 1.22·`.play`/`.p-foot` margin-top 22px 등) → 390×844(포스터 58~530)·390×700(60~435)·360×640(44~409) 모두 제목·설명·버튼·병원명이 안 잘리고, 해 원반(599~/487~/445~)은 포스터와 겹치지 않으며 병원명에 그림자 추가. `처음부터 다시 보기`(`restart()`) → `replayIntro()`로 해·glow·빛살 재생. `prefers-reduced-motion`은 애니메이션 없이 정적 금빛 해·glow가 그대로 보이고 시작 버튼·자동 넘김 정상. 데스크톱(≥760px) `.p-sky-in` 가장자리 페이드 마스크 · `.stage::before` `max-height:min(1400px,100svh)`로 넘침 제거.
  - **유지**: BGM `bgm.mp3?v=2` md5 `19cc3c33f4348c41a62241b49411599b`(「스무 살까지」 154.81초) · `nua-morning-20s.mp4` md5 `3110ee2844e29b5c1bebb8177e7743a7` · 5단 엔딩(영준 편지 → 3·2·1·큰 금빛 해 속 누아 → 타이핑 편지+친필 사인 → 부부 사진) · `newyear-2027/`·`adieu-2026-jeju/` 무변경.
- **검증(로컬 3해상도 + reduced-motion + 1440×900, 라이브 `is.gd/8ux9oL` → 301 → `…/staff-2027/` → 200, `work/gmp_staff_2027/qa_v10.py`, 모두 ALL PASS)**: index.html 59,337B md5 `75576aed28aa9add030da1b5f6976b01` 로컬=라이브 · 콘솔 에러 0 · HTTP 4xx 0 · 가로/세로 넘침 0(`scrollWidth=innerWidth`·`stage.scrollHeight=innerHeight`) · 포스터 안 잘림·`#btnPlay` `elementFromPoint` 히트 · 해 opacity 1·화면 안·포스터 위(겹침 0) · `.bar`/`#prog` 없음 · 자동 넘김 01→02 · 스크럽 → `08 / 35 운영 시스템을 소개하며`(현재 틱 1개) · 일시정지 2.2초 변화 0 → 이어보기 재개 · `0.4s` 칩 → `0.4s` · 영준 편지→`#sun`(rise)→`#thanks`→`#end`→`#again` 후 해 `psSunRise` 재생 · reduced-motion 컨텍스트 해 정적 표시(`animationName none`)·자동 넘김 01→02 · 라이브 `bgm.mp3?v=2` md5 일치 · `nua-morning-20s.mp4` 200(16,056,531B).
- 검수 스크린샷(라이브 390×844@2x): `downloads/staff2027_v10_intro_sun.png`(첫 화면 — 금빛 해가 능선 위로 떠오른 모습) · `downloads/staff2027_v10_slide_clean.png`(08/35 `운영 시스템을 소개하며` — 캡션 아래 진행 바 없음). 그 외 `work/gmp_staff_2027/qa/v10_*.png`·`qa/mid_strip.png`(상승 260/960/1660ms).
- 커밋: main `0204610`(v10 개편, gh-pages `b2585a5`) → 이 기록 커밋 동기화(main = gh-pages 트리 동일). 백업 `work/staff2027_v10_intro/index.before.html`·`card_template.after.html`. 작업 기록 `work/gmp_staff_2027/README.md` v10 항목.

## staff-2027 v9 — 엔딩 5단 개편: ①슬라이드쇼(35장·그대로) ②영준 편지 → ③3·2·1 카운트다운 → 큰 금빛 해 속 누아 영상(음소거 자동재생·소리 배지) → ④타이핑 엔딩 편지+친필 사인 → ⑤우리 부부 사진 마무리 — 2027-01-02 12:4x

- 계기(부원장님 01-02 12:2x): “영준 편지 이후에 123 하고 해 떠오르고 칸 해안에 누아 양상 있고 다음장면으로 타이핑하년서 이름 적힌 편지 나오고 마디막으로 우리 부부 사진 나오면 마무리 이랗게”.
- **staff-2027/index.html** (56,975B, md5 `9869ee95ae777a65ca9997bc1990a4f5`, 소스 `work/gmp_staff_2027/card_template.html` → `build_html.py` 재빌드, 사진 35장 데이터 그대로):
  - **①슬라이드쇼 무변경**(35장·타임라인·스와이프·속도 칩·스크럽·`스무 살까지` BGM). **②영준 편지 무변경**(`다음으로 →` #toSun).
  - **③ #sun 신설 — 3·2·1 금빛 카운트다운 → 해 상승 → 해 속 누아 영상**: 카운트다운 0.65초 리드 + 0.7초×3 = 2.75초(`.sc-num` 금빛 팝, 부제 `2027년의 첫 아침`) → `.sun-disc`(금빛 방사형 그라디언트 원, `border-radius:50%`, halo + 회전 방사형 rays, `sunRise` 2.6초 상승) 안쪽 `.sun-vframe`(80% 크기·`border-radius:50%`·`overflow:hidden`)에 `nua-morning-20s.mp4`가 `object-fit:cover`로 재생(기본 muted 자동재생, 상승 순간 currentTime=0에서 시작). 캡션 `2027년의 첫 해가 떠올랐습니다`, 소리 배지 `#sunSound` `🔇 소리 켜기`↔`🔊 소리 끄기`(켜면 BGM 일시정지, 끄면 BGM 재개). 하단 `다음으로 →`(#sunNext)는 카운트다운 중에도 누를 수 있어 언제든 건너뜀. 영상이 끝나면 0.9초 뒤 자동으로 타이핑 편지로. `prefers-reduced-motion`: 숫자는 정적으로 보이고 해·영상·타이핑 그대로 진행.
  - **④ #thanks 신설 — 타이핑 엔딩 편지 + 친필 사인**: 머리말 `2026년을 함께해 준, 우리 직원에게` + 5줄(존댓말·금빛 강조어) — `2026년, 한 해 동안 함께해 주셔서 진심으로 고마워요.` / `‘좋은 아침(굿모닝)’을 바라는 마음으로 2003년에 문을 열었습니다.` / `직원, 보호자, 그리고 아이들 모두의 좋은 아침을 위해 한마음 한뜻으로 지켜 온 한 해였어요.` / `2027년에도 함께해요. 모두 사랑해요, 2027 화이팅!` / `2027년 새해 복 많이 받으세요.` 글자소 단위 느린 타이핑(≈21초·캐럿), 마지막 줄을 쓰기 시작하면 `assets/sig-jang.png`·`assets/sig-yoo.png` 친필 사인 + `장봉환 · 유희진 드림`이 페이드인. 편지를 누르면 즉시 완성. `다음으로 →`(#thanksNext) 항상 보임.
  - **⑤ #end 교체 — 우리 부부 사진 마무리**: `newyear-2027/assets/couple-sun.jpg`(720×720, md5 `53a28aa457a24ddd17a37073a5c04d83`)를 `staff-2027/assets/couple-sun.jpg`로 복사(105,102B 동일 md5) → 금빛 테두리 라운드 액자(390×844 335px) + `2027년에도 진심으로, 평생 함께해요` · `장봉환 · 유희진 드림` · `굿모닝펫동물병원 · SINCE 2003` + `처음부터 다시 보기`(#again) · `음악 끄기`(#music) · `엔딩 편지 다시 보기`(#backThanks). 기존 크림 엔딩 카드(.card)·누아 카드(#nua, 컨트롤 있는 16:9)는 삭제.
  - **유지**: BGM `<audio id="bgm" src="bgm.mp3?v=2" loop>` md5 `19cc3c33f4348c41a62241b49411599b`(「스무 살까지」 154.81초) 그대로 · `nua-morning-20s.mp4` md5 `3110ee2844e29b5c1bebb8177e7743a7` 그대로 · AI 음성 없음 · `work/gmp_staff_2027/build_card.py`에 couple-sun.jpg 복사 추가(재빌드 대비).
- **검증(로컬 3해상도 dsf2 터치 + 라이브 `is.gd/8ux9oL` → 301 → `…/staff-2027/` 200)**: index.html md5 일치(56,975B) · 콘솔 에러 0 · HTTP 4xx 0(200/206) · 가로/세로 넘침 0(전 화면) · 버튼 히트 `elementFromPoint` 전부 True(#btnPlay·#skip·#toSun·#sunNext·#sunSound·#thanksNext·#again·#music·#backThanks) · 카운트다운 `3→2→1` 관측 · 해 disc 335/335/307px · vframe 268/268/246px (`border-radius 50%`·`object-fit:cover`·paused false·muted true·readyState 4) · 소리 켜기 → muted false+BGM paused, 끄기 → muted true+BGM 재생 · 영상 종료 → 자동으로 편지 · 타이핑 ≈21초 후 사인 opacity 1·자연폭 508/774 · 마무리 사진 natural 720×720 complete · 편지 다시 보기 → thanks(완성 상태 유지) · 음악 토글 · 다시 보기 → stage · reduced-motion 컨텍스트에서 숫자 opacity 1·해·영상 정상 · 카운트다운 중 `다음으로 →` 즉시 건너뜀 확인.
- 검수 스크린샷(라이브 390×844@2x): `downloads/staff2027_v9_sun_nua.png` · `downloads/staff2027_v9_letter_typing.png` · `downloads/staff2027_v9_couple_end.png`. 그 외 `work/staff2027_v9_end/shots/`·`live_shots/`, QA `work/staff2027_v9_end/qa_local.py`·`qa_live.py`.
- 커밋: main `3baea5e`(v9 개편) → `8213ba6`(사인 페이드 타이밍) → 이 기록 커밋 / gh-pages `cf8f1aa` → `b693a01` → 동기화(main = gh-pages 트리 동일). 백업 `work/staff2027_v9_end/card_template.before.html`·`index.before.html`.

## staff-2027 수정 — 굿모닝 음악 「스무 살까지」 복원 · 좌우 스와이프·속도 칩(0.4s/0.85s/1.0s/1.7s)·진행 바 스크럽 · 시간의 흐름 타임라인(날짜/시기 라벨·35장·3구간) — 2027-01-02 11:4x

- 계기(부원장님 01-02 11:31, 갤럭시 카카오톡 인앱): ① “직원용 곡 음악이 바뀌었네 이전 굿모닝 음악으로 해주고” ② “앞뒤로 돌릴 수 있는 것 반영 되어야지” ③ “시간의 흐름 나오고”.
- **음악 교체 — 이전 굿모닝 음악 「스무 살까지」로 복원**:
  - 기존 `staff-2027/bgm.mp3` md5 `922d6465745404ee99142d3cf09ee2d5` (968,721B · 80.66초) = 개인·부부 카드 `work/newyear_2027_couple/site/bgm.mp3` 복사본(96k·80초 원본 배경음악). `work/gmp_staff_2027/build_card.py`가 이 파일을 복사해 들어와 직원용 곡이 다른 곡으로 바뀌어 있었음.
  - 교체: `goodmorningpet-home/newyear-2027/bgm.mp3` md5 `19cc3c33f4348c41a62241b49411599b` (2,478,391B · **154.81초** · 128k · −15.8 LUFS) = 수노 「스무 살까지」를 그대로 복사 → `staff-2027/bgm.mp3` md5 일치. `<audio id="bgm" src="bgm.mp3?v=2" loop>` 로 캐시 버스팅. `build_card.py`의 복사원도 `goodmorningpet-home/newyear-2027/bgm.mp3`로 변경(재빌드해도 굿모닝 음악 유지). 옛 파일 백업 `work/staff2027_timeline_0102/bgm_old_couple_80s.mp3`.
- **staff-2027/index.html** (41,666B, md5 `b041544192a73deb48f2a62bcb1c5f85`, 소스 `work/gmp_staff_2027/card_template.html` → `build_html.py` 재빌드, 데이터 35장 동일):
  - **앞뒤로 넘기기**: ① **좌·우 스와이프** — 왼쪽으로 밀면 다음 장, 오른쪽으로 밀면 이전 장(40px 이상·세로보다 가로 1.4배 이상; 버튼·타임라인·속도 칩 위 터치는 제외, 스와이프 직후 사진 클릭 450ms 무시; 일시정지 중에도 동작) ② **속도 칩** `0.4s / 0.85s / 1.0s / 1.7s`(기본 1.7s = 기존 STEP 1700, 선택 칩 금빛·`aria-pressed`) ③ **진행 바 드래그·탭 스크럽** `#scrub` range(0~34 = 35장) ④ 기존 `‹` / `일시정지` / `›` / `다음으로 →`, 사진 클릭 다음 장, ←/→ 키 유지. 수동 이동·스크럽·속도 변경·이어보기 때 자동 넘김 타이머를 STEP 기준으로 다시 시작(마지막 35/35 → 편지 수동·자동 그대로).
  - **시간의 흐름 타임라인**(헤드 바로 아래): ① **시점 라벨** `#when` — 사진 `sub`의 날짜·장소 그대로(예 `2026. 6. 24 · 건국대`), sub 없는 사진은 구간 라벨(`2026 · 굿모닝펫의 하루` / `2026 · 함께해 준 우리 직원`). 오른쪽에 `시간의 흐름` 태그 ② **35장 세그먼트 진행 바** — 3구간(배움과 나눔 18 · 굿모닝펫의 하루 12 · 우리 직원 5)을 간격으로 구분, 지난 장 금빛·현재 장 밝은 금빛 알약·다음 장 흐림, 위에 `#scrub` range(탭·드래그) ③ **구간 범례** `배움과 나눔 · 굿모닝펫의 하루 · 우리 직원`(현재 구간 금빛 굵게). 헤드 왼쪽 `2026 → 2027 · 한 해의 시간들` · 오른쪽 `01 / 35`.
  - 캡션 아래 `sub` 한 줄은 타임라인 시점 라벨로 옮겨 중복 제거(캡션은 제목만). `.cap i` CSS 삭제.
  - 낮은 화면(≤760 / ≤700): `.frame img` 54svh / 50svh, 타임라인·속도 칩 슬림(30~31px), `tl-hint` “좌·우로 밀거나 사진을 눌러도 넘어가요”(≤700 숨김). 나머지 사진은 load 뒤 idle 때 미리 받아 스크럽이 끊기지 않게.
- **검증(로컬 390×844 · 390×700 · 360×640, dsf2 터치 + CDP 터치)**: 콘솔 에러 0 · `scrollWidth=innerWidth`·`scrollHeight=innerHeight` · 겹침 0(헤드·타임라인·사진·캡션·바·버튼·속도 칩) · 35장 전수 스윕에서 `when` 넘침 0·캡션 1줄·현재 장 틱 일치 · 버튼(`#btnPlay`·`‹`·`일시정지`·`›`·`다음으로 →`·속도 4칩·`#scrub`) `elementFromPoint` 히트 · 스와이프 02→좌 03→우 02·세로 스와이프 무변화 · 스크럽 탭 50%→18/35, 드래그 25→80%→29/35 · `0.4s` 1.5초에 01→04(3장), `0.85s` 1.8초에 05→07 · 35/35 `›` 수동 → 편지, 0.4s 자동 → 편지 · 편지·누아·엔딩 버튼·스크롤 0 유지 · BGM `bgm.mp3?v=2` duration 154.81·에러 0.
- **라이브 검증(2027-01-02 11:4x KST, `is.gd/8ux9oL` → `…/staff-2027/` 301 → 200)**: `index.html` 41,666B md5 `b041544192a73deb48f2a62bcb1c5f85` = 로컬 · `bgm.mp3?v=2` HTTP 200 2,478,391B md5 `19cc3c33f4348c41a62241b49411599b` = 「스무 살까지」 · 390×844·390×700·360×640 모두 HTTP 4xx 0·콘솔 에러 0·가로/세로 넘침 0·겹침 0·버튼 히트 전부 True · 스와이프 01→02→01 · 스크럽 탭 18/35·드래그 29/35 · `0.4s` 1.5초에 01→04 · 35/35 → 편지(수동·자동) · 편지·누아·엔딩 히트·스크롤 0 · BGM duration 154.81 재생.
- 검수 스크린샷: `downloads/staff2027_timeline_fixed_kr.png`(390×700 라이브) · `work/staff2027_timeline_0102/shots/`(390x844·390x700·360x640) · `work/staff2027_timeline_0102/live_shots/`.
- 커밋 `55f803e`(gh-pages `75aff78`) → 이 기록 커밋. main = gh-pages 동기화. 작업 폴더 `work/staff2027_timeline_0102/`(백업 `index.before.html`·`card_template.before.html`·`bgm_old_couple_80s.mp3`, `new_script.js`, `qa_local.py`·`qa_sweep.py`·`qa_live.py`).

## staff-2027 수정 — 35장 끝→편지→누아 영상→엔딩 전환 · 모든 화면 ‘다음으로 →’ 버튼 항상 보임 · ‘김영준 드림’ 타이핑 캡션 삭제 — 2027-01-02 11:1x

- 계기(부원장님 01-02 11:05, 갤럭시 카카오톡 인앱): ① “35장에서 다음 화면으로 안 넘어가네” — 35장에서 `›`/자동 넘김 모두 01장으로 되돌아가고, 편지 화면은 내용이 뷰포트보다 길어 `.sec{overflow:hidden}`에 잘려 `누아의 아침 보기` 버튼이 카톡 하단 바 뒤로 밀림 ② “김영준 드림은 안 써도 될 듯” — 사진 속 손글씨와 중복되는 타이핑 캡션 삭제.
- **staff-2027/index.html** (33,506B, md5 `e6f86688c1bb168e6265c562d27beb68`, 소스 `work/gmp_staff_2027/card_template.html` 수정 → `build_html.py` 재빌드, 데이터 35장 동일):
  - **전환 로직**: `nextPhoto()`·`prevPhoto()` 추가 — 35/35에서 `›`(또는 사진 탭·→키) 누르면 **편지로 이동**, 자동 넘김 타이머도 35장 1.7초 뒤 `toLetter()`로 이동(더 이상 01장으로 루프하지 않음). `go()`에서 각 화면 `.body-scroll` 스크롤 초기화.
  - **모든 화면 고정 버튼**: `.sec`을 `height:100svh` 고정, 각 화면을 `스크롤 본문(.body-scroll/.body-in) + 하단 고정 바(.actbar)` 구조로 재배치 — 편지·영상·엔딩 모두 본문이 길어도 **버튼은 화면 맨 아래에 항상 보임**(본문은 넘칠 때만 내부 스크롤).
  - **버튼**: 편지 `다음으로 →`(→ 누아의 아침), 영상 `다음으로 →`(→ 엔딩 편지)를 금빛 알약(.l-next)으로 뚜렷하게. 슬라이드쇼 `‹`/`›` 46px(낮은 화면 44px)·아이콘 19px 확대, 기존 ⏭ 아이콘 버튼을 **`다음으로 →` 금빛 버튼**(#skip)으로 교체. 35/35에서 `›` aria-label `다음 화면 — 영준쌤 카드 보기`. 엔딩 `처음부터 다시`·`카드 다시 보기`·`음악 끄기`도 `.actbar`에 고정.
  - **김영준 드림 캡션 삭제**: `.pola .pen`(`김영준 드림`) 제거, `.pola` 패딩을 사방 12px(낮은 화면 9px)로 정리. 사진 속 손글씨는 그대로.
  - **낮은 화면(≤700px 높이) 슬림화**: 편지 `.pola` `min(176px,25svh)` · 편지글 12.2~14px/1.48 · 제목 11.5px · `l-foot` 숨김(≤700) · 엔딩 카드 패딩·글자·사인 크기 축소(≤700, 620 이하면 `end-f` 숨김) · 슬라이드 `frame img` 55svh · `tl-hint` 숨김(≤700).
  - `.sr`(aria-live) `left:0;top:0` 고정 → 문서 세로 17px 넘침 제거.
- **검증(로컬 390×844 · 390×700 · 390×660 · 360×640, dsf2 터치)**: 4개 해상도 모두 `scrollWidth = innerWidth` · `scrollHeight = innerHeight`(세로 넘침 0) · 콘솔 에러 0 · HTTP 4xx 0 · `김영준 드림` 타이핑 캡션 0(`.pen` 0개). ① `음악과 함께 보기` → 01/35, `일시정지` 후 `›` 34번 → 35/35 → `›` → **편지** ② 35/35에서 2.2초 대기 → **자동으로 편지** ③ 편지 `다음으로 →` → 누아 영상 ④ `다음으로 →` → 엔딩. 모든 해상도에서 슬라이드쇼 `‹`/`›`/`일시정지`/`다음으로 →`, 편지·영상 `다음으로 →`, 엔딩 버튼 3개가 뷰포트 안 + `elementFromPoint` 히트 ✅ · 편지·영상·엔딩 본문 스크롤 0(`scrollHeight = clientHeight`).
- 검수 스크린샷: `downloads/staff2027_letter_fixed_kr.png`(390×700) · `work/staff2027_fix_0102/shots/`(390x700_0_stage~5_end · 360x640_letter · 390x660_letter).
- 커밋 → 이 기록 커밋. main = gh-pages 동기화. 작업 폴더 `work/staff2027_fix_0102/`(백업 `index.before.html`·`card_template.before.html`, `qa_local.py`).

## newyear-2027 16차 — 피날레 2003년 문구(5개 국어) · 목소리 제거 · 슬라이드쇼 ‹ / › 화살표 · #streetCats 길냥이 사진 8장 갤러리+라이트박스 · 길냥이 영상 6초 — 2027-01-02 10:5x

- 계기(부원장님 01-02 10:23~10:40): ① 마지막 타이핑 편지에 `바라는 마음으로 2003년에 문을 열었습니다. / 늘 한마음 한뜻으로 / 우리 아이 평생을 지키겠습니다.`(1안 · 병원 카드만, `문을 열었습니다` — `오픈을 했습니다` 아님) ② 개인 카드에는 있는 뒤로·앞으로가 보호자용엔 없다 → 슬라이드쇼에 눈에 보이는 `‹` / `›` 버튼 ③ `#streetCats` 영상 바로 아래 길냥이들 사진 "쭉" ④ 길냥이 영상 9초 → 6초 ⑤ 마지막 목소리(임시 hf_2) — "이상한 소리가 나오네" → 제거.
- **newyear-2027/index.html** (158,640B, md5 `408b539afb4f7223310135e6034169e3`):
  - **피날레 편지 4줄 → 5줄** (`.fin-line`): ① `2026년, 함께해 주셔서 <em>진심으로 감사</em>했습니다.`(그대로) ② `잘 먹고 잘 자고 <em>좋은 아침(굿모닝)</em>을 맞이하길 바라는 마음으로 2003년에 <em>문을 열었습니다</em>.` ③ `늘 <em>한마음 한뜻으로</em> 우리 아이 <em>평생을</em> 지키겠습니다.` ④ 기존 `2027년에도 우리 아이들 <em>스무 살까지</em> 진심을 다해 곁을 지키겠습니다.` ⑤ `2027년 새해 복 많이 받으세요.`(bless). 기존 2번 줄 끝 `진심으로` → `마음으로 2003년에 문을 열었습니다.` 로 이어 받고, 3번째 줄에 새 다짐, 기존 2027 다짐·새해 인사는 그대로.
  - **5개 국어 편지**(i18n): EN `Wishing them good meals, good sleep and a <em>good morning</em> — with that wish in our hearts, we opened our doors in 2003.` / `Always with <em>one heart and one mind</em>, we will protect your pet's <em>whole life</em>.` · ZH `怀着愿它们吃得好、睡得好、迎来每一个<em>美好早晨（Good&nbsp;Morning）</em>的这份心愿，我们于2003年开启了大门。` / `我们将始终<em>同心同德</em>，守护宝贝的<em>一生</em>。` · JA `よく食べ、よく眠り、<em>よい朝（Good&nbsp;Morning）</em>を迎えられますようにという想いを胸に、2003年に扉を開きました。` / `これからも<em>同じ心で</em>、大切な家族の<em>一生</em>を守っていきます。` · TH `ด้วย<em>ความตั้งใจ</em>ที่อยากให้พวกเขากินอิ่ม นอนหลับ และตื่นมารับ<em>เช้าที่ดี (Good&nbsp;Morning)</em> เราเปิดประตูต้อนรับในปี 2003` / `ด้วยใจที่เป็นหนึ่งเดียวเสมอ <em>เราจะดูแลชีวิตของลูก ๆ ไปตลอดไป</em>` — 기존 2027 다짐·새해 인사는 각 언어 `finLine4`·`finLine5` 로 이동.
  - **목소리 제거(v11)**: `assets/heejin-voice.mp3` 삭제 · `<audio id="heejinVoice">` `src` 비움(`preload="none"`) · `#finVoice` `▶ 인사·목소리 듣기` 버튼 삭제(마무리 버튼 3개) · `hasFinVoice()` 추가 — 타이핑이 끝나면 `bgmHold=false → finSwellBgm()` 으로 배경음만 0→0.82 스웰(약 2초) 후 친필 사인·마무리. 음성이 없으면 `finPlayVoice`·`finRetryVoice`·`finWarmVideo` 모두 건너뜀.
  - **슬라이드쇼 ‹ / › 화살표**: `#ssPrev`·`#ssNext` — `.ss-arrow`(42×56, 좌우 8px, `top:50%`, 반투명 알약, 글자 30px `‹` `›`), `body[data-mode="run"]` 일 때만 보임(opacity 1·pointer-events auto). 클릭은 기존 `#btnPrev`·`#btnNext` 와 같은 동작(재생·일시정지 모두), 스와이프 터치 제외 목록에 `.ss-arrow` 추가. 하단 `◀ ❚❚ ▶ ↺`·스와이프·`0.4s`·스크럽 그대로.
  - **길천사들 사진 갤러리**: 영상 카드(`</figure>`) 바로 아래·`2027 새해 인사 보기 →` 위에 `#scGal` — 캡션 `길천사들 사진 8장 · 눌러서 크게 보기` + 2열 정사각 그리드 8장(`.sc-shot`, `photos/57~64.jpg?v=1`, `object-fit:cover`). 탭하면 라이트박스 `#scLb`(사진·캡션·`n / 8`·`✕`·`‹` `›`, 배경 탭·Esc 닫기, 열려 있는 동안 `body.lb-open` 스크롤 잠금, 사진을 누르면 자동 넘김 `scCancelAuto()`). 캡션은 기존 `SC1~SC8` 번역(PHOTO) 그대로 5개 국어, 신규 키 `scGalAria·scGalCap·scLbAria·scLbClose`.
  - **길냥이 영상 6초**: `streetcats-video.mp4?v=2` — 원본 9.433초(720×1280·30fps·무음)에서 앞 6.000초(180프레임)만 `ffmpeg -t 6 -c:v libx264 -preset slow -crf 23 -pix_fmt yuv420p -an -movflags +faststart`, 1,390,959B md5 `ac7d8adf8232f7fc90f3ddf34fdeefa2`(첫 프레임 원본과 동일, 6초 지점 치즈가 손끝 간식 먹는 장면). 캡션 `· 6초` / `6 seconds` / `6 秒` / `6秒` / `6 วินาที`, `aria-label` 도 6초, 자동 넘김 타이머 `10600 → 7200ms`.
  - **캐시 버스트**: `i18n.js?v=4 → ?v=5`, 영상 `streetcats-video.mp4?v=2`.
- **newyear-2027/i18n.js** (94,376B, md5 `60505d75e16f0120b04902bf9a550def`, `work/gmp_newyear_2027_i18n/build_i18n.py` 재빌드 · `i18n_data.py` md5 `775f0281078b4d6a64538943d92b4238`): `finLine1~5`(4개 국어) · `scVideoAria`·`scCap` 6초 · 신규 `scGalAria·scGalCap·scLbAria·scLbClose`(4개 국어 각 4) · BINDS: `.fin-line:nth-child(5)` 추가, `#ssPrev`·`#ssNext`(prevAria·nextAria) · `#scGal`·`.sc-gal-cap`·`#scLb`·`#scLbClose`·`#scLbPrev`·`#scLbNext` 추가, `#finVoice` 제거.
- **검증(로컬 390×844 dsf2)**: 피날레 done 5개 국어 `scrollHeight 844 = clientHeight 844`(스크롤 0) · `scrollWidth 390 = innerWidth 390` · 콘솔 에러 0 · 목소리 버튼 없음·`audio.src` null · 타이핑 후 BGM 0→0.82(2초 스웰) · 슬라이드쇼 화살표 `‹`·`›` opacity 1·클릭 2→3→4→3 장, 일시정지 중에도 3→4 · 360폭도 넘침 0 · 갤러리 8장(정사각 169px) · 라이트박스 4/8→5/8→3/8·닫기 · 언어 토글(ja)로 갤러리 캡션·aria·영상 캡션 즉시 번역·6초 확인 · 영상 duration 6.
- **라이브 검증(2027-01-02 10:5x KST, `?cb=ts`)**: Pages `built` · `newyear-2027/index.html` 158,640B md5 `408b539afb4f7223310135e6034169e3` = 로컬 · `i18n.js?v=5` 94,376B md5 `60505d75e16f0120b04902bf9a550def` · `streetcats-video.mp4?v=2` 1,390,959B md5 `ac7d8adf8232f7fc90f3ddf34fdeefa2` 모두 HTTP 200 · `assets/heejin-voice.mp3` 404(삭제 확인) · `is.gd/uEC2O7` → 301 `newyear-2027/`. 5개 국어 피날레 done 도달·스크롤 0·에러 0 · 라이브 화살표 보임(prev 8,394 42×56 · next 340,394) 클릭 2→3→2장 · 영상 6초·갤러리 8장·라이트박스 1/8.
- 검수 스크린샷: `downloads/newyear2027_finale_2003_kr.png`(390×844@2x) · `downloads/newyear2027_streetcats_gallery_kr.png`(390×1500@2x — 영상+사진 8장+버튼) · `downloads/newyear2027_arrows_kr.png`(슬라이드쇼 `‹` `›`).
- 커밋 `dc1edc8`(gh-pages `194f104`) → 이 기록 커밋. 작업 폴더 `work/newyear2027_finale2003/`(백업 `index.before.html`·`i18n.before.js`·`i18n_data.before.py`·`build_i18n.before.py`, 패치 `patch_index.py`·`patch_i18n.py`, 검수 `qa_measure.py`·`qa_ux2.py`·`qa_bgm.py`·`qa_lang360.py`·`qa_live_final.py`).

## newyear-2027 15차 — 병원 카드 순서(해마루→미금 리즌→오리 리더스) · #streetCats 1안 5개 국어 · 피날레 v3(3·2·1 카운트다운 → 해 속 부부 사진 → 느린 타자기 → 1번 음성 슬롯 → 장봉환 · 유희진 드림) · 좌우 스와이프 · 0.4s 속도 · 진행 바 — 2027-01-02 09:4x

- 계기(부원장님 01-02 아침): ① 응급/휴진 연계 병원 카드 3개 순서를 **1. 해마루 → 2. 미금 리즌 → 3. 오리 리더스**로. ② `#streetCats` 리드 문구 **1안 확정**(5개 국어, 4줄 2문단). ③ 병원 카드에도 개인 카드(`adieu-2026-jeju/newyear-2027-card`)와 같은 마지막 피날레: **큰 금빛 해 → 해 안 부부 사진 → 느린 타이핑(+타자기 소리) → 1번 음성 → 마지막 인사(장봉환 · 유희진 드림 + 친필 서명 + 다시 보기)**. ④ 해가 뜨기 직전 **3 · 2 · 1 카운트다운**(0.7초×3=2.1초 + 페이드 인 여유 0.65초). ⑤ 슬라이드쇼 **좌우 스와이프 · 0.4s 속도 · 진행 바(스크럽)**. ⑥ 음성은 부원장님 실녹음 대기 — 슬롯 파일 하나만 교체하면 되게 유지.
- **newyear-2027/index.html** (148,367B, md5 `8e7b287e9ffff442c6c8c0097ddbfc37`):
  - **병원 카드 순서**: `section.er-card[data-er]` 순서를 haemaru → **reason(미금 리즌)** → **leaders(오리 리더스)** 로 재배치. 카드 안 전화번호·카톡 채널(`_tImxbX`·`_pxdFdT`)·위치 링크(네이버 지도)·병원폰 `010-7997-2282`·카톡 ID `mgreason` 복사 버튼·설명·`aria-label`·`data-er` 키 전부 그대로 이동(내용 무변경). 루트 `index.html`의 응급/간단 진료 안내는 해마루→미금 리즌 2곳뿐(리더스 없음)이라 순서 충돌 없음 — 무변경.
  - **#streetCats 리드(1안, 5개 국어)**: KR `곁을 주지 않던 길천사가<br>원장님에게 다가오던 영광스러운 날입니다.<br><br>저희도 그 천사들의 용기처럼<br>2027년에도 변함없이 진심으로 함께 하겠습니다.` · EN `The glorious day a once-shy street angel / finally came close to Dr. Jang. / (blank) / Like the courage of those angels, / we too will stay with you in 2027, / with unchanging sincerity.` · ZH `曾不肯靠近的街角小天使，/ 终于走向院长的光荣一天。/ (blank) / 我们也会带着小天使们的勇气，/ 2027年，始终以不变的真心 / 一路相伴。` · JA `なかなか心を開かなかった路地の天使が、/ 院長に歩み寄ってくれた光栄な日です。/ (blank) / 私たちもその天使たちの勇気のように、/ 2027年も変わらず真心を込めて / 寄り添ってまいります。` · TH `วันอันน่าภาคภูมิใจที่เทวดาน้อยริมถนนผู้ไม่เคยเข้าใกล้ / ยอมเดินเข้ามาหาคุณหมอจาง / (blank) / เหมือนความกล้าของเหล่าเทวดาน้อยเหล่านั้น / ในปี 2027 เราจะยังคงอยู่เคียงข้างด้วยความจริงใจไม่เปลี่ยนแปลง`. 390px 5개 국어 모두 5줄(빈 줄 1) 정확, 단어 중간 잘림 0 · `.sc-lede` 넘침 0.
  - **피날레 v3** (`#finale`):
    - ① `#finCount` — 금빛 숫자 `3 → 2 → 1` (`fcNumPop` 700ms·`fcNumPop` 0.58→1.06→1→0.96 스케일·페이드), 아래 작은 부제 `#fcSub`(5개 국어: `2027년의 해가 곧 떠오릅니다` / `The 2027 sun is about to rise` / `2027 年的太阳即将升起` / `まもなく 2027 年の朝日が昇ります` / `อีกไม่นานพระอาทิตย์ปี 2027 ก็จะขึ้น`). 카운트 중에는 `.fin-head`·`.fin-rule` 숨김. **prefers-reduced-motion 에서도 숫자가 정적으로 보였다가 해·부부 사진·타이핑으로 이어짐**(`animation:none` 오버라이드).
    - ②③ `#finScene` — 해(`.fin-sun`, `finSunRise` 2.6s)가 뜨고 그 **해 안 둥근 액자에 부부 사진** `assets/couple-sun.jpg?v=1`(720×720, `finCoupleIn` 1.7s·0.55s 지연, object-position 50% 42%)이 비침. 캡션 `.fin-scap` `2027년의 첫 해가, 두 사람 위로 떠오릅니다`(5개 국어, 개인 카드 문구 그대로). 기존 누아 20초 영상(`#finVideo`·`#finSound`·`#finVPlay`)은 피날레에서 제거(아래 누아 카드 `#nua` 는 그대로).
    - ④ 타자기 편지 — 4줄 그대로, 속도 `baseD = clamp(78, 165, 20000/total)` (**≈20초 느린 타자기**, 이전 15초) · 실제 타자기 녹음 `assets/typewriter-keys.wav` 소리 그대로.
    - ⑤ 1번 음성 — 타이핑이 끝나면 `#heejinVoice` 자동 재생(BGM `0.09`로 덕킹) → 끝나면 BGM 스웰(`0.82`). 자동 재생이 막히면 `#finVoice` `▶ 인사·목소리 듣기` 버튼이 **금빛 `urge`**로 빛나고, 첫 터치·클릭(pointerdown/touchstart/keydown) 또는 버튼으로 재생. 음소거 상태면 대기했다가 `🔊 음악` 을 켜는 순간 재생.
    - 마무리 — `#finSign` **`장봉환 · 유희진 드림`**(EN `With love, Bonghwan Jang & Heejin Yoo` / ZH `张奉焕 · 刘熙珍 敬上` / JA `チャン・ボンファン · ユ・ヒジン より` / TH `จาง บงฮวาน · ยู ฮีจิน`) + 친필 서명 2 + 버튼 `↓ 1월 진료 안내 보기` · `▶ 인사·목소리 듣기` · `링크 복사` · `↺ 다시 보기`. 390×844 `scrollHeight 844`(스크롤 0) · 가로 넘침 0 · 5개 국어 동일.
  - **음성 슬롯(교체용)**: `newyear-2027/assets/heejin-voice.mp3?v=2` — HTML 한 곳 `<audio id="heejinVoice" preload="auto" src="assets/heejin-voice.mp3?v=2">` 만 참조. **현재 임시본** = `downloads/hf_voices_20270101/hf_2_060128.mp3`(부원장님 "본인 목소리 아님" — 실녹음 대기). 임시본은 loudnorm I=-15.1/TP=-1.0 → 실측 −15.55 LUFS·TP −1.31 dBTP·44.1kHz mono 128k·3.004초·48,944B·md5 `b4a7750839b7d93442ea340587d42d87`. **교체 방법**: 새 녹음(3~4초)을 `newyear-2027/assets/heejin-voice.mp3` 로 덮어쓰고 index.html 의 `heejin-voice.mp3?v=2` → `?v=3` 한 곳만 올리면 끝.
  - **슬라이드쇼 UX**: `#stage` 에 `touchstart/touchend` 스와이프(`|dx|>40 && |dx|>|dy|*1.4`, 왼쪽=다음·오른쪽=이전, `.hud`·`.jump-bar` 에서 시작한 터치 제외, 재생·일시정지 모두 동작). 속도 버튼 `0.4s · 0.85s · 1.0s · 1.5s`(4개, 390·360 폭 한 줄). 진행 바 `#scrub`(`input[type=range]`, 금빛 트랙·썸) — 탭·드래그로 원하는 장으로 즉시 이동(일시정지면 그대로, 재생 중이면 그 장부터 계속 재생).
  - **i18n**: `newyear-2027/i18n.js` (92,140B, md5 `8550fb6e78fef6f7ae070ed5817cda27`, `work/gmp_newyear_2027_i18n/build_i18n.py` 재빌드) — 신규 키 `finCoupleCap·finCoupleAlt·finCountSub·finVoice·finSignDream·scrubAria`(en/zh/ja/th 각 6) · `scLede` 4개 국어 교체 · BINDS `#finVideo·#finVPlay·.fin-scap(finScap)` 제거 → `.fin-couple@alt·.fin-scap(finCoupleCap)·#fcSub·#finSign(finSignDream)·#finVoice·#scrub@aria` 추가. 캐시 버스트 `i18n.js?v=3` → **`?v=4`**.
  - **자산**: `assets/couple-sun.jpg`(105,102B, md5 `53a28aa457a24ddd17a37073a5c04d83`, 개인 카드 `adieu-2026-jeju/newyear-2027-card/assets/couple-sun.jpg` 그대로) · `assets/heejin-voice.mp3`(위 임시본).
- **검증(로컬 390×844 dsf2)**: 카운트 `3`(0.85s)·`2`(1.6s)·`1`(2.3s) → `rise`(sunOp 1, coupleOp 0.30→1.0) → typing → done **30.3초**(ko) · 5개 국어 모두 done 도달(en 31.5 · zh 27.3 · ja 30.9 · th 29.3초) · `scrollHeight 844` · 콘솔 에러 0 · 4xx 0 · 음성 자동재생(`currentTime 1.05s`, `playing`) → BGM 0.09 덕킹 → ended 후 0.82 스웰 → `▶ 인사·목소리 듣기` 클릭 재생 · **차단 시뮬레이션**: `urge` 금빛 버튼 + BGM 스웰 → `pointerdown` 에 재생(0.72s) · reduced-motion: 숫자 정적 표시 후 같은 흐름 완료 · 스와이프 좌(1→2)·우(2→1)·소폭(−30)·세로(−60,−120)·HUD 버튼발 무변화, 재생 중 스와이프 1→2 계속 재생 · `0.4s` 선택 시 1.5초에 3장 진행 · 스크럽 클릭 50%→33/64 · 드래그 20→80%→52/64 · 재생 중 10% 이동 후 계속 재생 · 가로 넘침 390=390·360=360 · hud-bottom 595~844.
- 검수 스크린샷: `downloads/newyear2027_clinics_reordered.png`(병원 카드 3개 순서) · `downloads/newyear2027_streetcats_v2_kr.png`(길천사 1안) · `work/newyear2027_clinics_order/`(fin_count_*.png · fin_rise_*.png · fin_couple_*.png · fin_done_*.png · fin_blocked_urge.png · ux_*.png).
- 라이브 검증(2027-01-02 09:5x KST, `?cb=ts`): `newyear-2027/index.html` 148,367B md5 `8e7b287e9ffff442c6c8c0097ddbfc37` = 로컬 일치 · `i18n.js?v=4` 92,140B md5 `8550fb6e78fef6f7ae070ed5817cda27` · `assets/couple-sun.jpg` 105,102B md5 `53a28aa457a24ddd17a37073a5c04d83` · `assets/heejin-voice.mp3?v=2` 48,944B md5 `b4a7750839b7d93442ea340587d42d87` 모두 HTTP 200·로컬 일치 · Pages `built`.
- 라이브 실측: 5개 국어 streetcats 문구 일치(390, innerB 844) · 병원 카드 순서 `haemaru→reason→leaders` · 피날레 카운트 `3` 0.97s → `done` 30.76s(스크롤 0·`scrollHeight 844`) · 음성 3.004s 자동재생→BGM 덕킹→스웰 · 스와이프 1→2→1 · `0.4s` 1→3(1.5초) · 스크럽 50% → 33/64장 · 콘솔 에러 0. 검수 스크린샷 최종본: `downloads/newyear2027_clinics_reordered.png`(780×1862, 카드 3개 전체 스티치) · `downloads/newyear2027_streetcats_v2_kr.png`(780×1688 = 390×844@2x).
- 커밋 `f47430a` → 이 기록 커밋. main = gh-pages 동기화. 작업 폴더 `work/newyear2027_clinics_order/`(백업 `index.before.html`·`i18n.before.js`·`i18n_data.before.py`, 패치 `patch_index.py`·`patch_finale.py`·`patch_ux.py`, 검수 `qa_local.py`·`qa_finale.py`·`qa_ux.py`·`qa_blocked.py`).

## newyear-2027 14차 — 길천사 리드 문구 교체(영광스러운 날 · 5개 국어) + 루트 홈 금빛 CTA를 카드 맨 위로 — 2027-01-01 15:5x

- 계기(부원장님 01-01 15:3x~15:4x): ① `#streetCats` 리드 문구를 `곁을 주지 않던 길천사가 원장님에게 다가오던 영광스러운 날입니다. / 진심으로 함께 하겠습니다.`(오타 `양광`→`영광`)로 교체, 5개 국어 함께 · 캐시 버스트 `?v=3`. ② 실제 모바일 캡처에 화살표 — 루트 홈 `.ny-cta` 금빛 버튼을 카드 맨 아래에서 **카드 맨 위(배지 바로 아래)**로.
- **`newyear-2027/index.html`** (140,726B, md5 `24006c8dc01beb8add3d6e082fa56458`): `<p class="sc-lede">` 한국어 원문 교체(3줄: `곁을 주지 않던 길천사가` / `원장님에게 다가오던 영광스러운 날입니다.` / `진심으로 함께 하겠습니다.`) · `i18n.js?v=2` → **`?v=3`**. 그 밖 전부 무변경.
- **`newyear-2027/i18n.js`** (89,578B, md5 `8ed1a0a2550193fd34de91ee03c540a4`, `work/gmp_newyear_2027_i18n/build_i18n.py` 재빌드 · `i18n_data.py` md5 `2317adf5f8286a2454b0d8b19d75216d`): 바뀐 키는 `T[en·zh·ja·th].scLede` 4개뿐(diff 확인).
  - EN `The glorious day a once-shy street angel / finally came close to Dr. Jang. / We will stay with them with all our sincerity.`
  - 中文 `曾不肯靠近的街角小天使，/ 终于走向院长的光荣一天。/ 我们将以真心相伴。`
  - 日本語 `なかなか心を開かなかった路地の天使が、/ 院長に歩み寄ってくれた光栄な日です。/ これからも真心を込めて寄り添います。`
  - ไทย `วันอันน่าภาคภูมิใจที่เทวดาน้อยริมถนนผู้ไม่เคยเข้าใกล้ / ยอมเดินเข้ามาหาคุณหมอจาง / เราจะอยู่เคียงข้างด้วยความจริงใจ`
  - 줄바꿈은 390·360·320·1440px 실측으로 덩어리(문장구)가 한 줄에 들어가는 자리에 `<br>`로 직접 지정(단어 중간 잘림 `날입니다.`·`歩み/寄って`·`เข้า/มาหา` 제거).
- **루트 `index.html`** (196,576B, md5 `d792b2d8ad51f1e18388b9889e84f0e6`): `.ny-cta`(`✨ 2027 새해 인사 · 영상 보기 →`, `newyear-2027/`)를 `.ny-side .ny-more` 맨 아래에서 → **`.ny-main`의 `.ny-top` 배지 바로 아래·`.ny-greet` 바로 위**로 이동. `.ny-main .ny-cta{margin-top:10px}` 한 줄 추가 · `.ny-sub`(`#care`)는 카드 맨 아래 그대로. 390×844 스크롤 0에서 CTA y 721~771(뷰포트 안), 360×780·412×915도 뷰포트 안 · 데스크톱(1440) 왼쪽 칼럼 위 금빛 알약.
  - 보존: 카드 안 문구·수치 100%(`4일(월)·5일(화) 정상 진료`, `18일(월)`, `휴진: 6(수)·11~13일/목~일 정기`, `월~목 9~6시(점심 1~2시)`, `24시간 무인 키오스크`, 응급 `031-781-2992`·`031-718-2282`) · 링크 `newyear-2027/` · `#care` · tel 2곳 그대로.
- 검증(로컬 390×844@2x · 360·320·1440): 5개 국어 HTTP 200 · 콘솔 에러 0 · pageerror 0 · 4xx 0 · 가로 넘침 0 · `.sc-lede` 5개 국어 모두 3줄(zh 포함) 단어 중간 잘림 없음 · 루트 홈 콘솔 에러 0 · CTA 배지 위/인사말 아래 순서 확인.
- 검수 스크린샷: `downloads/newyear2027_streetcats_quote_kr.png` · `downloads/gmp_home_newyear_cta_top_kr.png`.
- 작업 폴더 `work/newyear2027_quote/`(전/후 백업 `index.before.html`·`i18n.before.js`·`i18n_data.before.py`·`index.home_before.html`, `qa_local.py`·`qa_home.py`·`langs_shots.py`).
- 커밋 `4afc4d7` → 기록 · main = gh-pages 동기화. 라이브 md5 로컬 일치 · 5개 국어 HTTP 200 · 콘솔 에러 0.

## newyear-2027 13차 — 길천사 소챕터(#finale 바로 앞) + 포스터 퀵버튼 4개 · 루트 홈 새해 인사 금빛 CTA — 2027-01-01 15:4x

- 계기(부원장님 01-01 14:5x~15:0x): 길천사 사진 8장+영상 1개를 "슬라이드 맨 뒤 `#finale` 바로 직전 따뜻한 소챕터(5개 국어)"로 추가 · "영상 안 보는 사람도 있으니 저기 메인(포스터)에도 클릭할 수 있게 — 상비약이랑 소개랑…" · 루트 홈 "새해 인사보기가 더 잘 보였으면".
- **자산(중복 1장 제거, 고유 8장 + 영상 1개)**: `attachments/2027-01-01/` → `photos/57~64.jpg`(긴 변 1280px, progressive JPEG 133~268KB) · 영상 `attachments/2027-01-01/temp_1798782666101…mp4`(1280×720 회전 -90 → 세로 720×1280, 9.46초, 4.27MB) → **`newyear-2027/streetcats-video.mp4`**(720×1280, 9.43초, 1,520,358B, md5 `04ccb1e8d73271145a7991ad60b31689`, H.264 High@4.0 crf29, **+faststart**, **무음 -an**, 1.45MB) · 포스터 `streetcats-video-poster.jpg`(720×1280, 121,408B, 2.0초 컷).
  - `1000100921…jpg` = `temp_1798783056242…3b94b4d9…jpg` (md5 `ac14a888…` 동일) **중복 1장 제거** → 고유 8장 전부 사용.
  - 57 치즈 냥이집(`1000100921`) · 58 조용히 챙겨 온 한 끼 · 59 바위 위 아이도 한입 · 60 한 봉지 더 챙겨 와서 · 61 간식까지 손끝에서 · 62 손끝에 앞발을 얹고 · 63 눈높이를 맞추고(대표 베스트 컷) · 64 길 따라 졸졸, 작은 발걸음(마무리 베스트 컷). `when` = `길천사들`.
- **`newyear-2027/index.html`** (140,734B, md5 `b9cff59eab9ad38c83310be39b35f7a0`):
  - DATA 사진 **56 → 64장**(기존 56장·`30.jpg?v=2` 그대로) · `hudCount` `1 / 64장` · `p-note` `사진 64장`.
  - **`#streetCats`**(`<section class="streetcats">`, `z-index:7`, `#finale` 바로 앞): 키커 `GOODMORNING PET · 길천사들` · 소제목 **`말없는 자리에서도, 길천사들 곁을 지키던 날들`** · 리드 `아침이면 어김없이 그 자리에 있던 아이들. 눈높이를 맞추고, 조용히 한 끼를 챙겨 온 손길을 담았습니다.` · 9:16 영상 카드(금빛 프레임) + 캡션 `냥이집 앞 치즈 아이, 손끝의 간식 한입 · 9초` + `잠시 후 새해 인사로 이어집니다` + 버튼 `2027 새해 인사 보기 →` / `↺ 사진 처음부터 보기`.
  - 흐름: 마지막 사진(64) → `endSequence` → **`showStreetCats(true)`**(영상 자동재생 muted loop, 10.6초 뒤 `#finale` 자동) → `showFinale()`. 영상·화면을 만지거나 `scVPlay`·`scAgain`·`scGo` 를 누르면 자동 넘김 취소(그 뒤엔 버튼으로). `showFinale()`·`startPlay()` 진입 시 `hideStreetCats()`. `body[data-mode="streetcats"]` 언어 바 스타일 = finale 와 동일(좌상단 금빛).
  - 영상 태그: `muted loop playsinline controls preload="metadata"` + 커스텀 ▶ 오버레이(`.sc-vplay`, 일시정지일 때만).
  - **포스터 퀵 점프 알약 버튼 2×2**(`#posterQuick` `.pq`): `🌅 새해 인사`(→`#finale`) · `📅 휴진 안내`(→`#january`) · `💊 상비약 신청`(→`#med`) · `🐾 병원·길천사`(→`#streetCats`). 기존 `↓ 1월 진료·휴진 안내 바로 보기` 밑줄 링크(`#btnNoticeTop`) 대체. 넷 다 **슬라이드쇼 시작 없이** 이동(`stopPropagation` + 포스터 클릭 핸들러에서 `.pq` 제외). 390×844 첫 화면: 제목~원형~음악 버튼~4버튼~p-note 모두 한 화면(y 54~685, 강아지·고양이 755).
  - `i18n.js?v=1` → **`?v=2`** 캐시 버스트(12차 방문자의 옛 i18n.js 캐시로 새 문구가 한국어로만 보이는 것 방지).
  - 기존 보존: `is.gd/uEC2O7` · `og-image.jpg?v=7` · 5개 국어 언어 토글 · `#finale` 시퀀스(해→누아 20초→타자기+CC0 소리→`장봉환 · 유희진`) · `↓` 금빛 큐 · 3단 퀵 점프(새해인사·휴진안내·상비약신청) · 1월 휴진·응급·키오스크 문구 전부.
- **`newyear-2027/i18n.js`** (89,571B, md5 `c02c82b63ae73fd8b117d26028a5519d`, `work/gmp_newyear_2027_i18n/build_i18n.py` 재빌드 · `i18n_data.py` 수정): `T[en·zh·ja·th]` 에 `pqAria·pqFinale·pqJan·pqMed·pqCats·scAria·scKicker·scH·scLede·scVideoAria·scVPlay·scVPlayAria·scCap·scNote·scGo·scAgain` 16키 추가(전 언어 149키) · `PHOTO[en·zh·ja·th]` 에 `SC1~SC8` 캡션 추가 · `hudCount`/`hudCount1`/`pNote` 56→64 · `BINDS` 133→148(=`#btnNoticeTop` 제거 + 신규 16; `.pq` · `#pqFinale .pq-l` · `.sc-head span:not(.k-since)` · `.sc-h`(html) · `.sc-lede`(html) · `#scVideo`@aria-label · `#scVPlay`@aria-label · `#scVPlay span` · `.sc-cap` · `#scNote` · `#scGo` · `#scAgain` · `#streetCats`@aria-label) · 기존 키 값 변경은 `56→64` 3종뿐(구 i18n.js 와 diff 확인).
  - 용어 통일: 길천사들 = EN Street angels / 中文 街角天使 / 日本語 路地の天使 / ไทย เทวดาน้อยริมถนน · 치즈 아이 = ginger cat / 橘猫 / 茶トラ / เจ้าแมวส้ม.
- **루트 `index.html`** (196,544B, md5 `82ef72573fb6d9ce170db49edd936893`): `.ny-card` 의 작은 밑줄 링크 `2027 새해 인사 보기 →` → **금빛 둥근 CTA 버튼** `.ny-cta` — 문구 **`✨ 2027 새해 인사 · 영상 보기 →`**, 배경 `#fcedbe→#f5dc93→#ebc86d` 그라데이션, 버건디(`#54101a`) 볼드, 입체 그림자+안쪽 링. 링크 `newyear-2027/` 그대로. `휴진 기간 물품 구입 · 24시 키오스크 안내 →`(`#care`)는 CTA 바로 아래 `.ny-sub` 보조 링크. 390px 모바일 CTA 325×49px · 카드 359×441px · 1440px 데스크톱은 오른쪽 칼럼에 그대로. 문구·수치 100% 보존(1/4(월)·5(화) 정상진료, 6(수)·11~13일, 18(월), 서현 해마루 031-781-2992, 미금 리즌 031-718-2282, 23년·21,425건·19,617건 카운터 등 코드 무변경).
- 검증(로컬 390×844@2x · 1440×900): 5개 국어 전부 HTTP 200 · 콘솔 에러 0 · pageerror 0 · 4xx 0 · 가로 넘침 0(390) · **사진 64/64 로드**(`bad=[]`) · `streetcats-video.mp4` 720×1280 9.43초 loop·muted·controls·playsinline · 자동재생 됨 · 소챕터 내용 높이 844 이내(스크롤 없음) · 포스터 퀵버튼 4개 동작(새해인사→finale, 휴진안내→`#january` top 54, 상비약신청→`#med` top 54, 병원·길천사→streetcats) · 슬라이드 56→64 컷 순서·캡션 일치 · 64컷 끝 → 소챕터(자동, `잠시 후 새해 인사로 이어집니다`) → 10.6초 뒤 `#finale` · `og-image.jpg?v=7` · `is.gd/uEC2O7` · 3단 퀵 점프 그대로 · 루트 홈 콘솔 에러 0·CTA 링크 `newyear-2027/` · `#care` 링크 유지.
- 검수 스크린샷: `downloads/newyear2027_poster_quickbtns_kr.png`(포스터 퀵버튼 4개) · `downloads/newyear2027_streetcats_kr.png`(길천사 4컷 몽타주: 사진 57·63·64 + 영상 카드) · `downloads/gmp_home_newyear_cta_kr.png`(루트 홈 붉은 카드 전체 + 금빛 CTA). 작업 폴더 `work/newyear2027_streetcats/` · `work/gmp_newyear_2027_i18n/`(`i18n_data.py` · `build_i18n.py` · 백업 `i18n_data.v12_backup.py` · `i18n.v12_backup.js`).
- 커밋 `233de6b` → 기록 `80b4a14` → `i18n.js?v=2` 캐시 버스트 커밋. main = gh-pages 동기화. 라이브 md5 로컬 일치 · `is.gd/uEC2O7` 301 → 라이브 유지 · 라이브 5개 국어 검증 통과.

## newyear-2027 12차 — 5개 국어(한국어 · English · 中文 · 日本語 · ไทย) 배포 — 2027-01-01 15:0x

- 계기(부원장님 01-01 14:1x): "보호자용도 영어 일어 중국어 태국어 넣어줘".
- **방식**: 기존 `newyear-2027/index.html` 한 장에 `?lang=en|zh|ja|th` + 상단 슬림 언어 바(`#langSw` — `한국어 · EN · 中文 · 日本語 · ไทย`) — 56장·영상·WAV 중복 업로드 없음. 기존 단축주소 **`is.gd/uEC2O7` 무변경**(기본 한국어, 주소 변경 없음). 언어를 누르면 그 자리에서 전체 문구가 즉시 교체되고 주소창 `?lang=` 도 갱신(한국어로 되돌리면 파라미터 제거). is.gd 는 쿼리를 넘기지 않아 언어별 복사 링크는 라이브 원주소(`https://t01051327575-bit.github.io/goodmorningpet-home/newyear-2027/?lang=en|zh|ja|th`)로 복사(한국어는 `https://is.gd/uEC2O7`).
- **`newyear-2027/i18n.js` 신규**(81,638B, md5 `fb9dbeb7f589ca4cf4fd6df9000337a4`): 번역 사전 `T[ko·en·zh·ja·th]` + 사진 56장 캡션(when·cap)×4개 언어(`PHOTO`) + `BINDS` 116개 DOM 바인딩(text·html·aria-label·alt·data-html) + `window.NYI18N`. 한국어 원문은 HTML 이 원본 — 로드 시 보관했다가 `ko` 로 되돌림. `ny-lang` 이벤트로 캡션·편지·토스트 즉시 갱신.
- **`index.html`**(129,307B, md5 `7967f44d307184387cbc0fb4eb68a050`): ① Google Fonts 에 `Noto Serif/Sans SC·JP·Thai` 추가 + `html[lang]` 별 폰트 변수(태국어 `letter-spacing:0`·`line-height:1.85`, ja/zh `word-break:normal`) ② `.langsw` CSS — 포스터=크림 알약 / 슬라이드=짙은 알약·`.tl-meta` 50px 아래로 / `#finale`=좌상단 금빛 활성(`#finBgm`·`bgm-float` 과 겹침 없음) / `body.scrolled`(안내 영역)=상단 시트, `#january,#med{scroll-margin-top:54px}` ③ 언어 바 HTML ④ 응급 카드 `data-er="haemaru|leaders|reason"` ⑤ `i18n.js?v=1` 로드 + `I18N` 훅 18곳(캡션·개수·토글 aria·BGM·소리·상비약 CTA·토스트·링크 복사) ⑥ `#finale` 타자기 → **`Intl.Segmenter(grapheme)` 글자소 단위**(언어별 총 타자 시간 ≈15초, `baseD = clamp(52,116, 15000/totalG)`) ⑦ `body[data-mode=poster|run|finale]`·`body.scrolled` ⑧ 태국어 `Good Morning` 은 `&nbsp;` 로 묶어 단어 중간 줄바꿈 방지.
- **번역 범위**: 포스터·상단 HUD·퀵 점프 3버튼·`#finale` 편지 4줄·`↓` 스크롤 안내·새해 인사 카드·누아 카드·1월 진료·휴진 안내·상비약 8칩+카톡 CTA+토스트·물품 구입(키오스크)·응급/간단 진료 3곳(이름·전화 aria·카톡·위치·주소)·바로가기·푸터·토스트·문서 제목 — 4개 국어 전부. 브랜드 철학(진심 / 평생 주치의 / 스무 살까지 / 좋은 아침) 살림. zh 간체, ja です・ます체, 기관·인명 표기는 개인 카드와 통일(张奉焕院长·刘熙珍副院长 / チャン・ボンファン院長・ユ・ヒジン副院長 / จาง บงฮวาน·ยู ฮีจิน / Bonghwan Jang·Heejin Yoo).
- **한국어 원문·수치 100% 보존**: 1/4(월)·5(화) 정상진료 / 1/6(수)·1/11(월)~13(수) 해외학회 휴진 / 1/18(월) 재진료 / 031-781-2992·031-711-8275·031-718-2282·010-7997-2282 / mgreason / 09~18시·13:00~14:00·24시간 무인 키오스크·365일 24시간. 5개 언어 모두에서 날짜·전화번호 토큰 일치 확인. **ko 화면 텍스트는 패치 전과 106줄 100% 동일**(언어 바 9줄 제외). 카톡으로 복사되는 상비약 요청 문구는 병원에서 바로 읽도록 한국어 그대로(각 언어 안내 문구에 명시). `og:*` 메타·`og-image.jpg?v=7`·제목·설명 원문 그대로.
- 검증(로컬 390×844@2x · 1440×900, 5개 언어 전부): HTTP 200 · 콘솔 에러 0 · pageerror 0 · 4xx 0 · 가로 넘침 0 · 사진 **56/56**(`30.jpg?v=2` 포함) · `og-image.jpg?v=7`·`sig-yoo-name.png`·`sig-jang.png`·`face-*.jpg`·`typewriter-keys.wav`·`nua-morning-v4.mp4`·`bgm.mp3`·`landing.jpg?v=1` 모두 200 · `#finale` 완료 시 overflow 0·금빛 `↓` cue 표시 · **글자소 경계 위반 0**(active samples ko 1,231 · en 1,299 · zh 1,061 · ja 1,317 · th 1,143 — 태국어 성조·모음 포함) · 타이핑 완료 16.3~20.2초 · 언어 토글 클릭 시 `?lang=` 갱신·`ko` 되돌림·캡션/편지/토스트/버튼 라벨 즉시 교체·포스터에서 언어 버튼을 눌러도 재생 시작 안 됨 · 복사 링크 ko=`https://is.gd/uEC2O7` / 그 외=`…?lang=xx`.
- 검수 스크린샷(390×844@2x 3컷 몽타주: 포스터｜1월 휴진·상비약｜`#finale` 편지): `downloads/newyear2027_lang_en.png` · `downloads/newyear2027_lang_ja.png` · `downloads/newyear2027_lang_th.png` (+ `newyear2027_lang_zh.png`·`newyear2027_lang_ko.png`). 작업 폴더 `work/gmp_newyear_2027_i18n/`(`i18n_data.py`·`build_i18n.py`·`patch_index.py`·`qa_all.py`·`final_shots.py`·`test_extras.py`·`index.v11_backup.html`·`shots/`·`final/`).
- 커밋 `665e646` → 이 기록 커밋. main = gh-pages 동기화. 라이브 `index.html`·`i18n.js` md5 로컬 일치, `is.gd/uEC2O7` 301 → 라이브 유지.

## newyear-2027 11차 — #finale 시네마틱(해 뜨기 → 해 속 누아 영상 → 타자기 편지 → 사인) · 사인 정렬(유희진 곡선 사인 제거·이름 3글자) · 12/56 사진 재처리 · 슬라이드 퀵 점프 3버튼 · 금빛 스크롤 안내 — 2027-01-01 13:5x

- 계기(부원장님 01-01 13:1x~13:4x): #finale 캡처와 함께 "사인 높이를 맞추자 · 영상이 끝나면 타자기 소리 …" / "12/56 화면이 너무 이상해 살짝 보이게" / "#finale 밑에 저 내용이 있다는 걸 잘 모를 것 같아" / "슬라이드 하단에 새해인사·휴진안내·상비약신청 버튼" / "유희진 이름 옆 큰 곡선 사인 빼고" / "타이핑 더 느리게 · 소리 더 크게(실제 타자기 녹음)".
- **#finale 시퀀스**(`startFinaleSequence`): ① BGM 0.6초 페이드아웃→일시정지 ② 큰 해(금빛 원반, 1.8초, 산 뒤에서 솟음) ③ 해 안 원형 프레임에 `nua-morning-v4.mp4` 20초(소리 자동재생 시도 → 차단 시 음소거 자동재생 + 큰 `🔊 소리 켜기` → 그것도 막히면 `▶ 누아 영상 보기`, `건너뛰기 · 편지 바로 보기 →`) ④ ended/건너뛰기 → Web Audio 실제 타자기 녹음(CC0 BigSoundBank Hermes Precisa 305, `assets/typewriter-keys.wav` 키 타격 18+스페이스 1 스프라이트 3.99초)로 4줄 타이핑(≈115ms/글자·줄바꿈 640ms, 총 ~17.8초) ⑤ 완료 → 사인·원형 사진·버튼 페이드인 + BGM 0.82 스웰(1.9초). `prefers-reduced-motion` → 즉시 최종 상태.
- **사인 정렬**: 유희진 곡선(플러리시) 제거한 이름 3글자 자산 `assets/sig-yoo-name.png`·`sig-yoo-name-ink.png`(313×145, 774×354에서 x0~313·y82~227 크롭) → 장 24px ↔ 유 24.6px(잉크 높이 23.56 ↔ 23.58px, 상·하단 ±0.2px) 가운데 정렬. 캡션 `장봉환 · 유희진`(greet-card 22 ↔ 22.5px·데스크톱 30 ↔ 30.7px).
- **사진 12/56**(`photos/30.jpg`, X9 접수 데스크): 원본 `attachments/2026-12-31/1000100542-…jpg`에서 재처리 — 모니터 유리는 베젤 안쪽·머리 제외 마스크로 디포커스(k10 다운샘플→업샘플+가우시안 3.0+글로우 7%), 노트북 화면 약한 블러(σ2.6), 머리는 뒤통수뿐이라 σ1.4만. `?v=2` 캐시 버스트. 미리보기 `downloads/newyear2027_photo12_fixed.jpg`.
- **금빛 스크롤 안내**: `#finale` 완료 후 화면 하단 고정 `↓ 아래에 1월 진료·휴진 · 응급 안내가 있어요` + 원형 `↓`(바운스·링 펄스) → 탭 시 `#january`; 아래로 스크롤하면 페이드아웃, 맨 위로 오면 복귀; reduced-motion 정적.
- **슬라이드 퀵 점프**: `.jump-bar`(새해인사→#finale 즉시 시퀀스 · 휴진안내→#january · 상비약신청→#med) — 390px 한 줄(79~311px, y 797~829), 휴진안내·상비약신청은 슬라이드 일시정지 후 이동.
- 아래 누아 카드: 자동재생 제거(▶ 재생) · #finale 시퀀스 시작 시 정지(중복 재생 방지).
- 검수(로컬 390×844): 콘솔 0·pageerror 0·4xx 0·가로 넘침 0 · 56장 · OG `?v=7` · `is.gd/uEC2O7` 유지 · 퀵 점프 3종 top 14 · cue 탭 → #january 14 · 다시보기 → 재진입 시퀀스 재생 · reduced-motion 즉시 완료. 스크린샷 `downloads/newyear2027_finale_nua_sun.png` · `downloads/newyear2027_finale_typing_done.png`.

## newyear-2027 8차 — OG v7(제주 창가 두 분이 서로 마주 보며 웃는 커플 컷) — 2026-12-31 16:0x

- 계기(부원장님 12-31 15:5x): v6(정면 미소) 대신 눈검수 끝낸 2번 컷 — **서로 마주 보며 웃는 커플 컷**으로 교체 지시.
- **og-image.jpg v7** = `downloads/gmp_newyear_2027_og_couple_v6_gaze.jpg`(1200×630, 166,950B, md5 `6ae4838e2317c43a01549783acb875cd`) 원본 그대로 복사 → `newyear-2027/og-image.jpg` · `work/gmp_newyear_2027/site/og-image.jpg`. v6 디자인(딥 버건디 배경 · 금빛 아치 프레임·크림 매트 · 황금 일출/언덕 · 발바닥 3 · 별 3 · 문구 전부) 유지, 아치 안 사진만 제주 창가에서 서로 마주 보며 웃는 두 분(웜 모노톤 흑백).
- **index.html**: `og:image`·`og:image:secure_url`·`twitter:image` **`?v=6` → `?v=7`** (3곳). 다른 HTML·문구·사진·사인·`is.gd/uEC2O7` 무변경.
- 커밋 `daf2ce2` → 이 기록 커밋. main = gh-pages 동기화(둘 다 `daf2ce2` 기준), Pages build `built`. `is.gd/uEC2O7` 301 → 라이브 유지.
- 라이브 검증(16:0x KST): `newyear-2027/og-image.jpg?v=7` HTTP 200 · 166,950B · md5 `6ae4838e2317c43a01549783acb875cd` = 로컬, `newyear-2027/og-image.jpg`도 동일 md5, `newyear-2027/index.html` HTTP 200 · 91,034B · md5 `a5f9955d607a5a3fccd4c5cf04acb81b` = 로컬 · `?v=7` 3곳·`?v=6` 0곳.
- 홈페이지 메인(`index.html` / `assets/img/og.jpg`)은 손대지 않음.

## newyear-2027 7차 — OG v6(제주 창가 두 분 커플·누끼 없음·웜 모노톤 흑백·아치형 골드 프레임) — 2026-12-31 15:4x

- 계기(부원장님 12-31 15:2x): "원장님 사진 이상하다 · 우리 둘이 나오는 사진으로 밤숴줘" → v5(원장님 단독 누끼, 경계 이상)를 제주 창가 두 분 커플 사진으로 교체.
- **og-image.jpg v6** (`work/gmp_newyear_2027_og_v6/build_og_v6.py`, 1200×630, 169,420B, md5 `ad5945364103422bc8c40f566485c657`): v5 디자인 100% 유지(딥 버건디 그라데이션 배경 · 4× 슈퍼샘플 금빛 아치 프레임·크림 매트 · 황금 일출/언덕 · 발바닥 3 · 별 3 · `2027 정미년(丁未年) · 붉은 양의 해` · `새해 복 많이 받으세요` · `굿모닝펫동물병원` · `SINCE 2003 · 진심으로 평생 주치의` · `▶ 눌러서 보기`). 아치 밖은 v5와 동일(우측·좌측 여백 diff 0).
  - 사진 `attachments/2026-12-31/1000099472-3996666d063d44e9ae1a4ada3ab32822.jpg`(제주 창가 정면 미소) — **누끼 없음**, 창틀·배경째 (347,770)–(1227,2045) 크롭 → 아치 안 비율 370:536 → 웜 모노톤(`work/kakao_red_arch/make_bw.py` `warm_mono`) → UnsharpMask. 두 분 머리·얼굴·어깨·상반신 잘림 없음.
  - 비교 참고본(배포 안 함): `downloads/gmp_newyear_2027_og_couple_v6_gaze.jpg` — `…1000099473…`(서로 마주 보며 웃는) 크롭 (305,690)–(1235,2037), md5 `6ae4838e2317c43a01549783acb875cd`.
  - 정본 `downloads/gmp_newyear_2027_og_couple_v6_front.jpg` = `newyear-2027/og-image.jpg` = `work/gmp_newyear_2027/site/og-image.jpg`.
- **index.html**: `og:image`·`og:image:secure_url`·`twitter:image` **`?v=5` → `?v=6`** (3곳). 다른 HTML·사진·사인·`is.gd/uEC2O7` 무변경.
- 커밋 `fea993c` → 이 기록 커밋. main = gh-pages 동기화. `is.gd/uEC2O7` 301 → 라이브 유지.
- 라이브 검증(15:4x KST): `newyear-2027/og-image.jpg` HTTP 200 · md5 `ad5945364103422bc8c40f566485c657`(169,420B) = 로컬, `newyear-2027/index.html` md5 `468ee81d313d02f529c3a3614a73afa9`(91,034B) = 로컬 · `?v=6` 3곳. Pages build `built`(fea993c).
- 홈페이지 메인(`index.html` / `assets/img/og.jpg` = 매월 자동 교체 브랜드 카드, 12월 와인색 md5 `11d280995994230dad3b23db21f4abd6`)은 변경 없음. `.github/workflows/monthly-thumbnail.yml`이 1/1 00:07 KST에 `og/og-01.jpg`로 자동 교체.
- 작업 폴더: `work/gmp_newyear_2027_og_v6/` (`og_v6_lib.py` · `build_og_v6.py` · `thumb_check.png` · `sheet_front.jpg`/`sheet_gaze.jpg` · `cand_F5.jpg`/`cand_G5.jpg`).

## newyear-2027 6차 — 두 분 친필 사인 + 엔딩 원형 사진 2장 · 오픈 수술실 「처치 중」 · OG v5(아치형 창문 + 활짝 웃는 원장님·웜 모노톤) — 2026-12-31 15:2x

- 계기(부원장님 12-31 14:4x): "원장님 실장님 사인이 모두 들어갔으면 좋겠어 우리가 만들 것들에 모두" · "병원용으로 만든 거랑 내 개인용에도 사인 넣어줘". 추가 지시: 엔딩 `2027년 새해 복 많이 받으세요` 아래에 **두 분 얼굴 작은 원형 사진 2개**(`object-fit:cover; object-position:top center`), 390×844 한 화면에 bless·사진·사인·버튼 3개. 이어서 카톡 OG 썸네일을 `?v=5` **아치형 창문 프레임 + 활짝 웃으시는 원장님**으로 교체(배경·문구·금빛 발바닥 3·별 3 유지), "개인톡에 넣은 것처럼 흑백이 더 멋져" → **웜 모노톤**. 마지막으로 오픈 수술실 캡션 "수술중 아니고 처치중".
- 커밋 `1f631cc`(사인·원형 사진) → `73ac0f5`(처치 중 캡션·OG v5 ?v=5) → `dd53f2b`(OG 웜 모노톤) → 이 기록 커밋. main = gh-pages 동기화. `is.gd/uEC2O7` **무변경**(301 → 라이브).
- **친필 사인 자산** `newyear-2027/assets/`:
  - `sig-jang.png`·`sig-jang-ink.png` — `work_card/sig_bonghwan_trim.png`(장봉환 손글씨 127×55, 알파 4배 LANCZOS → 508×220) 잉크만 크림(246,226,198)/딥 버건디(107,15,18)로 채색, 배경 투명.
  - `sig-yoo.png`·`sig-yoo-ink.png` — `attachments/2026-12-29/원장님_사인_장봉환.png`(778×358, **눈검수 결과 파일명과 달리 유희진 손글씨+플러리시**, `희진_사인_편지크롭`과 동일 서명) → 774×354.
  - `face-jang.jpg`·`face-yoo.jpg` — `photos/02.jpg`(원장님 흰 가운 프로필) · `photos/18.jpg`(부원장님 흑백 화보)에서 얼굴 크롭(240×240) 후 **웜 톤 흑백**으로 통일.
- **index.html**: `.finale` 에 `.fin-people`(원형 사진 52px + 사인) 추가 — `2027년 새해 복 많이 받으세요` → 사진·사인(장 26px·유 40px, 같은 줄 정렬) → `굿모닝펫동물병원 · 장봉환 원장님 · 유희진 부원장님` → 버튼 3개. `.greet-card` 에는 짙은 잉크 사인 2개(`.gc-sigs`). 760px 이상은 사진 62px·사인 31/48px.
  - 캡션 정정: 27.jpg `오픈 수술실, 수술 중` → `오픈 수술실, 처치 중` · 34.jpg `「수술중」 — 오픈 수술실` → `「처치 중」 — 오픈 수술실`. DATA 내 `수술중`·`수술 중` **0건**, `처치 중` 2건. 진료 안내 문구는 손대지 않음.
  - OG: `og:image`·`og:image:secure_url`·`twitter:image` **`?v=5`**.
- **og-image.jpg v5** (`work/gmp_newyear_2027/build_og_v5.py`, 1200×630, 125,008B): 4× 슈퍼샘플 아치형 창문(외곽 64~458 · 꼭대기 34 · 아래 594) + 얇은 금빛 아치 테두리 4px·바깥 2px·안쪽 2px + 크림 매트. 사진은 `downloads/claude_assets/originals/두분_사진_시상식_826.jpg`(2026.11.26 문화대상)에서 원장님 단독 크롭 → 포토월 블루 배경 제거·크림 스튜디오 배경 → **웜 모노톤**. 오른쪽 문구·황금 일출·언덕·발바닥 3·별 3·`▶ 눌러서 보기` 유지. 결과 `downloads/gmp_newyear_2027_og_jang_v5.jpg`.
- **라이브 실측**(15:2x KST): `index.html` md5 `34499ca8c2a003881e9d13cacc1b6764`(91,034B) = 로컬, `og-image.jpg` md5 `cc2bd5e98953358dc5df49e7302c60ff`, `assets/*` 6종 모두 200·md5 일치. 390×844: 사진 55/55 200, 콘솔 에러 0·pageerror 0·4xx/5xx 0, 가로 넘침 0, finale `scrollHeight 844 = clientHeight 844`(한 화면에 bless 398~429 · 사진·사인 443~541 · 서명 551~570 · 버튼 590~683 · 산 704~839), `?v=4` 0건·`?v=5` 3곳, QR 카톡 링크 2곳 유지. 1440×900: 가로 넘침 0·에러 0.
- 검수 캡처: `downloads/gmp_newyear_2027_sig_mobile.png`(엔딩 전체) · `downloads/gmp_newyear_2027_og_jang_v5.jpg` · `work/gmp_newyear_2027/site/` 원본 동기화.
- 남긴 것: 3.jpg 캡션 `최첨단 오픈 수술실, 집도하는 원장님`의 「집도하는」은 이번 지시(수술중/수술 중) 밖이라 그대로 두었음 — 추가 정정 필요 여부 확인.

## newyear-2027 5차 — 사진 50→55장 (가족 사진 5장 추가 · 52.jpg 캡션 정정 · 21.jpg 「2.5일」 문구 교체) — 2026-12-31 12:3x

- 계기(부원장님 12-31 12:1x~12:2x): 가족 사진 3장(51~53) → +1장(54 흑백 모녀 화보) → +1장(55 크루즈 앞 커플) = **55장**. 긴급 캡션 정정: `52.jpg`(1000100805)는 원장님·우진 군이 아니라 **장봉환 원장님 · 지훈 선생님** — 「아들/우진/아빠/부자」 표현 완전 제거, `홍콩 출장 · 여행`. 추가 지시: 「2.5일 일하는 문구는 빼자」 → `21.jpg` 캡션 교체.
- 커밋 `f1d5b59`(51~53 · 53장) → `b7c51b6`(54~55 · 55장) → `4bece99`(캡션 정정 2건) → 이 기록 커밋. main = gh-pages 동기화. 라이브 `index.html` md5 `f819f1f801ebb68d5e13022e015d02c6`(88,684B) = 로컬 일치, `photos/51~55.jpg` md5 전부 로컬=라이브, `og-image.jpg?v=4`·제목/설명·`qr.kakao.com/talk/tnuityRjiEmc4cKmYpckF60vx_A-`(2곳) 그대로 보존. `is.gd/uEC2O7` **무변경**(301 → 라이브).
- **사진 50 → 55장** (긴 변 1280px·q82·progressive·EXIF/GPS 제거, `add3.py`·`add54.py`·`add55.py`, 원본 EXIF 없음 확인):
  - 51 F1 `attachments/2026-12-31/1000100801-797ca3b9…`(1400×1050 → 1280×960) — 「가족」 · 「차 안에서, 셋이서 환하게」
  - 52 F2 `1000100805-26b0df31…`(1008×1344 → 960×1280) — 「홍콩 출장 · 여행」 · 「장봉환 원장님과 지훈 선생님」 (정정 후 최종)
  - 53 F3 `1000100800-9033523a…`(1780×1336 → 1280×961) — 「가족 여행 · 사세보」 · 「빨간 LOVE 앞에서, 넷이서」
  - 54 F4 `1000100806-a6fc8733…`(2048×1366 → 1280×854) — 「가족」 · 「엄마와 딸, 흑백 속에서」
  - 55 F5 `BeautyPlus_20241223113323795_save_222721-1a1d8b43…`(1920×1280 → 1280×853) — 「함께」 · 「큰 크루즈 앞에서, 마주 보는 두 사람」 (파일명 날짜 20241223은 추정치라 날짜 표기 생략)
  - dHash(16×16) 기존 사진 대비 최소 거리 108 이상(중복 0), 신규 상호 102 이상.
- **index.html**: `DATA.photos` 50→55 (끝에 `F1~F5` 추가) · `사진 50장 · 수노 「스무 살까지」` → `사진 55장 · 수노 「스무 살까지」` · `1 / 50장` → `1 / 55장`. `21.jpg`(S6) 캡션 `「2.5일만 일하는 장봉환 원장 · 진심경영」` → `「건국대 세미나 · 진심경영」` (파일 내 `2.5일` 0건 · CSS `2.5px` 유지). `52.jpg`(F2) 캡션·설명 어디에도 아들/우진/아빠/부자 0건.
- 검증: 로컬·라이브(is.gd/uEC2O7 경유) 390×844·1440×900 — 사진 **55/55** 로드·치수 일치, 콘솔 에러 0·pageerror 0·4xx/5xx 0, 가로 넘침 0(390=390·1440=1440), `#btnPlay` 후 자동 진행·`btnNext`×60 → `55 / 55장`, OG `?v=4`·제목/설명 유지, QR 카톡 링크 2곳 유지.
- 검수: `downloads/gmp_newyear_2027_added5_55.jpg`(51~55 컨택트 시트) · `gmp_newyear_2027_added4_54.jpg`(51~54) · `gmp_newyear_2027_added3_m51.png`~`m55.png`(모바일 슬라이드 캡처).
- 작업 폴더: `work/gmp_newyear_2027_add3/` (`add3.py`·`add54.py`·`add55.py`·`update_html.py`·`update_html54.py`·`update_html55.py`·`qa_add3.py`·`qa_live_add3.py`·`shots_add3.py`·`contact_sheet2.py`, `photos_meta_*.json`, `index.v50/v53/v54_backup.html`). 원본 `work/gmp_newyear_2027/site/`도 55장으로 동기화.

## newyear-2027 4차 — 사진 43→50장 (병원 관련 단체 사진 7장 추가) — 2026-12-31 10:5x

- 계기(부원장님 12-31 10:05): "사진을 7장 더 넣어서 50장을 만들자" → "응 병원 관련 단체 사진으로 넣자".
- 커밋 `98dd9ca`(newyear-2027/index.html · photos/44~50.jpg 신규 7장) → 이 기록 커밋. main = gh-pages 동기화. 라이브 `index.html` md5 `40ece3dda3395f26c30ea1dbc64960d3`(88,084B) = 로컬 일치, `photos/44~50.jpg` md5 전부 로컬=라이브, `og-image.jpg?v=4`·제목/설명·`qr.kakao.com/talk/tnuityRjiEmc4cKmYpckF60vx_A-`(2곳) 그대로 보존. `is.gd/uEC2O7` **무변경**(301 → 라이브).
- **사진 43 → 50장** (긴 변 1280px·q82·progressive·EXIF/GPS 제거, `add7.py`): 기존 43장과 dHash 최소 거리 22 이상(중복 0), 7장 상호 최소 27.
  - 44 S12 `downloads/261215_문화대상_12월호_사진_42장/36.jpg`(1947×1320 → 1280×868) — 2026.11.26 대한민국 반려동물 문화대상 수상자 단체 「문화대상 수상자들, 모두 함께」
  - 45 S13 `work/newyear_2027_couple/raw_extra3/z03.jpg`(1536×2048 → 960×1280) — 문화대상 무대 4인 「문화대상의 밤, 귀빈들과 함께」(32.jpg의 3인과 다른 컷·다른 인원)
  - 46 S14 `downloads/펫메이트_12월호_참고사진/2026-01-06_너와함개냥_의료봉사_5인기념사진.jpg`(1400×907 → 1280×829) — 너와함개냥 의료봉사 5인 「너와함개냥 의료봉사, 다섯이서」 · 차량 번호판(원본 1205,512–1310,566) 모자이크
  - 47 S15 `downloads/펫메이트_12월호_참고사진/2026-06-24_건국대경영학세미나_단체사진_배너.jpg`(898×507 원본 유지) — 건국대 세미나 단체 「제2회 수의학도를 위한 경영학 세미나, 다 함께」
  - 48 S16 `work_mentor_rebuild/src/chungbuk.png`(602×402 원본 유지) — 충북대 수의대 특강 단체 「충북대 수의대 특강, 학생들과 함께」
  - 49 S17 `downloads/펫메이트_12월호_참고사진/2026-09-03_중국루이첸_방문단_병원앞단체사진.jpg`(1400×827 → 1280×756) — 중국 루이첸 방문단 「중국 루이첸 방문단, 병원 앞에서」(11.jpg와 같은 교류 프로그램의 다른 프레임·dHash 23, 병원 대표번호 모자이크본)
  - 50 S18 `work/newyear_2027_couple/raw_extra3/z05.jpg`(1494×1342 → 1280×1150) — 개원 기념 스태프 단체 「개원 기념, 스태프들과 함께」 · 테이블 위 스케줄 종이(원본 1185,1205–1494,1305) 블러
- **제외(중복)**: `raw_extra/x05`(09.jpg와 같은 포즈 다른 컷) · `raw_extra3/z08`(=32.jpg 다른 컷) · 제주 AI 캠프 1000099569(39.jpg와 같은 구도 다른 컷) · 가족·개인 사진. `raw_extra3/z11` 광화문 전광판은 가족 사진이라 제외.
- **index.html**: `DATA.photos` 43→50(S12~S18 추가, 배열 끝) · `사진 43장 · 수노 「스무 살까지」` → `사진 50장 · 수노 「스무 살까지」` · `1 / 43장` → `1 / 50장`.
- 검증: 로컬·라이브(is.gd/uEC2O7 경유) 390×844·1440×900 — 사진 **50/50** 로드·치수 일치, 콘솔 에러 0·pageerror 0·4xx/5xx 0, 가로 넘침 0(390=390·1440=1440), `#btnPlay` 후 자동 진행·`btnNext`×60 → `50 / 50장`, QR 카톡 링크 1개·OG `?v=4`·제목/설명 유지.
- 검수: `downloads/gmp_newyear_2027_added7_50.jpg`(44~50 컨택트 시트) · `downloads/gmp_newyear_2027_added7_m44.png`~`m50.png`(모바일 슬라이드 캡처).
- 작업 폴더: `work/gmp_newyear_2027_add7/` (`add7.py` · `update_html.py` · `qa_add7.py` · `qa_live_add7.py` · `shots_add7.py`, `photos_meta_add7.json`). 원본 `work/gmp_newyear_2027/site/`도 50장으로 동기화.

## 홈페이지 1월 진료·휴진 최종 확정 블록 반영 + newyear-2027 카톡 연결 주소 정정 — 2026-12-31 10:2x

- 계기(부원장님 12-31 09:54): `◆ 1월 진료·휴진 / • 4(월)·5(화) 정상 진료 / • 딱 한 주 쉬고 18일(월) 오픈^^ / (휴진: 6(수)·11~13일/목~일 정기) / ✚ 상비약·조제약 미리 문의해 주세요. / ✚ 휴진 중에도 물품 구매 가능! / 월~목 9~6시(점심 1~2시) / 병원 문 닫아도 24시간 무인 키오스크 OK!` — "이 내용은 홈피 그리고 카톡문구에도 자동 반영 되어야 해". 추가 지시: newyear-2027 상비약 칩 카톡 요청 버튼 "여기 카톡 연결이 잘못 들어갔어".
- 커밋 `3d5782a`(index.html·class.html·llms.txt) · `5881cab`(newyear-2027/index.html) → 이 기록 커밋. main = gh-pages 동기화.
- **index.html 1월 휴진 문구 전수 교체**(옛 `6·7일, 11~14일`·`해외학회` 0건):
  - 상단 공지 바: `1월 4일(월)·5일(화) 정상 진료 · 딱 한 주 쉬고 18일(월) 오픈^^ (휴진: 6(수)·11~13일/목~일 정기)` (모바일 축약 동일)
  - 첫 화면 아래 `2027 새해 · 1월 진료·휴진` 배너: `4일(월)·5일(화) 정상 진료` / `딱 한 주 쉬고, 18일(월)에 바로 다시 엽니다 ^^` / `(휴진: 6(수)·11~13일/목~일 정기)` / `✚ 상비약·조제약 미리 문의해 주세요.` / `✚ 휴진 중에도 물품 구매 가능!` / `월~목 9~6시(점심 1~2시)` · `병원 문 닫아도 24시간 무인 키오스크 OK!`
  - 진료 안내(#care): 섹션 lede · 비예약 대기 운영일 · `hd-box`(kicker `1월 6일(수) · 11일(월)~13일(수) · 목~일 정기 휴진`, `✚ 휴진 중에도 물품 구매 가능!` `월~목 9~6시 (점심 1~2시)`, `병원 문 닫아도 24시간 무인 키오스크 OK!`, note에 `✚ 상비약·조제약 미리 문의해 주세요.`) · `1월 휴진 안내`·`목요일 · 물품 구매` 노트 카드
  - JS `SHOP_ONLY` = `{2027-01-06, 2027-01-11, 2027-01-12, 2027-01-13}` (7·14 목요일은 정상 목요일 물품구매 로직), 주석 갱신
  - class.html 상단 공지 바 · llms.txt 1월 일정 안내 줄 동일 반영
- **newyear-2027/index.html**: `KAKAO_CHAT_URL` · 하단 `카카오톡 문의 goodpet` 링크 `https://pf.kakao.com/_kLQSn` → `https://qr.kakao.com/talk/tnuityRjiEmc4cKmYpckF60vx_A-` (index.html 정본 버튼 4곳과 동일). 해마루 `_tImxbX`·리더스 `_pxdFdT` 링크는 유지. `work/gmp_newyear_2027/site/index.html` 원본도 동일 수정.
- 검증: 로컬 Playwright 390·320·768·961·1024·1100·1440 — 콘솔 에러 0·pageerror 0·4xx/5xx 0·가로 넘침 0·옛 문구(`11~14`·`6·7일`·`해외학회`) 0건·배너 넘침 0. 시각 고정 시뮬레이션 — 1/4·5 진료, 1/6·11·12·13 `1월 휴진 · 물품 구매 가능`, 1/7·14 `진료 휴진 · 물품 구매 가능`(목요일), 1/18 재개.
- 스크린샷: `work/gmp_home_jan_final_1231/shots/` · `downloads/gmp_home_jan_final_1231_pc.png` (라이브 캡처)
- 작업 폴더: `work/gmp_home_jan_final_1231/` (`check_local.py` · `check_status.py`).

## newyear-2027 3차 — 사진 26→43장(추가 17장) · 오리 리더스 24시 응급 카드 · 1월 휴진 표기 정리 · 미금 리즌 병원폰·카톡 ID · OG v3(장봉환 원장님 단독·레드 배경) — 2026-12-31 09:5x

- 계기(부원장님 12-31 오전): ① 추가 사진 14장 + 오천동물의료센터 2장 + "강의 사진들은 더 많이 들어가는거 맞지?" ② "오리 리더스동물병워도 넣어줘" ③ "목요일은 원래 휴진인데 목요일도 적는게 덜 헷가릴까?" → "응 그렇게 바꿔좌" ④ 미금 리즌 공식 카톡 ID `mgreason` · 병원폰 `010-7997-2282` ⑤ "섬네일 사진은 그냥 워장님으로 하자" → "붉은 양의 해지? 그림 배결 색을 레드 계열로 하는 것은 어떄?"
- 커밋 `678cf64`(newyear-2027/index.html · og-image.jpg · photos/27~43.jpg 신규 17장) → 이 기록 커밋. main = gh-pages 동기화. 라이브 `index.html` md5 `9a0e09fe7c8b0ee6f30069f77f13f290` = 로컬 일치, `og-image.jpg`(v3) md5 `9540cd070bc976ff47856b237ebad119`, `photos/43.jpg` md5 `c35f4cc9e1b5075917395a05d00592e7`. `is.gd/uEC2O7` **무변경**(301 → 라이브).
- **사진 26 → 43장** (긴 변 1280px·q82·progressive·EXIF/GPS 제거, `add_photos_v2.py`):
  - 12-31 추가 14장 중 4장은 기존과 동일 사진(dHash 0~1)이라 제외 — `1000100650-92c2…`=`09.jpg` 문화대상 상장, `1000100648-8dc4…`=`22.jpg` Catch Me, `1000100651-eb09…`·`1000100475-bbda…`=`16.jpg` 진료실 원장님. 나머지 10장 반영: 27 오픈 수술실 수술 중 · 28 X-ray실 DRGEM · 29 진료실 귀 진찰 · 30 접수 데스크(모니터·노트북 화면 블러) · 31 위생미용 클래스(현장) · 32 문화대상 내빈과 함께 · 33 하트 풍선·꽃다발(개원 기념) · 34 「수술중」 오픈 수술실 · 41 제주 바다 창가 · 42 바다에서 아이를 안고.
  - 오천동물의료센터 2장: 35 `1000083741` 오천동물의료센터 원장님들과 함께 · 43 `1000083743` 야간 외관 넷이서 파이팅(상단 간판 `T.715-7119` 모자이크 — 원본 픽셀 905,112–1155,188 블록 22).
  - 강의·세미나 5장(`work/newyear_2027_couple/site/photos/`): 36 `40.jpg` 건국대 경영학 세미나 「진심경영」 · 37 `42.jpg` 강연장에 띄운 원장님의 하루 · 38 `52.jpg` 「굿모닝펫을 소개합니다」 강연 무대(2026.07.08) · 39 `94.jpg` 제주 AI 캠프 함께 만세 · 40 `96.jpg` 제주 AI 캠프 노트북 너머 다 함께(2026.12).
  - `32.jpg`·`29.jpg` 등은 원본 확인 후 모자이크/블러 불필요 판단(29 모니터 글자 판독 불가, 30만 블러). DATA 배열 새 순서에서 주제가 몰리지 않게 교차 배치, `사진 43장`·`1 / 43장` 표기 갱신.
- **응급 카드 추가**: 해마루 카드 아래·미금 리즌 위에 `🚨 응급 진료(24시) · 오리 리더스` — `tel:031-711-8275` · `💬 리더스 카톡 채널 https://pf.kakao.com/_pxdFdT` · `📍 위치 보기 https://map.naver.com/p/search/24시분당리더스동물의료원` · 설명 `365일 24시간 운영 · 경기 성남시 분당구 성남대로 45 2층 (오리역 6번 출구)`. 공식 홈페이지(leadersamc.co.kr)에서 전화·주소·24시간 운영 확인. `.er-subwrap` flex wrap 적용.
- **1월 진료·휴진 안내**: 중복이던 `4일(월)·5일(화) 정상 진료` 상단 박스 삭제(흐름 박스에만 유지), `(휴진: 6·7일, 11~14일)` → `(해외학회 휴진: 1/6(수) · 1/11(월)~13(수) · 목·금·토·일은 정기 휴진)`, 흐름 `1/6(수) · 1/11(월)~13(수) 해외학회 휴진` + `※ 목·금·토·일은 정기 휴진` 각주 추가.
- **미금 리즌 카드**: 기존 `031-718-2282`·`📍 위치 보기` 아래에 `📞 병원폰 010-7997-2282`(`tel:010-7997-2282`) · `💬 카톡 ID mgreason 복사` 버튼 추가(탭 → 클립보드 복사 + 토스트 `리즌 카톡 ID(mgreason)가 복사됐어요!`). `pf.kakao.com` 추정 링크는 만들지 않음.
- **OG v3**: `build_og_v3.py` — 배경 `#6B1419 → #8E2326 → #A8322E` 딥 버건디·크림슨 그라데이션 + 금빛 테두리 아치에 장봉환 원장님 흰 가운 프로필(`photos/02.jpg`) 단독. 문구 `2027 정미년(丁未年) · 붉은 양의 해`(샴페인 골드) · `새해 복 많이 받으세요`(아이보리) · `굿모닝펫동물병원`(골드) · `SINCE 2003 · 진심으로 평생 주치의` · 크림/골드 알약 `▶ 눌러서 보기`(딥 버건디 글씨). `og:image`·`og:image:secure_url`·`twitter:image` 모두 `og-image.jpg?v=3`, 제목·설명 1줄 유지. 미리보기 `downloads/gmp_newyear_2027_og_jang_v3.jpg`.
- **검증(라이브, is.gd/uEC2O7 경유 390×844·320×640·1440×900)**: 콘솔 에러 0·pageerror 0, 가로 넘침 0(390=390·320=320·1440=1440), 사진 **43/43** 로드·치수 일치, 피날레 `43 / 43장` 정상, 응급 카드 3개(tel·링크·설명) 전수 확인, `mgreason` 복사 → 클립보드 `mgreason`·토스트 표시. 로컬 동일 통과.
- 스크린샷: `downloads/gmp_newyear_2027_v43_mobile_jan.png` · `gmp_newyear_2027_v43_mobile_er.png` · `gmp_newyear_2027_v43_mobile_reason.png` · `gmp_newyear_2027_v43_320_*.png` · `gmp_newyear_2027_v43_pc_*.png` · `gmp_newyear_2027_og_jang_v3.jpg`.
- 작업 폴더: `work/gmp_newyear_2027/` (`add_photos_v2.py` · `build_og_v3.py` · `qa_v3.py` · `qa_v3_extra.py`, 백업 `site/index.v26_backup.html`).

# 배포 기록 — goodmorningpet-home

## newyear-2027 2차 — 사진 26장 확장 · SINCE 2003·진심·평생 · 2026 감사+2027 다짐 · 상비약 칩→카톡 보내기 · 멍멍·야옹 펫 · 키오스크 문구 · OG v2 — 2026-12-31 09:3x

- 계기(부원장님 12-31): ① 상비약·조제약 카드 캡처 → "클릭해서 카톡에 보내주세요 라는걸 만들면 어떨까?" ② "since2003 도 넣고 진심과 평생도 넣고" ③ "사진을 좀더 추가로 넣어도 될것 같은데 … 원장님이랑 나 나온 사진 더 올려도 됨 — 니가 보고 알아서 작업해" ④ "26년 감사하다는 말이 꼭 들어가야 해" · "내년이야기도 넣고" ⑤ "강아지 고양이 그림이 들어가면 좋겠는데 클릭 하면 멍멍 야옹 소리" ⑥ 키오스크 문구 교체 · OG 썸네일 사진 교체(이병철 대표님 피드백) · OG 제목·설명 1줄 축약.
- 커밋 `0bc5371`(newyear-2027/index.html · og-image.jpg · photos/16~26.jpg 신규 11장) → 이 기록 커밋. main = gh-pages 동기화. 라이브 `https://t01051327575-bit.github.io/goodmorningpet-home/newyear-2027/` HTTP 200, `index.html` md5 `23a79a10cfbc22d7c2a63e29cd83d96d` = 로컬 일치. `og-image.jpg` md5 `f9bf436122fb703e21becbb19142ff5b`. `is.gd/uEC2O7` **무변경**(301 → 라이브, logstats=1).
- **상비약·조제약 카드**: 8개 칩(`설사/구토/멀미/연고/심리/진통/피부/기침`)을 `<button aria-pressed>` 토글(여러 개 선택 가능, 선택 시 버건디 강조 + ✓)로 변경. 칩 아래 큰 CTA `💬 클릭해서 카톡에 보내기` → 선택 시 `💬 선택한 N종 카톡으로 요청하기`(코랄 그라디언트). 탭하면 ① 문구 생성·클립보드 복사(`navigator.clipboard` 우선, 실패 시 textarea fallback·실패 시 문구 표시) `안녕하세요! 1월 휴진 전 [설사, 구토] 상비약/조제약 미리 준비 부탁드립니다. (아이 이름: )` / 선택 없으면 `안녕하세요! 1월 휴진 전 상비약/조제약 미리 준비 문의드립니다. (아이 이름: )` ② 토스트 `문구가 복사됐어요! 열리는 카톡 채팅창에 그대로 붙여 넣어 보내주세요 😊` ③ `https://pf.kakao.com/_kLQSn`(굿모닝펫 공식 카톡 채널) 새 창 열기(팝업 차단 시 이동).
- **히어로**: `굿모닝펫동물병원` 아래 `SINCE 2003` 알약 뱃지 + `진심으로 평생 주치의`(진심·평생 강조). 좌하단 강아지·우하단 고양이 일러스트(SVG) — 탭하면 통통 점프 + 말풍선 `멍멍! 새해 복 많이 받으세요 🐾` / `야옹! 스무 살까지 건강해요 🐾` + Web Audio 합성 효과음(멍멍 2음·야옹 글라이드, BGM과 독립 재생). 모바일 390·320·PC 1440에서 원형·버튼·문구와 겹침 0.
- **인사말 카드·피날레**: 상단 `SINCE 2003` + `2027 정미년(丁未年) · 새해 인사`(2줄 정리), `2026년, 함께해 주셔서 진심으로 감사했습니다.`(강조 줄), 2027 다짐 `2027년에도 우리 아이들 스무 살까지 건강하게 지낼 수 있도록 평생 주치의 장봉환 원장님과 모든 직원이 진심을 다해 곁을 지키겠습니다.`
- **사진 15 → 26장**: `work/newyear_2027_couple/` 100장 중 기존 15장과 겹치지 않는 병원·공식 사진 11장 엄선(가족·자녀·여행·휴양·손편지·캡처 제외, 직접 눈으로 검수 — 기존 02·09·10·12와 같은 컷(45·81·75·37)은 제외). 긴 변 1280px·q82·progressive·EXIF/GPS 제거(`add_photos.py`). 16 `raw_photos/17.jpg` 흰 가운 입은 원장님의 하루 · 17 `raw_photos/06.jpg` 접수 데스크 · 18 `new_photos/3493.jpg` 유희진 부원장님 흑백 프로필 · 19 `raw_extra3/z18.jpg` 감사패를 받습니다 · 20 `raw_extra2/y06.jpg` 개원 20주년 빨간 리본 · 21 `raw_extra2/y18.jpg` 건국대 세미나 「2.5일만 일하는 장봉환 원장 · 진심경영」 · 22 `raw_photos/14.png` 세계 고양이의 날 Catch Me 사료기부 챌린지 · 23 `raw_photos/12.jpg` ARA 한국재해동물구조협회 출범식 · 24 `raw_extra3/z20.jpg` BVC 부산 감사패 전달 · 25 `raw_extra2/y13.jpg` 네이비 수트와 블랙 드레스 · 26 `new_photos/lobby.jpg` 병원 로비 원장님과 귀빈. 슬라이드 순서는 DATA 배열에서 주제별로 섞어 배치, `사진 26장`·`1 / 26장` 표기 갱신.
- **키오스크 문구**: `(월~목 09~18시 · 병원 문 닫아도 24시간 무인 키오스크 OK!)`. 점심 13:00~14:00 유지.
- **OG v2**: `og-image.jpg` 아치 사진을 원장님 단독 → `raw_extra/x04.jpg`(2026 대한민국 반려동물 문화대상 포토월, 원장님·부원장님 부부, 꽃다발)로 교체, 회색 줄 `SINCE 2003 · 진심으로 평생 주치의 — 장봉환 원장님 · 유희진 부원장님`. `og:image`·`og:image:secure_url`·`twitter:image` 모두 `og-image.jpg?v=2`. `<title>`·`og:title`·`twitter:title` = `2027 새해 인사 · 굿모닝펫`, `meta description`·`og:description`·`twitter:description` = `2026년 감사했습니다 · 1월 휴진 안내`. 미리보기 `downloads/gmp_newyear_2027_og_couple_v2.jpg`.
- **검증(라이브, is.gd 경유 390×844·320×640·1440×900)**: 콘솔 에러 0·pageerror 0, 가로 넘침 0(390=390·320=320·1440=1440), 사진 26/26 로드·치수 일치, 펫 버튼이 원형·버튼·문구와 겹침 0(390·320·1440), 멍멍/야옹 탭 → 말풍선 표시·점프·오실레이터 생성(멍멍 4·야옹 3)·poster 유지, 피날레 표시(390·1440 스크롤 없음, 320만 내부 스크롤), 칩 선택 `[설사, 구토]` → CTA `선택한 2종 카톡으로 요청하기` → 클립보드 문구 일치·토스트·`pf.kakao.com/_kLQSn` 새 창, 선택 해제 시 기본 문구.
- 스크린샷: `downloads/gmp_newyear_2027_med_kakao_mobile.png` · `gmp_newyear_2027_hero_since2003_mobile.png`(+ `_dog`·`_cat`·`_finale`·`_greet`·`_med`·`_320_*`·`_pc_*`) · `gmp_newyear_2027_og_couple_v2.jpg`.
- 작업 폴더: `work/gmp_newyear_2027/` (`add_photos.py` · `build_og.py` · `qa_full.py` · `qa_med.py`).

## 홈페이지 1월 휴진 안내 — 「덜 쉬는 느낌」 정본으로 교체 (4일·5일 정상 진료 · 해외학회로 딱 한 주 쉬고 18일(월) 재개 · 휴진 6·7일, 11~14일) — 2026-12-31 09:2x

- 계기: 부원장님 "오늘 새롭게 만든 내용으로 수정하자 너무 많이 쉬는 느낌이라 변경해줘" — 정본은 `work/gmp_newyear_2027/site/index.html`(2027 새해 인사 카드의 ◆ 1월 진료·휴진 안내).
- 반영(`1c3d5cf`, index.html 194,817B · class.html 95,954B · llms.txt 24,035B):
  - 상단 공지 바: `📢 1월 4일(월)·5일(화) 정상 진료 · 해외학회로 딱 한 주 쉬고 18일(월)에 다시 엽니다(휴진 6·7일, 11~14일)` / 모바일 `1/4(월)·5(화) 정상 진료 · 딱 한 주 쉬고 1/18(월) 오픈` (data-until 2027-01-18 유지).
  - 첫 화면 아래 `2027 새해 · 1월 휴진 안내` 배너: 큰 글씨 `4일(월)·5일(화) 정상 진료` / `해외학회 참석으로 딱 한 주 쉬고, 18일(월)에 바로 다시 엽니다 ^^` / `(휴진: 6·7일, 11~14일)` · 오른쪽 `휴진 기간 1월 6일(수)·7일(목) · 11일(월)~14일(목)` / `휴진 기간에도 진료 없이 물품 구입 가능합니다!` `(월~목 09~18시 · 외부 24시 키오스크 365일 이용)` / `응급 진료 · 서현 해마루 031-781-2992` · `간단 진료 · 미금 리즌 031-718-2282`. 새 클래스 `.ny-rest`·`.ny-hours`·`.ny-card .nw`.
  - 진료 안내(#care) lede·비예약 대기 1항·휴진일 이용 박스(`hd-box`)·노트 카드 `1월 휴진 안내`: 모두 같은 정본 문구로 교체. 물품 구입 항목에 `점심 13:00~14:00` 병기. 응급/간단 진료 부름말을 `응급 진료`·`간단 진료`로 통일(병원 정보 한눈에·보호자 글·FAQ 포함).
  - JS 운영 상태: `SHOP_ONLY`에 `2027-01-07`·`2027-01-14` 추가(6일 = 1/6·7·11~14) — 1/4·5 정상 진료, 1/18 재개. Playwright 시각 고정으로 1/1·4·5·6·7·11·12·13·14·15·18 라벨 전수 확인.
  - `class.html` 상단 공지 바 · `llms.txt` 진료 시간 항목도 같은 문구로 반영. `newyear-2027/` 폴더는 손대지 않음.
- 옛 카드 이미지 `assets/img/newyear-2027-card.jpg`(1.6(수)·1.11(월)~13(수) 일본 학회 문구)는 배너에서 더 이상 연결하지 않고 배너 링크를 라이브 `newyear-2027/`(새 문구)로 교체. 파일은 남겨 둠.
- 라이브 검증: main = gh-pages = `1c3d5cf`. Pages build **built**(`1c3d5cf`). `index.html` md5 `e9886390b599f0e67de81f31572bdd38` · `class.html` `c8209938fae347a5de0f376f30dbcf30` · `llms.txt` `e506ba53c878842aada0776a42a265a9` = 로컬 일치, 모두 HTTP 200. 라이브 본문에 옛 문구(`1.6(수)`·`1.11(월)`·`13일(수)`·`일본 학회`·`12.28`·`휴진일 응급/진료`) **0건**. 콘솔 에러·pageerror·4xx/5xx 0, 가로 넘침 0(1440·1024·961·768·390·320). `2027 새해 인사 보기 →` 링크 200.
- 스캡처: `downloads/gmp_home_jan_notice_pc.png` · `gmp_home_jan_notice_mobile.png` · `..._pc_banner.png` · `..._mobile_banner.png` · `..._pc_hdbox.png` · `..._mobile_hdbox.png`.
- 남긴 것: `preview-v2.html`·`preview-v3/`는 예전 시안 그대로(미링그, 연말 12/22~24 문구). `assets/img/newyear-2027-card.jpg`(옛 문구 1200×1200) 파일은 미사용으로 남아 있음 — 폐기 또는 새 정본 카드로 교체 여부는 확인 필요. 961px 안쪽 폭에서 오늘(12/31)까지만 공지 바 두 건이 4px 넘침(내일 `감사 떡` 공지 자동 종료 후 무관).

## newyear-2027 — 2027 보호자 새해 인사 웹카드 (사진 15장·수노 「스무 살까지」·1월 진료·휴진·물품구매·응급 안내) — 2026-12-31 09:0x

- 계기: 부원장님 "이런식으로 전체 보호자에게 인사 휴진 응급병원 키오스크 휴진시에도 물품 구매 안내를 보내려고 해 우리가 만든 링크도 넣을건데 병원 사진을 더해서 링크를 만들어보자 음악은 굿모닝으로 넣자".
- 새 폴더 `newyear-2027/`: `index.html`(61,841B) · `bgm.mp3`(2,478,391B, 154.81초 · 128k · -15.8 LUFS 정규화) · `landing.jpg`(720×812) · `og-image.jpg`(1200×630) · `photos/01~15.jpg`(긴 변 1280px, EXIF 제거). 커밋 `af7ea5a` → 이 기록 커밋. main = gh-pages 동기화(`af7ea5a`). Pages build **built**.
- 라이브 `https://t01051327575-bit.github.io/goodmorningpet-home/newyear-2027/` HTTP 200, `index.html` md5 `6b15a4735da932fa2b25629285d4d1c8` = 로컬 일치. 사진 15장·bgm·og·landing 모두 200·md5 일치.
- 집계 링크: `https://is.gd/uEC2O7` (`logstats=1`, → 라이브) · 통계 `https://is.gd/stats.php?url=uEC2O7` — 301 확인·Visits 4(검수 방문).
- 구성: 첫 화면 일출 히어로(금빛 반짝이·불꽃) → ▶ 누르면 사진 15장 슬라이드(0.85s/1.0s/1.5s·일시정지·이전/다음/처음·음악 토글) → 버건디 새해 인사 피날레 → 아래 공식 안내 카드(새해 인사·◆ 1월 진료·휴진 안내·✚ 상비약·조제약·✚ 휴진 기간 물품 구입 강조 박스·🚨 서현 해마루 tel:031-781-2992 + 해마루 카톡 채널 pf.kakao.com/_tImxbX·🏥 미금 리즌 tel:031-718-2282 + 위치 보기(네이버 지도 검색)·바로가기 3개).
- 휴진 정본(`◆ / • / ✚`, 부원장님 12-31 알려주신 형식): `4일(월)·5일(화) 정상 진료` / `해외학회 참석으로 딱 한 주 쉬고, 18일(월)에 바로 다시 엽니다 ^^ (휴진: 6·7일, 11~14일)` / 상비약·조제약 8종 / 물품 구입 `월~목 09~18시 · 외부 24시 키오스크 365일 이용`(점심 13:00~14:00 병기).
- 사진: H·A·F·L·I·G·D·M·B·J·Q·R·N·O·P 15장(04 E 수술실·08 K 접수 데스크 중복, 13 C 텍스트 카드 제외). 외관 사진 01·Q의 대표번호(T.715-7119)는 홈페이지 `hospital-front.jpg`와 같이 모자이크. OG·landing은 원장님 프로필/외관 아치.
- 검증(라이브, is.gd 경유 Playwright 390×844·320×640·1440×900): 콘솔 에러 0·pageerror 0·4xx/5xx 0, 가로 넘침 0(390=390·320=320·1440=1440), 사진 15/15 로드, bgm 206 재생, 자동재생 차단 시 `🎵 음악 켜기` 버튼 점멸 → 탭하면 재생, 자동 넘김(4→7장), 피날레 표시.
- 스크린샷: `downloads/gmp_newyear_2027_landing_mobile.png` · `gmp_newyear_2027_notice_mobile.png` · `gmp_newyear_2027_pc.png`.
- 작업 폴더: `work/gmp_newyear_2027/` (`build_assets.py`, `build_og.py`, `qa_local.py`, `qa_live.py`).

## 클래스·교육 섹션(#class-edu, 보호자 클래스 6종) · class.html 신설 · class-apply 7종 · mentor 논문 2·방송 6·실습생 158명 — 2026-12-31 08:0x

- 계기: 부원장님 `보완해서 바로 배포` 승인(시안 `work/gmp_home_class_preview/` 기반, 12/29 발굴·검증 이력 반영분 포함).
- 커밋 `30ec6df`(index.html · class.html 신규 · class-apply.html · mentor.html · sitemap.xml · llms.txt · assets/img/class-edu 4장) → 이 기록 커밋. main = gh-pages 동기화. Pages build `30ec6df` **built**.
- 라이브 HTTP 200·md5 로컬 일치: `index.html` `bec7b5aebe09f48cf89af9295f8d5405`(193,986B) · `class.html` `18b42a82e5a813d0afa267f47d7fd390`(95,904B) · `class-apply.html` `6f8df02274ddb5fb09254b9ecd2f7b90`(13,721B) · `mentor.html` `97d098c2dde710a2e9627f77d066cb44`(162,490B) · `sitemap.xml` `5db3c055bb89dcb45e87cda52725b80e` · `llms.txt` `8c4145468255012bf0467f841a49e054` · `class-grooming.jpg` `5c71b65efcbc0d210b36356bc6ca0538` · `class-visit.jpg` `9294521aa636d58e3d8012a9680bc33e` · `class-lecture.jpg` `ccd0e06378eb6a9d27f07b5f3810b063` · `class-students-group.jpg` `cfbf4ef658e133ffb734aa8a092647cb`.
- **index.html**: `#class-edu`(04 — 클래스 · 교육) 신설 — 보호자 원데이 클래스 6종(위생미용=실사진 `class-grooming.jpg` + 반려견 CPR·무지개다리 펫로스·아로마 케어·업사이클링 양말목·홈 마사지) + 참관교육·강의·학생 실습 3카드(`class-visit`·`class-lecture`·`class-students-group`, vet-apply·mentor 연결) + 카톡 문의·`class-apply.html` 버튼. 상단 메뉴 `클래스·교육`(`.nav-center`) 추가, 커뮤니티 04→05·오시는 길 05→06. `#community` 중복 카드 정리(보호자 원데이 클래스 → `class.html`, 참관·멘토 카드 문구 축약, `vet-apply`·`mentor`·`class-apply` 링크 유지), 푸터에 `클래스·교육 안내` 링크 추가.
- **class.html**(신규): 히어로 + 같은 6종·참관 3카드 + 이용 안내 3칸(일정·참관 무료·문의) + `class-apply`·`vet-apply`·`mentor` 버튼, 공통 헤더/푸터, canonical·og:url = class.html.
- **class-apply.html**: 라디오 선택지 3종 추가(아로마 케어·업사이클링 양말목·홈 마사지, `entry.1156570607`, 총 7종), description·og·twitter 설명 4개→7개 클래스로 갱신.
- **mentor.html**: 학술 논문 탭 신설 — *J Vet Intern Med* 2025;39(1):e17266(`10.1111/jvim.17266`)·*Sensors* 2020;20(15):4075(`10.3390/s20154075`) 공저(장봉환 대표원장·굿모닝펫 공동 이력). 언론·방송 14→20: KBS 〈뉴스광장〉 1부(2023-01-03, ncd=6407147)·MBN 〈뉴스7〉(2023-01-03, 1317242)·MBN 〈뉴스7〉 포커스M(2021-10-06, 1283582)·SBS 뉴스 〈스브스프리미엄〉(2023-12-05)·SBS 〈TV동물농장〉(방영일 미기재)·채널A 〈개밥 주는 남자〉 시즌2 김민교 편(방영일·회차 미기재). 56건→**64건**(+8 카드, 20+21+20+2+1). 수의대 실습생 **158명+**(데일리벳 2023-08-11 인터뷰)는 같은 기사 카드 중복 대신 참관 통계(100여→158명+·`studentTotal` 158)·주요 이력·기존 데일리벳 카드 설명에 반영. 기준일 12월 31일로 갱신.
- **검증(라이브, 390·1440)**: 4개 페이지 모두 콘솔 에러 0·pageerror 0, `scrollWidth == innerWidth`(1440=1440·390=390). class.html·class-apply 가로 넘침 0, mentor 넘침 목록은 기존 캐러셀 트랙(내부 스크롤)만. `#class-edu` 이미지 4장 `complete`·naturalWidth 정상. class-apply 라디오 7개.
- 스크린샷: `downloads/gmp_live_class_edu_pc.png` · `downloads/gmp_live_mentor_papers_pc.png` · `downloads/gmp_live_class_apply_mobile.png`.
- 남긴 것: `class-apply-poster.jpg`(포스터 그림)에 기존 4종 문구가 그림으로 남아 있음(교체 안 함). 158명+ 는 카드가 아닌 통계·이력으로 반영.

## 2027 새해·1월 휴진 배너(첫 화면 아래) · 휴진일 이용 안내 박스 · good.pet-mate.net/1st 이용가이드 6편 — 2026-12-28 16:2x

- 계기: 부원장님 승인 "제안한 3가지(1월 휴진 카드 상단 배치, 12/22~24 삭제·키오스크/미금 리즌 강조, 1st 가이드 링크 연결)를 홈페이지에 바로 반영해 주세요." 원본 카드 이미지 `attachments/2026-12-28/photo-100e7c8f35c64ed8b1620315e80a927e.jpg`(2048×2048) 날짜·전화번호 1:1 대조.
- 커밋 `4b872de`(index.html · llms.txt · assets/img/newyear-2027-card.jpg 신규) → 이 기록 커밋. main = gh-pages 동기화. Pages build `4b872de` **built**. 라이브 `https://t01051327575-bit.github.io/goodmorningpet-home/` HTTP 200, md5 `87877757093a954b1dc745fcd54fc75e`(index.html, 178,882B) = 로컬 일치. llms.txt md5 `e512845b5437f9ee1e0fca27cec181be`, `assets/img/newyear-2027-card.jpg`(171,185B) 200·md5 `bdb3d41ec0b3a1e8bb8ad316d59234ea` = 로컬 일치.
- **① 첫 화면 바로 아래 `2027 새해 · 1월 휴진 안내` 배너(`section.ny-band#newyear`)** — 히어로 하단 `2026년 진료·검진 예약 마감` 문구(`.hero-note`) 제거, 히어로(100vh 유지: 390 624px · 1440 865px) 바로 아래 전폭 카드(1440 1200×199px 2열 · 390 359×350px 1열 · 768 이하 1열). 내용: `✦ 2027 새해 · 1월 휴진 안내` / `새해 복 많이 받으세요! 2027년에도 진심으로 함께하겠습니다` / `1.6(수) · 1.11(월)~13(수)` `일본 학회 참석으로 휴진합니다` / `진료일 12.28(월)~30(수) · 1.4(월)~5(화)` / `1.18(월)부터 정상 진료` / 휴진일 응급 서현 해마루 `031-781-2992` · 휴진일 진료 미금 리즌 `031-718-2282`(tel: 링크) / `#care` 안내 링크 + 원본 카드 이미지 최적화본(1200px `newyear-2027-card.jpg`) 보기 링크. 상단 공지 바에 `📢 1월 6일(수)·11일(월)~13일(수) 일본 학회 휴진 · 1월 18일(월)부터 정상 진료`(data-until 2027-01-18, 첫 항목 is-on) 추가, 떡 공지는 12/31까지 유지.
- **② 진료 안내(`#care`) 운영 시간표 바로 아래 — 휴진일 이용 안내 박스(`.hd-box`)**: 휴진일 물품 구매 **월~목 09:00~18:00**(사료·약·영양제) · **24시간 키오스크**(365일 24시간, 처방약·일부 용품 픽업) · **휴진일 응급 · 서현 해마루 031-781-2992** · **휴진일 진료 · 미금 리즌 031-718-2282** 4칸. 잔존 `12월 22~24일` 문구 삭제(비예약 대기 ① 대상·운영일, 시간표 caption), 1월 휴진 안내로 교체(진료 리드 · 노트 카드 `1월 휴진 안내` · 목요일 카드 09:00~18:00 · 응급 카드 · 키오스크 카드), FAQ 응급·미용·보호자 편지·병원 정보 한눈에에 미금 리즌 추가. 운영 상태 JS: 1/6·1/11~13 `1월 휴진 · 물품 구매 가능`(09~18시, 전·후 문구 포함), 1/1 `정기휴진 · 키오스크 24시간`, 목요일 09~18시, 12/21 CLOSED_EARLY 제거.
- **③ 보호자용 `굿모닝펫 이용가이드` 6편(`.guide-box`, #community 보호자용)** — `good.pet-mate.net/1st/` 실제 페이지의 1~6번 링크·블로그 원제목 그대로: `보호자님X굿모닝펫 마음모음집`(223818578696) · `우리아이 건강 수호하는 - 굿모닝펫 어벤져스`(223818573463) · `20살까지 건강하게 아이 돌보려면 필수 체크`(223818576959) · `굿모닝펫 사용설명서 예약꿀팁 얼리버드/무지개`(223818574816) · `수술 원칙 및 수술 전 안내 *수술 전 필독`(223818574923) · `굿모닝펫 미용실 사용설명서`(223818573476) + `이용가이드 전체 한눈에 보기 → 1st/`(7번 수술장비·8번 hc2·9번 map은 제외). 문맥 링크: 병원 소개 수술 원칙 아래 `수술 원칙 및 수술 전 안내`, 정기 예약 카드 `예약꿀팁 · 얼리버드/무지개`, FAQ 미용 `미용실 사용설명서`.
- **llms.txt**: 기준일 2026-12-28, `진료 시간 (2027년 1월 기준)`, 1월 일정·휴진일 안내(서현 해마루·미금 리즌·물품 구매 09:00~18:00) 반영, 12/22~24 문구 삭제, 주요 페이지에 이용가이드 링크 추가.
- **라이브 검증(390·1440)**: HTTP 200·md5 로컬 일치, 가로 스크롤 0(320~1440 13폭), 콘솔 에러 0 · pageerror 0 · 4xx/5xx 0, reveal 잔여 0, 깨진 이미지 0(`#lbImg` 빈 alt는 원래 상태), 본문 `12월 22`/`12/22` 0, 6편 링크·1st 링크·tel 링크 4곳·카드 이미지 200. 시계 고정 테스트 14건: 12/31(목) `진료 휴진 · 물품 구매 가능`, 1/1 `정기휴진 · 키오스크 24시간`, 1/4·1/18 `진료·검진 중`, 1/6·1/11~13 `1월 휴진 · 물품 구매 가능`(9시 전·18시 후 문구 포함), 1/14(목) `진료 휴진 · 물품 구매 가능`, 1/1부터 떡 공지 자동 제거, 1/19 공지 바 숨김.
- 스크린샷: `downloads/home_jan/live_390_top.png` · `live_390_newyear_full.png` · `live_390_hours.png` · `live_390_hdbox.png` · `live_390_guide.png`, `live_1440_top.png` · `live_1440_newyear_full.png` · `live_1440_hours.png` · `live_1440_hdbox.png` · `live_1440_guide.png` (+ 카드 단독 `live_390_nycard.png` · `live_1440_nycard.png`).
- 남긴 것: `preview-v2.html`(noindex 시안) · `preview-v3`(옛 미리보기) · `vet-apply.html` 참관 스크립트에 옛 12/22 문구 일부 잔존(라이브 메인 아님) — 손대지 않음.

## 지난 연말 휴진 공지(12/22~27) 전 페이지 제거 · 공지 기간 자동 숨김 — 2026-12-28 12:5x

- 계기: 사용자 "여기에 이미 지난 시간은 빠져야지"(상단 공지 바 12/22~27 휴진 문구).
- 제거: index·preview-v2 상단 공지 2번째 항목·진료 안내 리드·휴진/목요일 카드 문단, apply·apply-full 휴진 줄(+apply og/twitter 설명), visit·vet-apply 휴진 문구, preview-v3 상단바·공지 카드.
- 추가: 공지 `data-until="YYYY-MM-DD"` 지나면 자동 숨김(서울 기준), 모두 지나면 공지 바 숨김. 떡 공지 `data-until="2026-12-31"`.
- 남은 것: apply 링크 썸네일 이미지 `og-apply-202612.png`에 12/22~27 문구가 그림으로 들어 있음(미변경).

## mentor.html — 제주 AI 부트캠프 사진 7장 제거·원복(캐러셀 9→6장, `#classroom` 갤러리 삭제) · 아이해듀 제6기 강의 영상 유지 — 2026-12-25 22:2x

- 계기: 사용자 결정 "제주 캠프 사진 7장 다 빼고 원래대로"(ce42fb6 이전 상태로 사진 부분만 원복, `#class-video`는 유지).
- 커밋 `bb54108`(mentor.html −46줄, 이미지 7장 삭제) → 이 기록 커밋. main = gh-pages 동기화. Pages build `bb54108` **built**. 라이브 `https://t01051327575-bit.github.io/goodmorningpet-home/mentor.html` HTTP 200, md5 `a5800a273c80c7e170ddcc2803af5d74` (156,797B) = 로컬 일치.
- **제거**: 캐러셀 `data-i` 6~8(`carousel-jeju-lecture.jpg`·`carousel-jeju-class.jpg`·`carousel-jeju-cup.jpg`) → 기존 6장(`data-i` 0~5)으로 복구, `#classroom` 「강의·교육 현장」 갤러리(`class-jeju-1~4.jpg`) 섹션·전용 CSS(`.lgal`·`.lshot` 규칙 및 720px 미디어쿼리 줄) 제거, 이미지 7장 `git rm`.
- **유지(ce42fb6 이전 대비 추가분 = 영상 3곳만)**: `#class-video` 「영상으로 보는 강의」(아이해듀 공식 유튜브 `pV0-r-Ms-fc`, 클릭 재생 `youtube-nocookie.com/embed/pV0-r-Ms-fc?autoplay=1&rel=0`)·썸네일 `video-ihaedue-6th.jpg`(200)·`.vplayer`/`.vplay` CSS·재생 스크립트. `data/donations.json` 누적 기부(284칸 · 85,200kg), 언론 56건, 후기, 그물망 지구, OG 썸네일(`og-mentor.png`), 상단 배지 그대로.
- **라이브 검증(390·1440)**: HTTP 200, md5 로컬 일치. 삭제 이미지 7개 라이브 404, `video-ihaedue-6th.jpg` 200. 가로 스크롤 0(390 390/390 · 1440 1440/1440), 콘솔 에러 0 · pageerror 0 · 4xx/5xx 0 · 실패 요청 0, 깨진 이미지 0(18장), 슬라이드 6 · 점 6 · `#classroom` 없음 · `#class-video` 있음, ledger 284칸 · 기부 85,200kg · press 56건. 캐러셀 자동 흐름(390 `-37.34 → -124.91 → -211.52px`, 1440 `-116.94 → -237.91 → -358.87px`) · 일시정지 정지·재개, 점 4번째 → 4번째 사진(`is-on` idx 3). 영상 클릭 → iframe 전환·버튼 제거 확인.
- 스크린샷: `downloads/mentor_revert_390_carousel.png`, `downloads/mentor_revert_390_video.png`.

## mentor.html — 2026 제주 AI 부트캠프 강의·수업 사진(캐러셀 3장 · 현장 갤러리 4장) · 아이해듀 제6기 강의 영상 — 2026-12-25 21:5x

- 계기: 사용자 결정 `"제주 강의 사진으로 넣자"` + 추가 전달 사진 5장(12-25) 반영. `downloads/mentor_class_photo_cands/` 후보 중 제주 캠프 컷 사용.
- 커밋 `ce42fb6`(mentor.html +104줄, 새 이미지 8장) → 이 기록 커밋. main = gh-pages 동기화. Pages build `ce42fb6` **built**. 라이브 `https://t01051327575-bit.github.io/goodmorningpet-home/mentor.html` HTTP 200, md5 `05abc10ad2b4b8de28c1b1075c21110e` (160,475B) = 로컬 일치.
- **모션 캐러셀(4:5, 800×1000 q82) 3장 추가 → 총 9장**(기존 6장 + data-i 6~8, 복제 9장·점 9개 자동):
  - `carousel-jeju-lecture.jpg` ← 01 유희진 발표(2048×1536, 좌우 크롭 x584~1812) · 캡션 `2026.12 제주 AI 부트캠프` / `실전 강의`
  - `carousel-jeju-class.jpg` ← 04 수업 세로(946×2048, 세로 크롭 y590~1772) · 캡션 `제주 AI 부트캠프 수업 현장` / `2026.12.23 · 서귀포`
  - `carousel-jeju-cup.jpg` ← 추가 사진 `1000098912` 종이컵 문구(946×2048, 세로 크롭 y560~1742) · 캡션 `언제나처럼, 마음먹은 대로` / `잘될 거예요 · 2026 제주 AI 부트캠프`
- **새 `#classroom` '강의·교육 현장' 가로 갤러리(섹션 04 나눔, 강의·발표 카드 아래, 2열×16:9 960×540)** 4장:
  - `class-jeju-1.jpg` ← 02 수업을 듣는 선생님들 · `class-jeju-2.jpg` ← 06 노트북 실습 현장
  - `class-jeju-3.jpg` ← 추가 사진 `1000099570` 캠프 전원 만세 단체 · `class-jeju-4.jpg` ← 추가 사진 `1000099567` 바다 절벽 앞 5인
  - **미사용**: 03(02와 같은 장면·구도라 중복 제외), `1000098931`(IDINO 라운지 — **Wi-Fi 비밀번호 노출로 제외**), `1000099569`(단체 1 — 만세 컷과 중복)
- **새 `#class-video` '영상으로 보는 강의'(갤러리 아래)**: 썸네일 `video-ihaedue-6th.jpg`(YouTube maxresdefault 1280×720 → 960×540, hqdefault 대신 화질 높은 공식 썸네일) + 재생 버튼 → 클릭 시 `https://www.youtube-nocookie.com/embed/pV0-r-Ms-fc?autoplay=1&rel=0` iframe 삽입(자동재생 없음, 출처 `아이해듀 공식 유튜브`, '유튜브에서 보기 ↗' 링크).
- **유지**: OG 썸네일(`og-mentor.png`)·상단 배지(`광고 없이 23년`)·히어로 제목 문구 미변경. `donations.json` 누적 기부(284칸 · 85,200kg), 언론·기록 56건, 수강 후기, 그물망 지구 등 그대로(`g-series-guide` 저장소 손대지 않음).
- **라이브 검증(390·1440)**: HTTP 200, md5 로컬 일치, 새 이미지 8개 모두 200. 가로 스크롤 0(390 390/390 · 1440 1440/1440), 콘솔 에러 0 · pageerror 0 · 4xx/5xx 0 · 실패 요청 0, 깨진 이미지 0(28장), 슬라이드 9 · 점 9 · 갤러리 4 · ledger 284칸 · 기부 85,200kg · press 56건. 캐러셀 자동 흐름(translate3d −20 → −72 → −125 → −177px) · 점 7번째/9번째 이동 확인, 영상 클릭 → `youtube-nocookie.com/embed/pV0-r-Ms-fc` iframe 전환 · 버튼 제거 확인.
- 스크린샷: `downloads/mentor_jeju_390_carousel.png`, `downloads/mentor_jeju_390_gallery_video.png`.

## mentor.html — 문구 수정: '광고 없이 23년, 진심으로 일하는 사람' → '23년, 진심으로 일하는 사람' — 2026-12-25 20:3x

- 계기: 사용자 선택 `23년, 진심으로 일하는 사람 (추천)` 확정.
- 커밋 `605440f`(mentor.html, 7+, 7−) → 이 기록 커밋. main = gh-pages 동기화. Pages build `605440f` **built**. 라이브 `https://t01051327575-bit.github.io/goodmorningpet-home/mentor.html` HTTP 200, md5 `676021e37306d048ddad8356909360f3` (152,645B) = 로컬 일치. 단축 링크 `https://is.gd/q3Qcue` 301 → 같은 페이지.
- **변경 7곳(모두 `광고 없이 23년, 진심으로 일하는 사람` → `23년, 진심으로 일하는 사람`)**: 히어로 H1 부제(`#hero-title .accent`), `<title>`, `og:title`, `og:image:alt`, `twitter:title`, `twitter:image:alt`, JSON-LD WebPage `name`.
- **유지**: 히어로 배지 `광고 없이 23년` · `기존 보호자의 소개로 이어온 병원`, 01 creed·02 병원 제목·푸터의 `광고 없이 23년, 기존 보호자의 소개로 이어온 병원`, `meta description`·`og:description`·`twitter:description`의 `광고 없이 23년…` 문구, `keywords`, `og:image`(og-mentor.png 파일 변경 없음), JSON-LD 나머지.
- **라이브 검증(390·1440)**: HTTP 200, 구 문구 잔존 0(HTML·화면 텍스트), 신 문구 7곳, 콘솔 에러 0 · pageerror 0 · 4xx/5xx 0 · 실패 요청 0, 깨진 이미지 0(17장), 가로 스크롤 0(390 390/390 · 1440 1440/1440). 스크린샷 `downloads/mentor_23years_390_top.png`.

## mentor.html — 좋은 아침 · 사료 기부 자동 누적(2003~, ing) · 돌잔치·수익금 1% · 봉사 5건 · 언론·기록 56건 · 수강 후기 · 그물망 지구 — 2026-12-25 19:4x

- 계기: 부원장님 "[전체 반영해 줘]" + 추가 지시 "매달 기부 량을 체크해서 계속 오르게 해줘 ing니까" · "강의나 참관도 ing로하고" · "모션은 g-series… 움직이는 것" → "그물망 지구". 원자료 `work_mentor_donations/donations_found_20261225.md`·`donations.json`·`monthly_ledger.csv`.
- 커밋 `66f17d3`(mentor.html 1,079+, 13− · data/donations.json 신규 1파일) → 이 기록 커밋. main = gh-pages 동기화. Pages build `66f17d3` **built**. 라이브 `https://t01051327575-bit.github.io/goodmorningpet-home/mentor.html` HTTP 200, md5 `ba727e3f565d130ad906a5b64f149d47` (152,743B) = 로컬 일치. `data/donations.json` HTTP 200, md5 `e697a6a000557b91520c854ae9711fb9` (91,351B) = 로컬 일치. 단축 `https://is.gd/q3Qcue` 301 → 302(방문 카운터) → 같은 페이지.
- **'좋은 아침' 문구**: 히어로 리드 첫 줄(`좋은 아침을 맞이하길 바라는 마음으로 문을 연 굿모닝펫.`), 01 소개 첫 문단, 02 병원 섹션 설명에 반영.
- **04 나눔 — 사료 기부 자동 누적(ing)**: `data/donations.json` fetch(200) → `since:2003-05`·`monthly.kg:300`으로 **(이번 연·월−2003-05)+1개월 × 300kg** 을 Asia/Seoul 기준 계산. 2026-12 = 284개월 → **85,200kg · 85.2톤 · 10톤 트럭 8.5대**, 카운트업 애니메이션. 매달 1일 자동 +300kg(2027-01 목업 → 285개월·85,500kg·85.5톤·8.6대 확인). `extraKg[]`·`entries[]`(kg 숫자, feed_monthly 제외) 합산 확장(목업 +700kg → 85,900kg, 미래 월 제외). `monthlyLedger` 284칸 = 한 달 한 칸 그리드(역산 264 · 증빙 대기 20 · 이번 달 금색 1). 진행형 배지 `2003.05 ~ 현재 진행 중 · ing` · `누적 사료 — 지금도 매달 +300kg씩 쌓입니다`.
- **정직 각주 유지**: 2003~2014 월별·보호소별 수령 내역 없음, 발표(블로그 2025-08-12) 기준 역산임을 명시. 공식 증빙 2022-12-30 남양주유기견보호소 현물 14,639,400원(기부금영수증 링크). 돌잔치·수익금 1%·1년 2~4회 사료 카드(막내 돌잔치 축의금 전액 — 날짜·금액·보호소·아이 이름 노출 없음). 봉사 5건 타임라인(2015 화성 희망이네 · 2016 천안 · 2017 밀양 · 2024·2025 포천 너와함개냥) 출처 링크.
- **ing 통일**: 강의 `3,000명+` · `1~6기` 카드에 `지금도 이어지는 중 · ing` / `1~6기 진행 · ing` 배지, 참관·실습·방문 `500여 명+` · 학생 `100여 명+` + `계속 진행 중 · 지금도 참관·실습·방문이 이어지고 있습니다 (ing)` · 각주 `지금도 진행 중(ing)`. 숫자는 JS 상단 `NUMS` 객체(lectureTotal·lectureRounds·visitTotal·studentTotal) + `data-num`으로 분리(이번 배포 수치는 기존 그대로).
- **수강 후기**: 02 병원 `#voices` 아래 `#class-voices` — 만족도 4.77(1기)·4.99(2기)·4.6(3기) + 기사 인용 원문 9장(1기 4 · 2기 4 · 루이첸 35명 1, 비식별) + 출처 링크. 펫메이트 보호자 5개와 섹션 분리.
- **06 언론·기록 56건**: 새 섹션 `#press`(alt), 핵심 기록 7칸(뉴스1 대상 6367453 · 루이첸 6277423 · 비둘기 421/0009219558 · KBS · MBN · 비마이펫 979명 · X Caliber XoQ8SceOVuM) + 탭 4개 — 언론·방송 14 / 수의 전문지(데일리벳) 21 / 연재 칼럼(헬스경향) 20 / 영상 1 = **56건**, URL은 원자료 그대로. FAQ 05 유지, 더 보기 06→07, 푸터·내비 `언론·기록` 추가. 원자료 검증 메모("curl 403") 노출 제거. 나이 라벨(노령·시니어) 0건(외부 칼럼 제목 3건은 '오래 함께한 아이'로 정리).
- **그물망 지구 모션**(`g-series-guide` 읽기 전용 참조 — 저장소 미수정): 03 G-시리즈에 `#globe-block`(다크 그린) + `#globeCanvas` — honeycomb.js의 2D Canvas 골드버그 다면체(셀 92 · 노드 26 = A~Z) 회전, 펄스·A~Z 알파벳·마우스 패럴랙스. 보일 때만 회전(IntersectionObserver), `prefers-reduced-motion` 정지·정적 1프레임, 탭 비활성 시 정지. 390 실측 60fps·회전 yaw 0.745→0.901, 1440 yaw 0.745→0.901. 카드·gstat 호버 리프트, 카운트업 유지.
- **유지**: 무한 마퀴 캐러셀 6장(1440 `-122.31→-220.43px` · 390은 화면 안일 때 `-39.46→-126.07px`), 광고 없이 23년, 참관 안내 하단 보조 박스, `og:image`(og-mentor.png)·OG/트위터 메타·JSON-LD **손대지 않음**(diff 0).
- **라이브 검증(1440·390)**: HTTP 200 · 가로 스크롤 0(`scrollWidth==clientWidth`) · 콘솔/페이지 에러 0 · 4xx/5xx 0(301 is.gd·302 카운터만) · 실패 요청 0 · 깨진 이미지 0(17장) · reveal 잔여 0 · donations.json fetch 200 · 셀 284(역산 264·대기 20·이번달 1) · 기사 56건(pitem 56), 탭 전환 14/21/20/1 · 후기 9장 + 점수 3칸 · 넘침 요소 0. 스크린샷 `downloads/mentor_full_390_top.png` · `mentor_full_390_donations.png` · `mentor_full_390_media.png` (+ `mentor_full_390_donations_ledger.png`·`_media_list.png`·`_globe.png`·`_reviews.png`·`_sharing_ing.png`).

## mentor.html — 04 나눔 숫자 중복 정리(누적 3,000명+ · 1~6기) · 참관 500여 명·학생 100여 명 — 2026-12-25 18:1x

- 계기: 부원장님 원문 "강의 들은 사람 누적 3천명" + "참관 실습 방문을 하나로 합쳐 / 500여명 / 학생 100여명".
- 커밋 `477eb42`(mentor.html, 35+, 15−) → 이 기록 커밋. main = gh-pages 동기화. 라이브 `https://t01051327575-bit.github.io/goodmorningpet-home/mentor.html` HTTP 200, md5 `6d8f4b8d9b6f54bc2e73796c37f37d9e` (77,448B) = 로컬 일치. 단축 링크 `https://is.gd/q3Qcue` 301 → 302(방문 카운터) → 같은 페이지·같은 md5. Pages build `477eb42` built.
- **04 나눔 숫자 4칸 → 2칸**: 히어로와 겹치던 `4.6~4.99점`·`300명`·`26종` 제거. `3,000명+`(누적 수강·강연 참여 인원 — 아이해듀·컨퍼런스·연수교육·웨비나·특강 누적, 골드 테두리 리드 카드) · `1~6기`(아이해듀 「동물병원 원내 실무과정」 연자). 히어로 만족도 라벨은 `아이해듀 원내 실무과정 만족도`로(`1~6기` 중복 제거), 300명 라벨은 그대로. 강의·발표 카드 끝에 "이렇게 해 온 강의·발표를 모두 합치면 누적 참여 인원은 3,000명이 넘습니다." 한 문장 추가. 카운트업 `data-count="3000"`이 `3,000`(천단위 쉼표)으로 멈추도록 `runCount`에 `toLocaleString('en-US')` 적용(기존 23·300·26 등 값은 그대로).
- **참관 다녀간 곳 4칸(87/17/4/13) → 2칸**: `500여 명` 참관·실습·방문(국내외 동물병원·수의사·관계자 등, 세부 지역 한 줄) · `100여 명` 학생(수의대·관련 학과 실습·방문, 건국대·경북대·충남대·전남대 등). 각주 `2026년 12월 기준 누적(참관·실습·방문 합산)` 1줄로 교체. 페이지에 옛 숫자 `87명`·`17곳`·`4곳`·`13명` 잔존 0(본문·FAQ·JSON-LD·푸터).
- **유지**: 히어로 사진 캐러셀 6장+무한 마퀴(트랙 transform 1440 `-130.37 → -252.69px` · 390 `-28.87 → -115.48px`, 1.5초), "광고 없이 23년" 문구, 펫메이트 보호자 인사글 5개, `og:image`(og-mentor.png), JSON-LD 1블록 — 모두 손대지 않음.
- **라이브 검증**: 1440·390 가로 스크롤 0(`scrollWidth==clientWidth`), 콘솔 에러 0, pageerror 0, 4xx/5xx 0(301 is.gd·302 방문 카운터만), 실패 요청 0, 깨진 이미지 0(17장), reveal 잔여 0, 카운트업 최종값 23/300/26/3,000/500/100, 히어로 23/4.6~4.99점/300명/26종, 나눔 3,000명+/1~6기, 참관 500여 명/100여 명. 스크린샷 `downloads/mentor_3000_390.png`(04 나눔 숫자) · `downloads/mentor_500_390.png`(참관 다녀간 곳) (+1440판 `mentor_3000_1440.png`·`mentor_500_1440.png`, 전체 `mentor_3000_390_full.png`).

## mentor.html — 유희진 개인 소개 중심 개편: 광고 없이 23년 · 펫메이트 보호자 인사글 5개 — 2026-12-25 18:0x

- 계기: 부원장님 원문 "광고을 하지 않고 23년간 기존 보호자 소개로 이어온 병원 이런 것도 넣거 / 펫메이트에 보호자가 쓴 인서글 같은것도 있을텐데 / 그런 것을 넣으면 어때?" + 방향 수정 "나를 소개하고 나를 강조하는 거야 / 참관 소개라기보다는 / 내가 어떤 일을 하는 사람인지, 진심으로 일하는 사람인지 보여주는 거지".
- 커밋 `5e24db0`(mentor.html, 143+, 49−) → 이 기록 커밋. main = gh-pages 동기화. 라이브 `https://t01051327575-bit.github.io/goodmorningpet-home/mentor.html` HTTP 200, md5 `e130f04ed46174108aa7c0ee24b5c368` (76,431B) = 로컬 일치. 단축 링크 `https://is.gd/q3Qcue` 301 → 같은 페이지·같은 md5. Pages build `5e24db0` built.
- **톤·무게중심(참관 → 사람 중심)**: 히어로 H1 `유희진 / 광고 없이 23년, 진심으로 일하는 사람`, 배지 `광고 없이 23년 · 기존 보호자의 소개로 이어온 병원`, 리드 "2003년… 보호자 응대·근무 체계·예방의학 운영·교육과 시스템은 제가 맡아 왔습니다… 그 진심이 제가 해 온 일입니다", 주요 숫자 23년 / 4.6~4.99점(아이해듀 1~6기 만족도) / 300명(킨텍스) / 26종(G-시리즈), CTA `어떤 사람인지 보기`·`보호자님이 남긴 말`(무료 참관 신청 CTA 제거). 01 소개 맨 앞에 초록 creed `"광고 없이 23년, 기존 보호자의 소개로 이어온 병원."` 전면 배치, `진심경영멘토` 정의·본문 3문단 재작성. 02 병원 제목 `광고 없이 23년, 기존 보호자의 소개로 이어온 병원`, 그 아래 `보호자님이 남긴 말`(#voices). 04 나눔 제목 `혼자 쓰던 것을, 동료 병원과 나눕니다` · 나눔 숫자 4칸(1~6기 / 4.6~4.99점 / 300명 / 26종) · 강의 카드, 진한 초록 `cta-band`였던 참관 유도는 흰색 `.observe` 보조 안내(`현장을 보고 싶으실 때 · 나눔의 일환으로, 참관은 무료입니다`)로 낮춤. 참관 숫자 87/17/4/13은 `나눔의 보조 지표`로 유지.
- **펫메이트 보호자 인사글**: 출처 `펫메이트mini <보호자님X굿모닝펫 마음모음집>`(https://blog.naver.com/petmate-mini/223818578696 — `good.pet-mate.net/1st/`의 '댓글로 보는 굿모닝펫') 2024년 보호자 댓글 카드 12개를 이미지에서 판독, 5개 비식별 발췌(이사 간 뒤에도 찾아오는 / 7~8년째 / 14년째 / 16살 아이 / 장기 내원 보호자님 — 닉네임·아이 이름·지역 삭제, 띄어쓰기만 정리). 1개 feature(2열 전체) + 4개 2×2 카드, 출처 링크·비식별 처리 문구 표기.
- **의료광고·개인정보 점검**: 치료 효과 단정·비교·최고/1등 표현 0, 실명·아이 이름·연락처·사진 0. '뛰어난 실력'·'수술 잘 마치셨다' 등 결과·실력 표현은 인용에서 제외.
- **유지**: 히어로 사진 캐러셀 6장+무한 마퀴(트랙 transform 1440 `-134.14 → -255.11px` · 390 `-26.95 → -113.56px`, 1.5초 간격), 참관 숫자 87/17/4/13, 마스킹 배지 0, 7섹션, `og:image`(`og-mentor.png`), JSON-LD(WebPage/Person/VeterinaryCare/FAQPage — WebPage name·Person description만 새 제목·톤으로 갱신). `title`·`og:title`·`twitter:title` = `유희진 — 진심경영멘토 · 광고 없이 23년, 진심으로 일하는 사람`, `og:description`·meta description 갱신.
- **라이브 검증**: 1440·390 가로 스크롤 0(`scrollWidth==clientWidth`), 콘솔 에러 0, pageerror 0, 4xx/5xx 0, 실패 요청 0, 깨진 이미지 0(17장), reveal 잔여 0, 보호자 인용 카드 5, 참관 87/17/4/13 · 히어로 23/4.6~4.99점/300명/26종. 스크린샷 `downloads/mentor_review_390.png`·`downloads/mentor_review_1440.png`(+`_full.png`, 섹션별 `_about`·`_voices`·`_sharing`).
- 참고: 펫메이트 병원 index(1st)·Petmate-mini `굿모닝펫` 카테고리 952개 제목 전수 확인 — 보호자 인사글은 이 마음모음집 한 곳(2024년 댓글 12개). 네이버 플레이스 방문자 리뷰(4.7점)는 펫메이트가 아니라서 넣지 않음.

## mentor.html 히어로 사진 캐러셀 — 가로 연속 흐름(마퀴) 모션 — 2026-12-25 17:4x

- 계기: 부원장님 지시 "g-series-guide `#recent-tools` 이런 식으로 돌아가게 만들자 / 모션 넣기로 했잖아" → 히어로 사진 캐러셀을 페이드 전환에서 **가로로 끊임없이 흐르는 카드 트랙(무한 마퀴)**으로 교체.
- 커밋 `97e2b51` (main = gh-pages). 라이브 `https://t01051327575-bit.github.io/goodmorningpet-home/mentor.html` md5 `61a73e5621b971d51b6029406e307656` (67,572B) = 로컬 일치, HTTP 200. 단축 링크 `https://is.gd/q3Qcue` → 같은 페이지(200·같은 md5).
- **모션 방식**: 6장 카드(사진+캡션) 한 세트 뒤에 JS로 같은 세트를 복제해 `requestAnimationFrame`으로 트랙 `translate3d`를 연속 이동(5.2초/장, 1440 약 82px/s·390 약 58px/s, 6장 한 바퀴 약 31초). 세트 폭을 넘으면 복제 세트로 이어져 끊김 없이 무한 루프. 카드 폭 82cqw, 간격 12px(모바일 10px), 좌우 30px 페이드. 외부 라이브러리 0, 순수 CSS/JS.
- **조작 유지·보강**: 마우스 호버·터치 중 일시정지(터치는 뗀 뒤 4초 후 재개), ❚❚/▶ 버튼, ‹ › 이전·다음, 점 6개(누르면 해당 사진으로 부드럽게 이동), 좌우 드래그 스와이프(놓으면 가까운 카드에 정렬). `prefers-reduced-motion: reduce`면 정지 상태(▶)로 시작, 숫자·reveal 즉시 표시.
- **그대로 유지**: 사진 6장·캡션 6개, 참관 숫자 87/17/4/13, 히어로 숫자 23/2.5/26, 마스킹 배지 없음, 7섹션, `og:image`(`og-mentor.png`), JSON-LD, head 메타(변경 전과 문자 단위 동일).
- **라이브 검증**: Pages build `97e2b51` completed success. 1440/390 가로 스크롤 0, 콘솔 에러 0, 4xx/5xx 0, 실패 요청 0, 깨진 이미지 0(트랙 이미지 12/12 로드), reveal 잔여 0, 참관 87/17/4/13·히어로 23/2.5/26 유지. 트랙 transform 2시점 변화: 1440 `-323.67px → -548.13px`(2.75초), 390 `-16.36px → -178.81px`(2.81초). 일시정지 정지·재생 재개 확인. 스크린샷 `downloads/mentor_motion_1440_t1.png`·`downloads/mentor_motion_390_t1.png`·`downloads/mentor_motion_390_t2.png`.
- 참고: `g-series-guide` 저장소는 손대지 않음(요청 범위 밖). 그 페이지 `#recent-tools`는 실제로는 정적 2열 그리드지만, 부원장님이 가리킨 "돌아가는" 느낌을 히어로 사진 트랙의 연속 가로 흐름으로 구현함. 같은 페이지 강의·교육 실적에 옛 숫자 `42명 무료 참관`이 남아 있음(별도 확인 필요).

## mentor.html 리뉴얼 — 중복 제거 · 참관 전수 재집계 · 사진 캐러셀/모션 — 2026-12-25 16:5x

- 계기: 유희진 부원장님 지시 "나도 내 소개 카톡에 링크로 올릴거야 / 중복되는 같은 내용 빼 / 그리고 저것보다 훨씬 더 많아" + 추가 피드백 "마스킹 이름 배지는 빼고 숫자 요약 카드만 / 이미지도 있는 게 좋겠다 / 돌아가는 모션 이미지도 넣고".
- 커밋 `21bd3d2` (main = gh-pages). 라이브 `https://t01051327575-bit.github.io/goodmorningpet-home/mentor.html` md5 `3b5b06d04afc7b3e2ac11264752751b0` (61,326B) = 로컬 일치, HTTP 200. 단축 링크 `https://is.gd/q3Qcue`.
- **중복 제거(3~4회 반복 → 1회)**: 상단 요약 카드("한눈에 보기")·프로필 표·"숫자로 남은 네 가지" 섹션·award 스트립·FAQ 6문항을 없애고, ① 히어로(이름·직함·한 줄·숫자 4개) ② 소개(본문+주요 이력+수상) ③ 병원 3가지 ④ G-시리즈 ⑤ 나눔(굿모닝펫 투어) ⑥ FAQ 3문항 ⑦ 더 보기로 정리. 정보 손실 없이 각 내용은 한 자리에만.
- **참관 재집계(전 42명·15곳·3곳·11명 → 후 87명·17곳·4곳·13명)**: 기존 42명은 설문 39명 + 원내 3명(장봉환·유희진·김슬기)이 섞여 있었고 2026-10-21 이후 기록이 빠져 있었다. 추가 확인: 바오밥 3명(12-15), 홍정희 원장(문막), 손영민 수의사, 10/13 함께 오신 실장님, 김현욱 원장·유미나 박사(12-09), 김윤서(건국대)·신지혜(전남대) 실습생, 이지훈(2022~23), 2.13 실습생 → 국내 51명. 여기에 중국 루이첸 동물병원 수의사 방문단 35명(2026-09-03, 뉴스1)과 존슨 창 WVA 회장(2024-03-29) → 87명. 동물병원 17곳(국내 16+루이첸), 수의대 4곳(건국대·경북대·충남대·전남대) 학생 9명, 원장 13명. 마스킹 배지 39개는 전부 삭제하고 숫자 카드 4개만 남김. 근거표 `/workspace/work_mentor_rebuild/참관_재집계_20261225.md`.
- **사진(7장 신규, `assets/img/mentor/`)**: 캐러셀 6장(수상 단독 19.jpg, 수상 3인 16.jpg, 강의 희진_강의_모습.jpg, 충북대 특강 1.강의-충북대.png, 병원 외관 hospital-front.jpg, 오픈 수술실 open-surgery-room.jpg — 모두 4:5 800×1000 JPG) + G-시리즈 모바일 화면(NIMS-모바일390-상단, 640×996). 병원 섹션에 기존 수술실 사진 4장(640px) 유지. 병원 외관·강의 사진은 2026-09 중국 루이첸 방문단 사진임을 캡션에 명시.
- **모션**: 순수 CSS/JS(외부 라이브러리 0) — 자동 전환(5.2초)+페이드+Ken Burns(6.8s scale 1→1.075), 점 6개·‹ ❚❚ › 버튼, 터치 시 4초 정지·호버 정지, 화면 밖이면 정지. 숫자 카운트업(히어로 23·2.5·26, 참관 87·17·4·13), 섹션 fade-up. `prefers-reduced-motion: reduce`에서 전환·애니메이션 정지(첫 사진 고정·숫자 즉시 표시·reveal 즉시 노출).
- **라이브 검증(1440·390)**: 가로 스크롤 0(1440/390), 콘솔 에러 0, pageerror 0, 4xx/5xx 0, 깨진 이미지 0, reveal 잔여 0, 카운트 최종값 87/17/4/13·23/2.5/26, 캐러셀 자동 0→1 + transform scale 확인. 스크린샷 `downloads/mentor_live_1440_top.png`·`mentor_live_1440_full.png`·`mentor_live_390_top.png`·`mentor_live_390_full.png`·`mentor_live_390_carousel_a.png`·`mentor_live_390_carousel_b.png`·`mentor_live_1440_carousel_b.png`.
- 남긴 것: 참관 통계의 '수'는 이름이 확인된 기록만 세었고 성함 미확인 2명·함께 오는 분은 포함하지 않음(별도 근거 없음). G-시리즈 26종 명칭은 12월 최신 `g-series-guide/app.js` 기준으로 맞춤(구 mentor.html의 옛 명칭 교체: G-I-N 질문수첩·G-M-N 온보딩·G-W-N 체중관리·G-X-N 미내원·G-Y-N 백신검진·G-Z-N 제로청소 등).

## 진료 신청(apply.html) 카톡 썸네일 리뉴얼 — 2026-12-23 11:4x

- 계기: 유희진 부원장님 지시 "진료 신청링크 … 섬네일 색도 바꾸고 이달의 주요 뉴스도 섬네일에 보이게" — 홈페이지 스카이블루·딥네이비 톤으로 새 카드 제작.
- 새 파일 `assets/img/og-apply-202612.png` (1200×630 PNG, 388,978 bytes). 생성 스크립트 `/workspace/work_1223_apply_og/build.py`. 기존 `assets/img/og.jpg`(홈페이지 메인, 월별 자동 교체)와 다른 파일이라 손대지 않음.
- 카드 내용: 배지 `분당 굿모닝펫동물병원 · 진료신청` / 타이틀 `스무 살까지 건강하게, 진료 신청` / 서브 `신환 · 1년 이상 오랜만에 오시는 보호자님도 미리 신청해요` / 딥네이비 박스 `📌 12월 주요 안내` — `12/22(화)~27(일) 진료 휴진 (22~24 물품 구매 가능)` · `12/28(월)부터 정상 진료 · 비대기 08:30~10:30` / 하단 `굿모닝펫동물병원 · 평생 주치의와 함께 스무 살까지`.
- `apply.html` head 메타만 수정(9+, 3-): `og:title` `스무 살까지 건강하게, 진료 신청 | 분당 굿모닝펫동물병원`, `og:description`(신환·오랜만 + 12월 안내), `og:image`·`twitter:image` = `assets/img/og-apply-202612.png?v=20261223`, `og:image:width` 1200 · `height` 630 · `og:image:alt`, `twitter:title`·`twitter:description` 추가. **본문·폼·SAVE_URL 로직 무변경.**
- 커밋 `a8bc6d0`. `main` = `gh-pages` 양쪽 푸시.
- **라이브 검증(2026-12-23 11:4x KST)**: `apply.html` HTTP 200, md5 `d164f5ecb11f1a7af1aa1e27501bd4a1` 로컬 일치. `og-apply-202612.png?v=20261223` HTTP 200 `image/png` 388,978 bytes, md5 `9b5e92c5337587613948d9787d23a139` 로컬 일치. 라이브 Chrome에서 `og:image`·`twitter:image`·`h1` 확인, 400px 축소 시 가독 확인.
- 남긴 것: 카드의 12월 안내 날짜(12/22~27 휴진·12/28 정상 진료)는 12/28이 지나면 문구 갱신 필요. 카톡은 공유 이력 링크의 썸네일을 캐시하므로 기존 링크는 옛 카드가 보일 수 있음. `apply-full.html`은 이번 지시 범위 밖이라 그대로.

## 업체 발송용 링크 /thanks/ — 2026-12-21

- 계기: 사용자 지시 "업체에 보내는 건 원장님 상 받은 것으로 썸네일 이미지 넣자".
- `thanks/index.html`: 수상 사진 썸네일(`assets/img/og-thanks.jpg`, 생성 `tools/make_og_thanks.py`)을 보여 주고 JS로 홈페이지 첫 화면으로 이동. 매달 색 교체 대상 아님. 메인 `og.jpg`는 그대로.

## 썸네일(og.jpg) 매달 색 자동 교체 — 2026-12-21

- 계기: 사용자 지시 "홈피 섬네일 색상도 매달 바꿔".
- `assets/img/og/og-01.jpg`~`og-12.jpg` 12장 추가(생성: `tools/make_og_monthly.py`). `assets/img/og.jpg`는 이번 달(12월 와인) 파일로 교체. **og.jpg를 직접 고치면 다음 날 자동으로 되돌아가므로 `og/` 폴더의 월별 파일을 고칠 것.**
- `.github/workflows/monthly-thumbnail.yml`: 매일 00:07 KST 확인, 달이 바뀐 날만 og.jpg 교체 후 `main`·`gh-pages` 푸시. HTML은 수정하지 않음.
- 12월 카드(`og-12.jpg`)에만 크리스마스 리스 추가(`wreath()`), 1월 1일 자동 교체 때 함께 사라짐.
- 문구: 당일 접수 `08:30–11:00` → `08:30–10:30`(홈페이지 본문과 통일), `23년` 삭제(해가 바뀌어도 맞게), 직통 전화번호 제외.

## 12/21(월) 비대기 마감·오늘 진료 종료 반영 — 2026-12-21 17:1x

- 계기: 사용자가 공식 홈페이지 모바일 화면(오후 5:07 `현재 오후 5:07 · 수술 중` 배지) 스크린샷과 함께 **"비대기 마감 오늘 진료 종료로 올려줘"**라고 요청.
- 기존 동작: 월·화 14:00–18:00은 `수술 중`(초록 점), 18:00 이후 `오늘 진료 종료`. 수요일 14시 이후 `오후 휴진`, 목요일 17시 이후는 기본값 `휴진`. 연말은 `SHOP_ONLY`(12/22~24) → 09:00–17:00 `진료 휴진 · 물품 구매 가능`, `HOLIDAY_OFF`(12/25~27) → `정기휴진 · 키오스크 24시간`. 17:00에 상태가 따로 바뀌는 규칙은 없었음.
- 커밋 `b9a7a2b`. `main` = `gh-pages`.
- **index.html · preview-v2.html**(같은 블록): `var CLOSED_EARLY = { "2026-12-21": 17 };` 추가, 월~수 분기의 14–18시(`수술 중`) 검사 앞에 `else if (CLOSED_EARLY[now.ymd] && h >= CLOSED_EARLY[now.ymd]) { state = "closed"; label = "비대기 마감 · 오늘 진료 종료"; }` 추가 → 오늘 17:00~24:00 `현재 오후 5:xx · 비대기 마감 · 오늘 진료 종료`(회색 점·기본 글자색).
- **preview-v3/v3.js**: 같은 날짜 조건일 때 `#today` 문구 `비대기 마감 · 오늘 진료 종료`.
- **로컬 검증(playwright 가짜 날짜)**: 12/21 16:59 `현재 오후 4:59 · 수술 중`(초록) · 17:00 `현재 오후 5:00 · 비대기 마감 · 오늘 진료 종료` · 23:30 같은 문구 · 12/22 08:30 `물품 구매 전 · 오전 9시부터` · 12/22 10:00 `진료 휴진 · 물품 구매 가능` · 12/22 18:00 `진료 휴진 · 물품 구매 종료` · 12/23 12:00 `진료 휴진 · 물품 구매 가능` · 12/25 10:00 `정기휴진 · 키오스크 24시간` · 12/28 09:30 `진료·검진 중` · 12/28 18:30 `오늘 진료 종료`. 390px에서 배지 폭 238px·가로 넘침 0, 360·390·641·768·900·1024·1100·1280·1366·1440px 모두 넘침·겹침 0, 가짜 날짜 테스트 pageerror 0.
- **라이브 검증(17:13 KST)**: HTTP 200, 로컬 md5 = 라이브 md5 — index `f557aa6a8ecf9950b3d07b2ea2180496`(165,888 bytes) · preview-v2 `b56b9b9b4436a90edbbddedd2486f2e2`(169,778) · preview-v3/v3.js `f2fab756d7e7d9a56a80528bf8c86ff6`(8,034). 라이브 390·1280 실측 `현재 오후 5:13 · 비대기 마감 · 오늘 진료 종료`(회색 점), 콘솔·pageerror 0, 4xx/5xx 0, 가로 넘침 0. 라이브 가짜 날짜 12/22 10:00 `현재 오전 10:00 · 진료 휴진 · 물품 구매 가능`, 라이브 preview-v3 `#today` `비대기 마감 · 오늘 진료 종료`.
- 스크린샷: `downloads/home_1221_status_live_390.png` · `downloads/home_1221_status_live_1280.png`.
- 남긴 것: 자정이 지나면 기존 연말 규칙(12/22~24 `진료 휴진 · 물품 구매 가능`, 12/25~27 `정기휴진 · 키오스크 24시간`, 12/28 정상 진료)으로 자동 전환. 평일 18시 이후 일반 문구는 기존 `오늘 진료 종료` 그대로(비대기 마감 미포함) — 일반 규칙에도 붙일지는 확인 필요.

## AI 검색(GEO) 보강 — llms.txt 4대 진료·FAQPage 21문항 + 문의 카카오톡 채널 통일 + 구글 서치콘솔 소유확인 — 2026-12-18 08:4x

- 계기: 사용자 지시 "방금 만든 llms.txt랑 FAQ 21문항 홈페이지에 바로 반영" + 정정 "우리 병원은 전화 안 되네, 카톡 문의로 넣어야 해. 누르면 카톡 연결되는 걸로" + 구글 서치콘솔 소유권 확인 파일·메타 추가.
- 커밋 `7e8af08`(본문). `main` = `gh-pages`.
- **llms.txt**: `reports/geo-4키워드-진단-2026-12-18/01_llms.txt_추가문안.md`의 「4대 진료」 6절(줄기세포·엑소좀 / FMT / 치과·치과검진 / 뚜아검진 / 안전한 마취 / 오픈 수술실)을 `## 진료·검사 안내` 아래에 추가하고, 「자주 묻는 질문 — 진료 편」 8문항을 기존 FAQ 섹션 뒤에 추가. `FMT` 0→5회, `줄기세포` 0→6회, `엑소좀` 0→2회, `마취` 0→21회. 하단 기준일 `2026-12-07` → `2026-12-18` 정정(헤더와 통일).
- **문의처 카카오톡 채널 통일**: `대표 전화: 031-715-7119`·`경영부원장 직통: 010-5132-7575` 줄 삭제 → `문의·예약: 카카오톡 채널 '굿모닝펫동물병원' — https://pf.kakao.com/_kLQSn (클릭하면 카카오톡 채널로 연결, 전화 문의는 받지 않습니다)`. 공식 채널은 공개 웹 검색으로 확인(페이지 제목 "카카오톡채널 - 굿모닝펫동물병원", 주소 정자일로 55 두산위브 108동 110호·goodmpet@naver.com 일치, HTTP 200). 기존 FAQ 답변 중 카카오 확인을 안내하는 4곳, 주요 페이지·인용 시 주의에도 같은 링크.
- **index.html · preview-v2.html JSON-LD**(두 쪽 블록 동일):
  - `FAQPage` 7문항 → `02_faq-jsonld_초안.json` 21문항으로 교체(`inLanguage: ko-KR` 추가). 카카오 확인을 안내하는 답변 5곳에 `https://pf.kakao.com/_kLQSn` 링크, Q17 "예약 없이 그냥 가도 되나요?"에 "전화 문의는 받지 않습니다." 추가.
  - `VeterinaryCare`: `"telephone": "+82-10-5132-7575"` 삭제, `contactPoint` → `{contactType: "문의·예약 (카카오톡 채널)", url: "https://pf.kakao.com/_kLQSn", description: "전화 문의는 받지 않습니다…"}`(telephone 제거), `sameAs`에 채널 링크 추가, `description` 끝에 전화 문의 불가·카카오톡 채널 문의 문장 추가.
- **구글 서치콘솔 소유확인**: `downloads/google08b8818170f4beda.html` → 저장소 루트 `google08b8818170f4beda.html` 복사(53B, 내용 일치), `index.html` `<head>`에 `<meta name="google-site-verification" content="pIQBX-y7-do7_berGMtxeOwG7EhJr6iINQCM2KGdmZE" />` 추가(robots 메타 바로 아래).
- **로컬 검증**: index·preview-v2 JSON-LD JSON 파싱 정상(@graph: VeterinaryCare·FAQPage), FAQ 21문항·카카오 링크 답변 5개, JSON-LD 안 병원 대표·직통 전화번호(031-715-7119·010-5132-7575) 0건(응급 협력 2차 병원 031-781-2992는 유지).
- **라이브 검증(08:4x KST)**: HTTP 200, 로컬 md5 = 라이브 md5 — index `9c6dd6af7967b5d630c90f13491714e0`(165,236 bytes) · preview-v2 `2926de9d40094f8067ce6ba1182c2afb`(169,031) · llms.txt `d02dc95bec5c34ec11e84255afff2750`(22,644) · google08b8818170f4beda.html `fc0dbeb37296077dafc73ebc17ce53fc`(53). Playwright(1440·390): index·preview-v2 콘솔 에러 0·pageerror 0·4xx/5xx 0·가로 넘침 0, 라이브 DOM JSON-LD 파싱 정상(21문항), `google-site-verification` 메타 확인.
- **남긴 것**: `index.html`·`preview-v2.html` 화면 본문의 phone-card `운영 · 참관 · 협업 문의 010-5132-7575`(2곳)와 `#contact` 앵커 '카카오톡 문의' 버튼(헤더·퀵바·증상 카드)은 이번 지시 범위 밖이라 그대로 — 카톡 채널 direct 링크로 바꿀지 확인 필요. 화면 FAQ `<details>`는 기존 7문항 그대로(JSON-LD 21문항에는 건강관리표·미용 2문항 없음). `mentor.html` FAQ는 멘토·G-시리즈용이라 그대로, `index-legacy.html`은 미링크 레거시(구 010-5132-7575·031-715-7119 유지)라 손대지 않음.
- 스크린샷: `downloads/geo_llms_faq_live_index_pc.png`(1440) · `downloads/geo_llms_faq_live_index_m.png`(390).

## 12/22~24 물품 구매 가능 반영 — 2026-12-18 07:2x

- 계기: 사용자가 운영 정보를 추가로 확인해 줌 — **"12월 22일(화)·23일(수)은 진료 휴진이지만, 12월 22일(화)~24일(목) 동안 병원은 오픈하니 사료·약·영양제 등 물품 구매·수령은 가능"**. 25(금)~27(일) 정기휴진(건물 외부 무인 키오스크 24시간) · 28(월) 정상 진료. 직전 커밋 `941295b`는 "12/24 물품 구매 가능 여부 확인 안 됨"으로 남겼던 부분을 이번에 확정.
- 커밋 `ccc2620`(본문) + `9d17987`(필독 문구 줄바꿈 정리). `main` = `gh-pages` 양쪽 푸시.
- **index.html · preview-v2.html**
  - 상단 공지 바 full `12월 22일(화)~27일(일) 진료 휴진 · 22~24일은 물품 구매 가능 · 28일 정상 진료` / short `12/22~27 진료 휴진 · 22~24 물품 구매 · 28 정상`.
  - **공지 바 짧은 문구 구간 확대**: full 문구가 768~900px에서 넘쳐 `@media (min-width:641px) and (max-width:960px)`로 short를 쓰게 함(961px부터 full, 1024px 이상 실측 여유).
  - 휴진 안내 카드: `12월 22일(화)~27일(일)은 진료를 쉽니다. 22일(화)~24일(목)은 진료 없이 사료·약·영양제 등 물품 구매·수령은 가능하고, 25일(금)~27일(일)은 정기휴진(건물 외부 무인 키오스크 24시간)입니다. 12월 28일(월)부터 정상 진료합니다.`(24시간은 nowrap으로 줄바꿈 방지).
  - `목요일 · 물품 구매` 카드에 `12월 22일(화)~24일(목)도 같은 시간(오전 9시~오후 5시)에 물품 구매·수령이 가능합니다.` 한 줄 추가.
  - 섹션 도입문·비예약 대기 `대상·운영일`·시간표 caption에 22~24일 물품 구매만 가능 병기.
  - **실시간 운영 상태 JS**: `SHOP_ONLY = {2026-12-22, 2026-12-23, 2026-12-24}` → 09:00–17:00 `진료 휴진 · 물품 구매 가능`, 09시 전 `물품 구매 전 · 오전 9시부터`, 17시 후 `진료 휴진 · 물품 구매 종료`. `HOLIDAY_OFF = {2026-12-25~27}` → `정기휴진 · 키오스크 24시간`. 목요일 일반 규칙 문구도 `물품 구매만` → `물품 구매 가능`으로 통일.
- **apply.html · apply-full.html**: `infoCard()` 진료 칸 pink 두 줄 `12월 22일(화)~27일(일) 진료 휴진 / 22~24일은 물품 구매 가능 · 28일(월) 정상 진료`. `MUSTREAD()` 📅 `12월 22일(화)~27일(일)은 진료를 쉽니다 · 22일(화)~24일(목)은 진료 없이 사료·약·영양제 등 물품 구매·수령 가능(오전 9시~오후 5시) · 12월 28일(월)부터 정상 진료`.
- **visit.html**: 상단 `방문 가능` quick을 `12월 22일(화)~27일(일) 방문·미팅 불가`로(방문·미팅은 불가임을 분명히), 04 노트 첫 줄에서 `진료 휴진이지만 22~24일은 물품 구매·수령 가능(오전 9시~오후 5시 · 카톡 goodpet 사전 확인), 25~27일 정기휴진(무인 키오스크 24시간), 28일부터 정상`으로 구분.
- **vet-apply.html**: 참관 일시·희망일 hint `12월 22일(화)~27일(일)은 진료 휴진으로 참관이 없고, 12월 29일(화)부터 다시 진행합니다`, 날짜 change 경고 문구도 `12월 29일(화)로 맞춰 주세요`로 수정.
- **llms.txt**: `연말 일정 안내(2026-12-18 기준)` — 22~27 진료 휴진, 그중 22~24일 물품 구매·수령 가능(오전 9시~오후 5시), 25~27일 정기휴진(키오스크 24시간), 28일 정상. 진료·근무 체계 줄에도 2026-12-22~24일 병기.
- **preview-v3(8쪽)**: 상단 바 `12/22~27 휴진 · 22~24 물품 구매 · 12월 감사 떡 안내`, index 휴진 카드 문구·care `#thursday` 콜아웃에 22~24일 물품 구매 가능 추가, `v3.js` 오늘 운영 문구도 날짜 인식(22~24일 `물품 구매·수령 가능`, 25~27일 `연말 정기휴진 · 외부 무인 키오스크 24시간`).
- **로컬 검증(playwright, 07:1x)**: 공지 바 가로 넘침 0 — 1440·1280·1100·1024·1000·961·960·900·860·800·768·720·700·641·640·390·360 전부 `scrollWidth == clientWidth`, 모바일 320px에서도 짧은 문구 246px로 잘림 없음. 가짜 날짜 상태 확인 — 12/21 월 `진료·검진 중` · 12/22 10:00·14:30 `진료 휴진 · 물품 구매 가능` · 12/22 18:00 `진료 휴진 · 물품 구매 종료` · 12/23 08:30 `물품 구매 전 · 오전 9시부터` · 12/24 12:00 `진료 휴진 · 물품 구매 가능` · 12/25·12/27 `정기휴진 · 키오스크 24시간` · 12/28 `진료·검진 중` · 12/31 목 `물품 구매 가능`. index·preview-v2·apply·apply-full·visit·vet-apply·preview-v3 390/1280 콘솔·pageerror 0, 가로 넘침 0. vet-apply 12/22 선택 시 경고 노출, 12/29·12/23은 기존 문구대로.
- **라이브 검증(07:2x KST)**: HTTP 200, 전 수정 파일 로컬 md5 = 라이브 md5 — index `59f0ef607f206db2c2e658deaa209d1e`(156,227 bytes) · preview-v2 `d99bdc571bed5ae10cee646c45381bfa`(160,117) · apply `1f5adb151f8223b8350553cbe802ce52`(539,282) · apply-full `655f7980ed43f140f9aeff3dab7a52ca`(513,154) · visit `97ad0f029d1a651a703704a3f94be58c`(29,032) · vet-apply `b05d325ad3c95deef3550ce37e400d09`(84,674) · preview-v3/index `d3dd6621afd83f6e8285d174e9cb3435`(28,054) · preview-v3/care `78f203646e988cc33e98ad6079c5612f`(24,014) · preview-v3/v3.js `3c33a499448a857adea69e4ca799dfed`(7,799) · llms.txt `cab4d0dccf9c6a79a919e497c5693114`(12,385). 라이브 390·768·1280 공지 바 넘침 0·콘솔 에러 0, 라이브에서도 가짜 날짜 상태 문구 동일.
- 스크린샷: `downloads/home_1224_live_mobile_notice.png` · `home_1224_live_desktop_notes.png` · `home_1224_live_desktop_top.png` · `home_1224_live_apply_mustread.png` · `home_1224_live_applyfull_mustread.png` · `home_1224_live_visit_notes.png` · `home_1224_live_vetapply_facts.png` · `home_1224_live_v3_notice.png` · `home_1224_pill_1222.png` · `home_1224_pill_1225.png`.
- 남긴 것: 날짜가 박힌 공지는 **12/28 지나면 내릴 것**(상단 공지 바·휴진 카드 강조 줄·목요일 카드 추가 줄·apply MUSTREAD·visit·vet-apply·llms.txt·preview-v3).
- **정정(커밋 `ff78ddc`)**: 사용자가 준 정보에 운영 시간이 없어, 공개 문안에 넣었던 `(오전 9시~오후 5시)`를 걷어냈다 — 22~24일은 `진료 없이 사료·약·영양제 등 물품 구매·수령 가능` + `오시기 전 카톡 확인`으로만 안내(목요일 안내와 같은 수준). 시간을 공개하려면 사용자 확인 뒤 `index.html`(휴진 카드·목요일 카드)·`preview-v2.html`·`apply(. -full)` MUSTREAD·`visit.html`·`llms.txt`·`preview-v3/care.html`에 한 번에 넣는다. 화면 상태 라벨의 09:00–17:00 기준은 기존 목요일 규칙 그대로 둠.
- 최종 라이브 md5(`ff78ddc`, 07:4x): index `4cdbb9fa…`(156,269) · preview-v2 `cadf7635…`(160,159) · apply `5beca8e2…`(539,217) · apply-full `8972b4b5…`(513,089) · visit `a600923c…`(29,005) · llms.txt `7b7d9dd3…`(12,435) · preview-v3/care `5080ad61…`(23,989). 라이브 390·768·1024·1280 8쪽 전부 넘침 0·pageerror 0.

## 12/22(화)~27(일) 세미나·정기휴진 공지 반영 — 2026-12-18 07:0x

- 계기: 사용자 Explore 오퍼("12/22 제주 세미나 휴진, 홈페이지·안내에 반영할게요") 실행 — 12/22(화)·23(수) 원장님 예약 0건으로 휴진 확인. 주간 정기휴진(목~일)을 합치면 **12/22~27 진료 휴진, 12/28(월) 정상 진료**.
- 커밋 `941295b`(main = gh-pages). 기존 12/08 공지(`12월 22일(화)·23일(수) 세미나 일정으로 휴진합니다`)를 기간·재진료일 포함으로 교체.
- **index.html · preview-v2.html**: ① 상단 공지 바 full `12월 22일(화)~27일(일) 휴진 · 12월 28일(월) 정상 진료` / short `12/22~27 세미나 휴진 · 12/28 정상 진료` ② 진료 안내 `휴진 안내` 카드에 강조 줄 `12월 22일(화)~27일(일)은 세미나 일정과 정기휴진으로 진료를 쉽니다. 12월 28일(월)부터 정상 진료합니다.` ③ 실시간 운영 상태 JS — `seoulNow()`에 ymd 추가, 2026-12-22·23은 `세미나 휴진`(closed)으로 표시 ④ 641~720px 공지 바 overflow 해소(nt-short 사용).
- **apply.html · apply-full.html**: `MUSTREAD()` 첫 줄에 `📅 휴진 안내 12월 22일(화)~27일(일)은 세미나 일정과 정기휴진으로 진료를 쉽니다 · 12월 28일(월)부터 정상 진료`, `infoCard()` 진료 칸에 같은 기간 pink 한 줄.
- **visit.html**: 상단 `방문 가능` quick에 `12월 22일(화)~27일(일) 휴진`, 04 방문·미팅 notes 첫 줄에 같은 기간 방문·미팅 중단·28일부터 정상 운영.
- **vet-apply.html**: 참관 일시·희망일 hint에 `12월 22일(화)은 세미나 휴진으로 참관이 없습니다`, 날짜 change 시 2026-12-22면 별도 문구로 경고.
- **llms.txt**: 기준일 2026-12-18, 진료 시간표 아래 `연말 휴진 안내(2026-12-18 기준)` 줄.
- **preview-v3(8쪽)**: 상단 바 `12/22~27 휴진 · 12/28 정상 진료 · 12월 감사 떡 안내`, preview-v3/index.html 휴진 카드 기간·문구 갱신.
- **로컬 검증(playwright)**: 공지 바 1280·1024·900·768·720·700·641·640·390 모두 `scrollWidth == clientWidth`. 가짜 날짜로 운영 상태 확인 — 12/22 오전 10시·오후 2:30·12/23 `세미나 휴진`, 12/24 `진료 휴진 · 물품 구매만`, 12/28 `진료·검진 중`. apply·apply-full·visit·vet-apply·preview-v3 콘솔 에러 0. vet-apply 12/22 선택 시 경고 문구 노출·12/29 숨김 확인.
- **라이브 검증(07:06 KST)**: HTTP 200, 전 수정 파일 로컬 md5 = 라이브 md5 — index `0e115836cfe73c3cf4e7113f57a831d6`(154,995 bytes) · apply `02a65fffa041c988239825a47dd58e01` · apply-full `927e4c1f890abb1731c018df5cc854eb` · visit `619d40751e80f859b0e8cd1ba5506cc7` · vet-apply `c68a4393ba750453103d6125a5b9d999` · preview-v2 `f49ff5c744cd4ee4e9e2133f6f8870ad` · llms.txt `e6d358217033780b9e21a222b42b2daf` · preview-v3/index `7c74e0e437f2fbd6834fec69cecbdc65`. 콘솔 에러·4xx/5xx 0, 390px 가로 넘침 0.
- 스크린샷: `downloads/home_1218_desktop_top.png` · `home_1218_desktop_closure.png` · `home_1218_mobile_top_notice.png` · `home_1218_mobile_closure.png` · `home_1218_apply_mustread.png` · `home_1218_visit_top.png` · `home_1218_vetapply_facts.png` · `home_1218_v3_notice.png`.
- 남긴 것: 날짜가 박힌 공지는 12/28 지나면 내릴 것(상단 공지 바·휴진 카드 강조 줄·apply MUSTREAD·visit·vet-apply·llms.txt·preview-v3). 12/24(목) 물품 구매 가능 여부는 확인되지 않아 문구에 넣지 않음.

## vet-apply 상단 동행 이미지(손 내미는 등반) 반영 — 2026-12-12 17:1x

- 계기: 사용자 지시(핸드오프 `🖼️ vet-apply 상단 동행 이미지 반영`) — `downloads/mentor_helping_hand.png`(1672×941, 1.6MB)를 `vet-apply.html` 상단 **소개 문구·참관 대상 칩 아래, 참관 정보표 위**에 넣기.
- **이미지 배치**: `assets/img/`에 웹용으로 두 벌 생성(PIL, LANCZOS·progressive JPEG) — `mentor-helping-hand.jpg` 1400×788 **73KB**(원본 PNG 1.6MB → 4.6% ), `mentor-helping-hand-700.jpg` 700×394 **25KB**. `<img srcset/sizes>`: `(min-width:760px) 720px, calc(100vw - 40px)` — 390px 폰에서는 700w(25KB), 데스크톱(720 콘텐츠 폭)에서는 1400w를 받는다(실측 `currentSrc` 확인).
- **마크업·스타일**: `<figure class="hero-shot">` + `<figcaption>` — `width:100%·aspect-ratio:1672/941·max-height:360px·object-fit:cover·object-position:50% 42%·border-radius:6px(var(--r))·border:1px solid var(--line)`, `width/height` 속성으로 레이아웃 예약, `fetchpriority="high" decoding="async"`, alt="노을 지는 산 정상에서 먼저 올라선 사람이 손을 내밀어 뒤따라오는 사람을 끌어올리는 실루엣". 캡션 `먼저 걸어간 사람이 손을 내밀어 함께 오르는 길 — **굿모닝펫 진심 참관**`(12.5px·muted·`text-wrap:balance`).
- **검증(로컬 playwright, 실제 HTML)**: 가로 넘침 0 — 360/390/760/1280 모두 `scrollWidth == clientWidth`. 이미지 높이 390px=197 · 760·1280px=360(상한 crop은 위아래 각 약 6%), `complete:true`, 4개 폭 모두 200 로드. `object-fit/cover·max-height:360px·radius:6px` 적용 확인.
- **라이브**: 커밋 `f8a91eb` → `main` = `gh-pages`(원격 `gh-pages`가 `main`과 같은 커밋). `vet-apply.html` md5 로컬 일치 `8f99bd8f7eac9922358fe26d4d12bde8`, HTTP 200 **84,089 bytes**. 이미지 `assets/img/mentor-helping-hand.jpg` 200(73,494) · `mentor-helping-hand-700.jpg` 200(25,378). 라이브 실측(390·1280, networkidle): 요청 실패 0, `complete:true`, 390px에서는 700w(25KB)·1280px에서는 1400w를 받고, 가로 넘침 390=390·1280=1280. 스크린샷 `downloads/vet_apply_hero_image_live.png`(데스크톱 1920×945 뷰포트)·`downloads/vet_apply_hero_image_live_390.png`(390px 폰).

## vet-apply 강의·연수 평가 반영 — 2026-12-12 16:2x

- 계기: 사용자 지시(핸드오프 `📊 강의평가지 분석 및 vet-apply 반영`) — 드라이브·로컬에서 희진·봉환 님의 **강의평가지(설문·후기·피드백)**를 찾아 분석하고, 참석자가 **가장 인상 깊어한 점 / 궁금해한 점 / 걱정·고민**을 `vet-apply.html`의 `배우고 싶은 것` 체크·숙제 예시·SWOT 칩에 반영(개인정보·실명·병원명 노출 금지).
- **찾은 강의평가지(드라이브 전수 검색: name contains 평가·설문·후기·만족·킨텍스·세미나·강연·참관·BVC·구미·해마루·연수·피드백)**:
  1. `강의평가_진심경영(수의사).xlsx` `1QOGpXdS9qnZVTKgKvUol7HDSsFvZPmFt` — **응답 208건**(2024-10-06~2026-10-14, 그중 2026-06-24 수의대생 세션 138건), 5문항 점수 + 4문항 자유응답. 점수(공백 2건 제외): 전체만족 **4.94** / 업무 도움 4.93 / 추천 4.90 / 준비 4.95 / 이해 4.99.
  2. `강의평가_진심바다(보건사).xlsx` `1ywK354kmr-u3xf9QjTfok8jVGkftaMpl` — **응답 152건**(2025-10-18~19, 동물보건사 연수), 자유응답 92건. 전체만족 5점 137·4점 12·3점 3(평균 4.88), 강사 4.95.
  3. `강의평가 분석과 할 일.docx` `13wqG3MhY7I0Uf-F0F4_o0RauuGtNRZkc`(10-24)·`1TXEbdfM48fM5JdmUA5EaHtcMIlvhSkK8`(10-17) — 200명(2024.10~2026.6) 집계: 좋았던 것 **카톡 62·항체 48·직원교육 40·검진 32·뚜아 23·진심·마음 24·종 8·재고 3**, 실천 카톡 45·항체 32·검진 26·직원 21, 개선 **시간·질문 시간·글씨·각론 부족·“아무나 못할 것 같다”·“적용 막막”**.
  4. `동물병원 원내 실무과정 종료설문 결과` 5회(드라이브) — 1기 2023.10 14/16명 **4.77** · 2기 2024.11.24 19/20 **4.42** · 3기 2025.03.30 19/21 **4.60** · 4기 2025.07.27 19/22 **4.68** · 5기 2025.11.09 8/8 **4.71**(난이도 제외 전체평균). 자유응답 포함.
  5. `220522_한국임상수의사회 춘계학술대회_강연평가.pdf` `15LrrntU8mPLUB-dOnp_16GQhe33Q8sfn` — 2022-05-22 “1인 동물병원” 토크쇼 후기글 모음(줄 기준 약 130개).
  - 로컬 `downloads/`·`documents/`·`memory/`에는 강의평가지 파일 없음(과거 참관신청 43건·2022 강연자료만). `동물병원 스태프 현장 진단 설문 결과` 시트는 헤더만(응답 0).
- **집계(내가 직접 센 값)**: 좋았던 것 — **카톡 64 · 항체 50 · 직원교육 39 · 검진 33 · 뚜아 25 · 진심 12 · 마음의 종(싱잉볼) 10 · 얼리버드 4 · 재고 3**. 실천 — 카톡 48 · 항체 32 · 검진 26 · 뚜아 16 · 직원교육 15. 향후 주제 — **개원 초·시행착오·오픈 준비 39**, 실습·참관 10, 홍보·마케팅 8, 컴플레인·진상 7, 재고 1. 걱정 — “아무나 못할 것 같다 / 실장님 같은 분이 없어서”, “적용하려면 막막”, “엄두가 안 나요”, 시간·질문 시간 부족.
- **반영(모두 `vet-apply.html`)**:
  1. 02 `배우고 싶은 것` 안내에 근거 1줄 — “지난 강의·연수 평가(2024~2026, 360여 건의 응답)에서 가장 많이 나온 ‘보고 싶다’부터 담았습니다 — 카톡, 항체·검진, 직원 교육, 재고, 마음의 종”.
  2. 항목 **3개 신설**(12→15개): `사람 — 직원 마음 챙기기: ‘마음의 종’과 격려·감정 다스리기`(value `직원 마음 챙기기(마음의 종)`), `운영 — 자리마다 최소 수량을 적어 두는 재고표와 발주 확인`(`재고표·재고 확인`), `개원·진로 — 처음 문을 연 날부터: 개원 초 시행착오와 시스템을 갖춰 온 과정`(`개원 초 시행착오·성장 과정`).
  3. 기존 항목 보강: `보호자 평생관리(VRM)`에 **얼리버드** 1년 예약, `예약·업무 분장`에 **데스크·진료과 하루 업무 흐름(타임테이블)** — 두 가지 모두 반복 요청 항목.
  4. 숙제 안내에 걱정 응답 1문단 추가 — “강의 뒤에 가장 자주 들은 말은 ‘실장님 같은 사람이 없어서, 엄두가 안 난다’였습니다. 그래서 이 숙제는 크게 잡지 마세요 — 지금 하는 일 하나에 이름을 붙이는 것부터” + “못 하셨어도 신청은 그대로”.
  5. 숙제 3 예시에 평가·후기의 걱정 언어: 원장님 “시스템을 갖추려면 무엇부터 손대야 할지”, 직원 “원장님께 ‘이렇게 해보면 어떨까요’를 어떻게 꺼낼지”, 학생 “실습 기회가 없어 직접 못 해 보는 것”.
  6. SWOT 병원 칩 7×4 → **S8·W10·O8·T9**: S `카톡으로 미리 안내` / O `얼리버드로 1년 예약` / W `재고·발주가 머릿속에만`·`시스템 손 볼 시간이 없음`·`직원과 말이 안 통함` / T `적용할 사람이 나뿐임`·`시스템 갖추다 지침`.
  7. 학생 칩 **8×4**(S8·W8·O8·T8): W `실습 기회가 없음`, O `롤플레잉으로 미리 연습`, T `내 적성을 아직 모름` 추가(S 그대로 8개). 코드 주석도 “강의·연수 평가에서 나온 말” 포함으로 수정.
  8. 04 `걱정되는 것` placeholder에 `재고·발주`, `시스템을 갖추려면 무엇부터인지`, 학생 `실습 기회` 추가.
- **검증(로컬 390px playwright)**: `learn` 15개 값 확인, 02 안내 문구·새 문단 노출, 병원 칩 S8·W10·O8·T9 / 학생 8×8×8×8, `시스템 손 볼 시간이 없음`+`적용할 사람이 나뿐임` 클릭 시 표 2행·교차 `약점×위기 · 참관 때 꼭 물어볼 것`, `숙제 메모에 넣기` → 05번 메모 전문 + 숙제 3 체크, 가로 넘침 390=390·1280=1280, 콘솔·페이지 오류 0. 체크박스 행 높이 64/85px로 줄바꿈 정상.
- **라이브**: 커밋 `ccd52c9` → main = gh-pages. `vet-apply.html` md5 로컬 일치 `71d406038e14a04889e1d6a67003c734`, HTTP 200(83,011 bytes). 실제 Chrome 클릭 확인 — 원장님 선택 → `지금 자리 — 원장님 — 병원 전체 기준으로 고르는 중`, W·T 새 칩 클릭 → 표 2행·교차 문구·`2개를 골랐습니다`, `숙제 메모에 넣기` → 05번 메모 전문 + 숙제 3 체크 + 상태문 `숙제 메모와 숙제 3번 체크에 넣었습니다. 보내기만 하면 됩니다.`, 학생 탭 → 8×4 칩·안내문 `학생 기준으로 보고 있습니다. 신청서 01번 ‘지금 자리’는 ‘원장님’입니다`.
- 스크린샷: `downloads/vet_apply_eval_checks.png`(02 항목)·`va_eval_topics_el.png`·`va_eval_swgrid_el.png`, 라이브 `browser/live_vet_apply_new_items-2026-12-12-162141-1~3.png`(마음의 종·재고표·개원 초).
- 개인정보: 평가 응답의 실명·연락처·병원명은 페이지·기록에 0건(주요 성명 16개 전수 grep 0). 표현만 집계·인용.

## vet-apply SWOT 칩 병원·학생 분리 + 실제 참관신청 43건의 궁금·걱정 반영 — 2026-12-12 16:0x

- 계기: 사용자 지시 — ① 신청서 `지금 자리`에서 **학생**을 고르면 SWOT 칩 4그룹이 학생(수의대생·동물보건과) 전용으로 즉시 바뀌어야 함, ② 실제 참관신청 시트·엑셀에서 신청자가 직접 적은 **궁금한 것·걱정**을 칩(특히 W·T·O)과 숙제 예시·배울 점에 생생히 반영(실명·병원명 노출 금지).
- **조회한 실제 데이터**: ① `굿모닝펫 참관 신청 (결과)` 시트 `1zG0FRYddx83a-O0UBV1ciegQQs1kk4QIzgo0SZBVH0g` 6탭 전부 — `신청` 3행(2026-12-15 바오밥 원장님 1·테크니션 2, 지표·신청서 전체 포함), `참관후`·`코칭`·`실습_진료지도`·`실습_하루기록`·`Untitled`는 헤더만. ② 드라이브 `02_타원참관` 2곳(`1mgWjow8…`·`1wsqyU1y…`)·`참관신청_앱`(`1MlK3hBZ…`) — 참관 자료·영상·Code.gs, 신청 데이터는 위 시트가 유일. ③ 로컬 `downloads/observer_sheet.xlsx`(옛 참관신청 설문 43행, 원장·직원·학생이 직접 적은 자유응답)·`downloads/참관신청_결과.xlsx`·`굿모닝펫_참관신청_결과.xlsx`(빈 신청 3행). 43명 자유응답을 공통 표현만 추려 집계 → 걱정: **업무효율 11명·예약/시간 9·직원 뽑기/관리 9·시스템화 7·건강/체력/워라밸 5·매출/보호자 늘리기 4**, 궁금: **병원 시스템/체계 10·보호자 응대/소통 10·10분 진료 6·예약 4·재고 3**. 학생 7명은 진로 막막함·낯선 보호자 앞 긴장·거절하기·임상 경험 부족·대형병원 vs 1인 병원·체력/멘탈·첫 실수/컴플레인이 공통.
- **구현(모두 `vet-apply.html`)**: ① SWOT 상단 `병원 · 원장님 · 직원 / 학생 · 수의대생 · 보건과` 전환 탭(`.sw-tabs`) — 신청서 `지금 자리` 변경 시 자동 전환, 자리가 비어 있을 때 학생 탭을 누르면 신청서도 `학생`으로 맞춤, 자리가 이미 있으면 보기만 바꾸고 `#swMode` 안내문으로 “신청서 자리는 ○○”을 밝힘. ② 모드별 선택·직접 적기값을 `saved`로 보존해 오가도 유지. ③ 그룹 소제목도 `우리가 잘하는 것/아쉬운 것/밖에서 오는 것/걱정되는 것` ↔ `지금의 내가 잘하는 것/지금 아쉬운 것/졸업 뒤 기회/걱정되는 것`. ④ 교차 전략을 학생 문맥으로 분기 — `졸업 전에 해볼 것`·`참관으로 메울 것`·`내 편으로 만들 것`·`참관 때 꼭 물어볼 것(굿모닝펫 선생님들은 어떻게 넘겼는지)`. ⑤ 병원 칩 7×4 교체(강점: 진료 후 꼭 코멘트·보호자 눈높이 설명·예약이 차는 구조·아이 이름 다 기억·단골·소개·23년 경력·기록/매뉴얼 / 약점: 업무 분장·효율이 애매·원장 혼자 진료 구조 등 / 기회: 단골·재방문 89.5%·AI로 2명이 할 일 등 / 위기: 신환·보호자 늘리기·1인 병원 매출·시스템 한계 등). ⑥ 학생 칩 S8·W7·O7·T7(꼼꼼한 기록·정리 / 사람과의 소통·공감 / 실제 임상 경험 부족 / 보호자 앞에서 긴장 / 거절·싫은 소리 못 함 / 진로 방향이 아직 막막함 / 1인 병원 23년 시스템 참관 / AI 기반 병원 운영 체험 / 10분 진료·예약 시스템 보기 / 대형병원 vs 1인 병원 고민 / 첫 실수·컴플레인 걱정 / 체력·멘탈 지침 등). ⑦ 숙제 2·3 예시와 03 잘하는 것/어려운 것 힌트, 걱정 placeholder, AI 인터뷰 학생 항목 보강. ⑧ 배울 점 2항 추가 — `보호자 응대와 거절·컴플레인을 문장으로 정리한 말투`, `예약·원무·재고가 한 사람에게 몰리지 않는 업무 분장과 업무 효율`.
- **검증(로컬 390px playwright)**: 기본 병원 칩 28개 → `원장님` 선택 시 병원 칩·who 문구, `학생` 선택 시 학생 칩 29개로 교체(병원 칩 0), 모드별 선택 복원(병원 S/T 선택 → 학생 → 병원 복귀 시 유지), 학생 S·W·O·T 클릭 시 교차 4줄 학생 문맥, 직접 적기 반영, `숙제 메모에 넣기` → `#hwMemo`에 `[참관 전 숙제 3 — SWOT] … 자리: 학생 · 기준: 나(학생)` + 숙제 3 체크, 가로 넘침 0(390/390), 콘솔·페이지 오류 0.
- **라이브**: 커밋 `f61eebd` → main = gh-pages. 라이브 md5 로컬 일치 `c5bc612828f97be92eecf971e6eb2891`(이름 예시 `김영준` → `김하늘` 교체분 포함 최종). 실클릭 확인 — `원장님` 선택 시 `예약이 차는 구조` 노출·`지금 자리 — 원장님 — 병원 전체 기준으로 고르는 중`, `학생` 선택 시 칩 전환·`지금 자리 — 학생 — 수의대생·동물보건과 기준으로 고르는 중`·안내문 표시, 학생 S/W/O/T 4개 클릭 → 표 4행 + 교차 4줄(졸업 전에 해볼 것/참관으로 메울 것/내 편으로 만들 것/선생님들은 어떻게 넘겼는지), `숙제 메모에 넣기` → 05번 메모에 학생 문맥 전문 + 숙제 3 체크 + 토스트, `SWOT 결과 복사` → “SWOT 결과를 복사했습니다” 토스트.
- 스크린샷: `downloads/vet_apply_student_swot_v2.png`(학생 칩·탭·안내문) · `downloads/vet_apply_student_swot_v2_result.png`(표·교차 전략·버튼).
- 개인정보: 43명 자유응답에서 표현만 추려 실명·병원명 0건(전수 grep 확인). 신청서 이름 힌트의 실제 참관자 이름 `김영준`을 가상 예시 `김하늘`로 교체.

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

## 2026-12-15 — 새 미리보기 preview-v3 (여러 쪽 홈페이지)
- 요청: 참고 사이트(bd24amc.com)처럼 메뉴·하위 페이지가 있는 구조로 굿모닝펫 홈페이지 만들기. 구조만 참고(문구·사진·로고·이름 복사 없음).
- 새 폴더 `preview-v3/` 7쪽: index(홈)·about(병원 소개)·care(진료 안내)·surgery(수술·치과)·health(뚜아검진·케어)·stories(보호자 이야기)·contact(오시는 길·문의) + 공통 `v3.css`·`v3.js` + Pretendard 서브셋 `fonts/pretendard-gmp.woff2`.
- 이미지는 기존 `assets/` 재사용(새 사진 없음). `noindex`. 병원 일반 유선번호 미표시(12/07 지시 유지).
- 손대지 않음: `index.html`, `preview-v2.html`, 다른 페이지. 공개 교체(index 바꾸기)는 희진 확인 후.
- 로컬 점검: 390·1280 폭 7쪽 모두 가로 넘침 0.

## 2026-12-15 (2) — preview-v3 상세 지시 반영
- 상단 한 줄 안내(진료일·비예약 대기·12/22~23 휴진·감사 떡), 휴대폰은 한 줄씩 돌아가며 표시
- 메뉴 5개 이름·하위 메뉴를 지시대로 정리 (병원 소개 / 진료 안내 / 특화 진료·검진 / 보호자·전문가 나눔 / 오시는 길·문의)
- 메인: 히어로(SINCE 2003 · 스무 살까지, 함께 걷는 병원), 빨강·파랑·초록 3색 카드, 방문 전 5칸, 숫자 + 오픈 수술실 영상·사진 3장, 특화 4칸, 자가 체크 배너, 블로그 글 4개, 소식, 누아 카드
- 새 쪽 preview-v3/checklist.html (응급·비예약·카톡 요약 복사)
- 병원 소개에 장비·G-시리즈 26칸, 영상 추가 / 검진 쪽에 관절·피부·소화기 / 나눔 쪽에 블로그 글
- '노령' 2곳 → '오래 함께한 아이'·'성견·만성질환 아이', '대학병원급' 삭제, 수술 다섯 원칙 표현 완화
- 카톡 미리보기 태그(og:url·site_name·locale, twitter) 추가, 루트 preview-v3.html → preview-v3/ 바로가기
- index.html · preview-v2.html 손대지 않음
