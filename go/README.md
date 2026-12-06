# go/ — 영구 QR 리다이렉트

인쇄물(소책자·안내물)에 찍히는 QR 주소는 **항상 이 폴더의 고정 주소**입니다.
목적지가 바뀌어도 해당 파일의 `TARGET` 한 줄만 고치면, 이미 인쇄해 배포한 책의 QR 이 그대로 살아 있습니다.

| 슬러그 | 인쇄되는 주소 | 현재 목적지 | 쓰는 곳 |
| --- | --- | --- | --- |
| `book-home` | `https://t01051327575-bit.github.io/goodmorningpet-home/go/book-home.html` | https://t01051327575-bit.github.io/goodmorningpet-home/ | 보호자용 12쪽 p.3 · p.5 |
| `book-story` | `https://t01051327575-bit.github.io/goodmorningpet-home/go/book-story.html` | https://t01051327575-bit.github.io/goodmorningpet-home/mentor.html | 보호자용 12쪽 p.7 |
| `book-care` | `https://t01051327575-bit.github.io/goodmorningpet-home/go/book-care.html` | https://pet-previsit-checklist.t01051327575.chatgpt.site | 보호자용 12쪽 p.9 |
| `book-quiz` | `https://t01051327575-bit.github.io/goodmorningpet-home/go/book-quiz.html` | https://t01051327575-bit.github.io/goodmorningpet-home/book/quiz.html | 보호자용 12쪽 p.11 |
| `book-net` | `https://t01051327575-bit.github.io/goodmorningpet-home/go/book-net.html` | https://t01051327575-bit.github.io/petmate-guide/net.html | 참관용(예정) 26칸 포털 |
| `book-ops` | `https://t01051327575-bit.github.io/goodmorningpet-home/go/book-ops.html` | https://t01051327575-bit.github.io/petmate-guide/tips.html | 참관용(예정) 운영 원칙 |
| `book-visit` | `https://t01051327575-bit.github.io/goodmorningpet-home/go/book-visit.html` | https://t01051327575-bit.github.io/petmate-guide/gen.html | 참관용(예정) 뒤표지 · 쿠폰 |

## 바꾸는 방법

1. `go/<slug>.html` 을 연다.
2. 머리말 주석 아래 `TARGET`(canonical · refresh · script 세 곳)을 새 주소로 바꾼다.
3. `git push origin main && git push origin main:gh-pages` (Pages 소스는 gh-pages).
4. 폰으로 QR 을 찍어 확인한다.

**파일 이름은 바꾸지 않습니다.** 이름이 곧 인쇄물에 찍힌 주소입니다.

## 확인

- 목록: <https://t01051327575-bit.github.io/goodmorningpet-home/go/>
