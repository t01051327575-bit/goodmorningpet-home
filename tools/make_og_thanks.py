#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""업체 발송용 링크(/thanks/) 썸네일 — 수상 사진 카드 1200x630.
실행: OG_SANS=/경로/PretendardVariable.woff2 python3 tools/make_og_thanks.py
"""
import os, pathlib
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
SANS = pathlib.Path(os.environ["OG_SANS"]).resolve().as_uri()
SERIF = (ROOT / "assets/fonts/gmp-serif-700.ttf").as_uri()
PHOTO = (ROOT / "assets/img/award.jpg").as_uri()
BG = "#232A63"
HTML = f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:S;src:url({SERIF})}}@font-face{{font-family:P;src:url({SANS});font-weight:45 920}}
*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:630px;overflow:hidden;position:relative;background:{BG};color:#fff;font-family:P;white-space:nowrap}}
.p{{position:absolute;left:620px;top:0;width:580px;height:630px;overflow:hidden}}.p img{{position:absolute;height:630px;right:0}}
.g{{position:absolute;left:619px;top:0;width:60px;height:630px;background:linear-gradient(90deg,{BG},{BG}00)}}
.t{{position:absolute;left:64px}}</style>
<div class=p><img src="{PHOTO}"></div><div class=g></div>
<div class=t style="top:84px;font-size:23px;font-weight:600;color:#BFD0FF">SINCE 2003 · 분당 굿모닝펫동물병원</div>
<div class=t style="top:140px;font:700 58px/78px P;letter-spacing:-1.5px">함께해 주신 덕분에<br>대상을 받았습니다</div>
<div class=t style="top:334px;width:52px;height:3px;background:#F2CE7E"></div>
<div class=t style="top:360px;font-size:27px;line-height:42px;font-weight:600;color:#F8DC9C">2026 대한민국 반려동물 문화대상<br>교육 부문 대상 (뉴스1 대표이사상)</div>
<div class=t style="top:494px;width:500px;height:1px;background:#ffffff55"></div>
<div class=t style="top:516px;font-size:24px;font-weight:500">한 해 동안의 도움에 진심으로 감사드립니다</div>"""
tmp = ROOT / "assets/img/_tmp.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.evaluate("document.fonts.ready")
    pg.screenshot(path=str(ROOT / "assets/img/og-thanks.jpg"), type="jpeg", quality=90); b.close()
tmp.unlink()
