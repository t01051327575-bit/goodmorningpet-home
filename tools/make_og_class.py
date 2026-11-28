#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""class-apply.html 전용 OG 카드(1200x630) 생성.

저장소 루트에서 실행:  python3 tools/make_og_class.py
포스터 사진을 왼쪽에, 신청 안내를 오른쪽 패널에 담아
assets/img/og-class-apply.jpg 로 저장한다.
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 1200, 630
POSTER = os.path.join(ROOT, "assets/img/class-apply-poster.jpg")
OUT = os.path.join(ROOT, "assets/img/og-class-apply.jpg")

SERIF8 = os.path.join(ROOT, "assets/fonts/gmp-serif-800.ttf")
SANS = os.environ.get("OG_SANS", "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf")

CREAM = (253, 244, 246)      # 핑크·하늘 테마의 파스텔 핑크 배경
INK = (31, 42, 55)           # #1F2A37 딥 차콜
BODY = (44, 56, 68)
SKY = (42, 126, 166)         # 하늘색 계열 포인트
PINK_D = (196, 104, 138)     # 딥 로즈 포인트
MUTED = (120, 130, 142)
LINE = (232, 210, 220)

card = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(card)

photo_w = 700
poster = Image.open(POSTER).convert("RGB")
box = (95, 730, 1005, 1420)          # 포스터의 아치 테두리 안쪽 사진 영역만
photo = ImageOps.fit(poster.crop(box), (photo_w, H), method=Image.LANCZOS, centering=(0.52, 0.42))
card.paste(photo, (0, 0))
d.rectangle([photo_w - 1, 0, photo_w + 1, H], fill=LINE)

x = photo_w + 46
right = W - 40

f_eyebrow = ImageFont.truetype(SANS, 17)
f_title = ImageFont.truetype(SERIF8, 58)
f_sub = ImageFont.truetype(SANS, 24)
f_body = ImageFont.truetype(SANS, 19)
f_badge = ImageFont.truetype(SANS, 17)
f_foot = ImageFont.truetype(SANS, 17)

d.text((x, 62), "G O O D   M O R N I N G   P E T", font=f_eyebrow, fill=SKY)
d.text((x, 88), "보 호 자   원 데 이   클 래 스", font=f_eyebrow, fill=MUTED)

d.text((x, 138), "보호자", font=f_title, fill=INK)
d.text((x, 206), "원데이 클래스", font=f_title, fill=INK)

d.rectangle([x, 288, x + 52, 291], fill=PINK_D)
d.text((x + 66, 278), "신청 안내", font=f_sub, fill=PINK_D)

ty = 336
for ln in ["위생미용 · 반려견 CPR", "무지개다리 펫로스 돌봄 · 병원 투어"]:
    d.text((x, ty), ln, font=f_body, fill=BODY)
    ty += 34

box_y = 424
d.rounded_rectangle([x, box_y, right, box_y + 92], radius=12, fill=(255, 255, 255), outline=LINE, width=1)
d.text((x + 20, box_y + 16), "카카오톡 goodpet · 010-5132-7575", font=f_badge, fill=INK)
d.text((x + 20, box_y + 48), "정원 3~10명 추첨 · 확정 후 일정 안내", font=f_badge, fill=MUTED)

d.text((x, 548), "2026 대한민국 반려동물 문화대상", font=f_foot, fill=MUTED)
d.text((x + 250, 548), "교육 부문 대상", font=f_foot, fill=SKY)

card.save(OUT, "JPEG", quality=90, optimize=True, progressive=True)
print("saved", OUT, card.size)
