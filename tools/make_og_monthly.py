#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""홈페이지 썸네일(OG 카드 1200x630) 12개월 색상판 생성.

실행: OG_SANS=/경로/PretendardVariable.woff2 python3 tools/make_og_monthly.py
결과: assets/img/og/og-01.jpg ~ og-12.jpg
매달 .github/workflows/monthly-thumbnail.yml 이 이번 달 파일을 assets/img/og.jpg 로 복사한다.
색을 바꾸려면 아래 COLORS, 문구를 바꾸려면 HTML 을 고친 뒤 다시 실행한다.
"""
import math, os, pathlib, random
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


def wreath(size=168):
    """12월 카드에만 다는 크리스마스 리스(직접 그린 SVG)."""
    r = random.Random(25); o = []
    greens = ["#1F5A3A", "#2F7A4C", "#3F9460", "#5BAE78"]
    for layer, n in enumerate((54, 54, 48, 36)):
        for i in range(n):
            a = 360 * i / n + r.uniform(-4, 4)
            rad = 68 + r.uniform(-11, 11)
            x, y = 100 + rad * math.cos(math.radians(a)), 100 + rad * math.sin(math.radians(a))
            t = a + 90 + r.choice((-38, 38)) + r.uniform(-14, 14)
            L = r.uniform(12, 16)
            o.append(f'<path transform="translate({x:.1f} {y:.1f}) rotate({t:.0f})" d="M{-L:.1f} 0Q0 -6.5 {L:.1f} 0Q0 6.5 {-L:.1f} 0Z" fill="{greens[layer]}"/>')
    for a in (-150, -105, -60, -15, 25, 155, 195):
        for da, dr in ((-4, 0), (4, 3), (0, -7)):
            x = 100 + (69 + dr) * math.cos(math.radians(a + da)); y = 100 + (69 + dr) * math.sin(math.radians(a + da))
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.6" fill="#E8384A"/><circle cx="{x-1.4:.1f}" cy="{y-1.5:.1f}" r="1.3" fill="#fff" opacity=".85"/>')
    for a in (-128, -82, -38, 5, 45, 135, 175):
        x, y = 100 + 70 * math.cos(math.radians(a)), 100 + 70 * math.sin(math.radians(a))
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="#FFE08A"/><circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="#FFE08A" opacity=".22"/>')
    o.append('<g transform="translate(100 166)" stroke="#C99A3B" stroke-width="1" stroke-linejoin="round">'
      '<path d="M-3 4L-20 33L-11 30L-7 37L4 6ZM3 4L20 33L11 30L7 37L-4 6Z" fill="#E9BE62"/>'
      '<path d="M0 0C-12 -20 -36 -19 -35 0C-36 17 -12 15 0 0ZM0 0C12 -20 36 -19 35 0C36 17 12 15 0 0Z" fill="#F6D27F"/>'
      '<path d="M-5 0C-14 -7 -24 -8 -27 -1C-22 4 -13 5 -5 0ZM5 0C14 -7 24 -8 27 -1C22 4 13 5 5 0Z" fill="#D9A94A" stroke="none"/>'
      '<rect x="-7" y="-8" width="14" height="16" rx="5" fill="#F9DD95"/></g>')
    return (f'<svg style="position:absolute;left:470px;top:58px;filter:drop-shadow(0 5px 7px #0006)" '
            f'width="{size}" height="{size*1.05:.0f}" viewBox="0 0 200 210">{"".join(o)}</svg>')

OUT.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1200, "height": 630})
    tmp = OUT / "_tmp.html"
    for m, (bg, ac) in COLORS.items():
        tmp.write_text(HTML % dict(bg=bg, ac=ac, sans=SANS.as_uri(),
            serif=(ROOT / "assets/fonts/gmp-serif-700.ttf").as_uri(),
            photo=(ROOT / "assets/img/hero.jpg").as_uri()) + (wreath() if m == 12 else ""), encoding="utf-8")
        pg.goto(tmp.as_uri()); pg.evaluate("document.fonts.ready")
        pg.screenshot(path=str(OUT / f"og-{m:02d}.jpg"), type="jpeg", quality=88)
    tmp.unlink(); b.close()
