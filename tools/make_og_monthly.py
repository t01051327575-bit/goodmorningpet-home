#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""홈페이지 썸네일(OG 카드 1200x630) 12개월 색상판 생성.

실행: OG_SANS=/경로/PretendardVariable.woff2 python3 tools/make_og_monthly.py
결과: assets/img/og/og-01.jpg ~ og-12.jpg
매달 .github/workflows/monthly-thumbnail.yml 이 이번 달 파일을 assets/img/og.jpg 로 복사한다.
색을 바꾸려면 아래 COLORS, 문구를 바꾸려면 HTML 을 고친 뒤 다시 실행한다.
"""
import os, pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
SANS = pathlib.Path(os.environ["OG_SANS"]).resolve()
OUT = ROOT / "assets/img/og"
COLORS = {  # 월: (바탕, 작은 글씨 포인트)
    1: ("#1E3A5F", "#8FD0C4"),   # 새해 네이비
    2: ("#4E3A6E", "#D5C2F0"),   # 겨울 끝 보라
    3: ("#4A6128", "#D6E8A8"),   # 새싹 연두
    4: ("#8E3F5E", "#FFD3E0"),   # 벚꽃 핑크
    5: ("#1F5C46", "#A9E5C8"),   # 신록 초록
    6: ("#4A4A8A", "#CBCDF7"),   # 수국 보라파랑
    7: ("#1B4F8A", "#A8D8F5"),   # 여름 바다 파랑
    8: ("#0F5F64", "#A3E6E2"),   # 시원한 청록
    9: ("#6B5320", "#F3DE9E"),   # 들녘 황금
    10: ("#8A3B1E", "#FFD0AE"),  # 단풍 주황
    11: ("#5A3A2C", "#EBCDB4"),  # 늦가을 브라운
    12: ("#7A1F2B", "#FFCBCB"),  # 연말 와인
}
HTML = """<!doctype html><meta charset=utf-8><style>
@font-face{font-family:S;src:url(%(serif)s)}@font-face{font-family:P;src:url(%(sans)s);font-weight:45 920}
*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;overflow:hidden;position:relative;background:%(bg)s;color:#fff;font-family:P;word-break:keep-all;white-space:nowrap}
img{position:absolute;left:444px;top:0;height:630px}
.g{position:absolute;inset:0;background:linear-gradient(90deg,%(bg)s 0 590px,%(bg)s00 760px)}
.t{position:absolute;left:72px}
</style><img src="%(photo)s"><div class=g></div>
<div class=t style="top:92px;font-size:20px;font-weight:600;color:%(ac)s">SINCE 2003 · 분당</div>
<div class=t style="top:128px;font:62px/74px S">스무 살까지,<br>함께 걷는 병원</div>
<div class=t style="top:312px;font-size:22px;line-height:36px;font-weight:500">2003년부터, 한 아이를 끝까지 보는 병원<br>진료는 월·화·수 · 당일 접수 08:30–10:30<br>주차 3시간 무료</div>
<div class=t style="top:448px;width:44px;height:2px;background:#F2CE7E"></div>
<div class=t style="left:132px;top:436px;font-size:18px;font-weight:600;color:#F2CE7E">2026 대한민국 반려동물 문화대상</div>
<div class=t style="left:132px;top:461px;font:26px/34px S;color:#FFF0CF">교육 부문 대상 (뉴스1 대표이사상)</div>
<div class=t style="top:530px;width:470px;height:1px;background:#ffffff55"></div>
<div class=t style="top:549px;font-size:20px;font-weight:500">분당 굿모닝펫동물병원 · 카카오톡 goodpet</div>"""

OUT.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1200, "height": 630})
    tmp = OUT / "_tmp.html"
    for m, (bg, ac) in COLORS.items():
        tmp.write_text(HTML % dict(bg=bg, ac=ac, sans=SANS.as_uri(),
            serif=(ROOT / "assets/fonts/gmp-serif-700.ttf").as_uri(),
            photo=(ROOT / "assets/img/hero.jpg").as_uri()), encoding="utf-8")
        pg.goto(tmp.as_uri()); pg.evaluate("document.fonts.ready")
        pg.screenshot(path=str(OUT / f"og-{m:02d}.jpg"), type="jpeg", quality=88)
    tmp.unlink(); b.close()
