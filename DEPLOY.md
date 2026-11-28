# goodmorningpet-home 저장소로 옮기는 절차 (대기 중)

현재 라이브: https://t01051327575-bit.github.io/petmate-guide/home/
목표 라이브: https://t01051327575-bit.github.io/goodmorningpet-home/

저장소 생성은 Pickle의 GitHub 연결 권한(403 createRepository)으로 불가 → 사용자가 빈 저장소를 만들거나 권한을 켠 뒤 아래 실행.

## 1. 저장소가 준비되면

```bash
cd /workspace/work_goodmorningpet_home
git remote add origin https://github.com/t01051327575-bit/goodmorningpet-home.git 2>/dev/null || true
git push -u origin main
gh api -X POST /repos/t01051327575-bit/goodmorningpet-home/pages \
  -f "source[branch]=main" -f "source[path]=/"
```

Pages 첫 배포에 1~2분 걸린다. `curl -s -o /dev/null -w "%{http_code}" https://t01051327575-bit.github.io/goodmorningpet-home/` 로 200 확인.

## 2. 절대 주소 4곳 바꾸기

index.html에서 `petmate-guide/home` → `goodmorningpet-home` (og:image, og:url, canonical, JSON-LD url/image).
이후 커밋·푸시하고 OG 이미지 200 확인:
`curl -s -o /dev/null -w "%{http_code}" https://t01051327575-bit.github.io/goodmorningpet-home/assets/img/og.jpg`

## 3. 정리

- `/petmate-guide/home/`은 그대로 두어도 되고, 새 주소로 안내가 끝나면 `home/index.html`만 새 주소로 리다이렉트하는 한 줄로 바꿔도 된다.
- 스크린샷 다시: 1440×900, 390×844 (DSR2) → downloads/goodmorningpet-home-*.png
