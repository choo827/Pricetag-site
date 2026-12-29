<p align="center"><img src="assets/img/pricetag-mark.svg" width="72" alt=""></p>
<h1 align="center">PriceTag</h1>
<p align="center">웹에서 가격을 드래그하면, 바로 아래에 내 통화로 보여 줘요.</p>
<p align="center"><a href="https://chromewebstore.google.com/detail/jcchpbkchdipihciiidmgcjedffbhbfb">확장 프로그램 설치</a> · <a href="https://choo827.github.io/Pricetag-site/">소개 사이트</a> · <a href="README.md">English</a></p>

[![Chrome Web Store](https://img.shields.io/chrome-web-store/v/jcchpbkchdipihciiidmgcjedffbhbfb?label=Chrome%20Web%20Store&color=2E39A9)](https://chromewebstore.google.com/detail/jcchpbkchdipihciiidmgcjedffbhbfb)

![쇼핑몰에서 ¥16,500을 드래그하면 아래에 $ 101.59가 뜨고, 복사 버튼을 누른다](docs/images/demo.gif)

PriceTag는 추승원이 만든 크롬 확장 프로그램입니다. 이 저장소에는 [소개 사이트](https://choo827.github.io/Pricetag-site/)와 디자인 이야기가 있습니다. 확장 프로그램 코드는 비공개입니다.

## ⚽ 왜 만들었나요

저는 해외 사이트 구경을 좋아합니다. 축구나 야구 머천다이즈 같은 것들요. 그런데 가격이 전부 외화라, 볼 때마다 구글에 "원달러"를 검색하는 게 번거로웠습니다.

힌트는 매일 쓰던 구글 번역 확장 프로그램에 있었습니다. 글자를 드래그하면 바로 번역이 뜨는데, **가격도 그렇게 번역되면 되잖아요.** 그래서 PriceTag는 환율 계산기가 아니라 통화 번역기입니다.

2023년에 처음 만들었고, 2026년에 AI와 함께 다시 만들었습니다. 저는 정규식 하나 짜는 것도 어려웠는데, 혼자라면 1년은 걸렸을 일을 AI가 하루 만에 해 주면서 머릿속에만 있던 완성도까지 올 수 있었습니다. 많이 쓰이는 것보다, 제가 그린 모습 그대로 완성하는 것이 목표였습니다.

## 💬 생각 하나를 끝까지

바뀐 가격은 페이지가 **나에게 해 주는 대답**입니다. 그래서 말풍선입니다. 말풍선은 모두 둥글고 **모서리 하나만 각져 있으며, 그 모서리는 늘 가격이 나온 곳을 가리킵니다.** 로고도 같은 모양이고, 나머지 규칙이 여기서 나옵니다.

- 🏷️ 말풍선은 가격에만 씁니다. 상태 표시, 입력칸, 버튼은 다르게 생겼습니다.
- 🔵 파란색은 하나뿐이고, 바뀐 가격과 가장 중요한 버튼에만 씁니다.
- ✨ 움직임은 설명하기 위해 씁니다. 말풍선은 각진 모서리에서 자라나고, 버튼은 그 뒤에서 미끄러져 나옵니다.
- ↩️ 지운 것은 몇 초 동안 되돌릴 수 있습니다.

<p>
<img src="docs/images/popup-convert-en.png" width="300" alt="통화 칩이 떠 있고 지난 답이 채팅처럼 쌓이는 팝업 계산기">
<img src="docs/images/popup-saved-ko.png" width="300" alt="저장한 가격의 합계와 면세 상태">
</p>

값은 [`design/tokens.json`](design/tokens.json)에 있습니다.

## 🤔 고민과 선택

| 고민 | 선택 | 이유 |
|---|---|---|
| `1.099`는 천인가, 일인가? | 구분 기호만 보지 않고 숫자 전체를 확인 | 독일, 일본, 브라질, 인도가 모두 다르게 씁니다 |
| `$`는 어느 나라 달러인가? | 페이지 언어를 봄 | 캐나다 쇼핑몰이라면 캐나다 달러입니다 |
| 환율을 물을 때 무엇을 보낼까? | 통화 코드 두 개 | 금액과 보던 페이지는 남이 알 필요가 없습니다 |
| 쇼핑몰마다 다른 스타일을 어떻게 견딜까? | 닫힌 Shadow DOM에 그림 | 서로의 스타일이 닿지 않습니다 |
| 무엇에 돈을 낼 만할까? | 실제로 낼 금액 | Pro는 카드 수수료와 배송비를, 원화 사용자에게는 관부가세까지 더합니다 |

프레임워크도 외부 패키지도 쓰지 않습니다. 스크린 리더용 이름까지 한국어와 영어를 지원하고, 어두운 화면과 움직임 줄이기 설정을 따릅니다.

## 🌐 이 사이트

순수 HTML, CSS, JavaScript로 만들어 GitHub Pages에 올렸습니다. 두 언어를 지원하고, 글꼴과 이미지를 직접 담았으며, 분석 도구가 없습니다. 짧은 [파이썬 스크립트](build.py)가 [문구 파일 하나](src/content.json)로 페이지를 만듭니다.

```sh
python3 build.py
```

관리하는 방법은 [`docs/maintaining.md`](docs/maintaining.md)에 있습니다.

## 🙌 만든 사람

추승원이 생각하고 디자인했고, [Claude Code](https://claude.com/claude-code)와 함께 만들었습니다. 환율은 [Frankfurter](https://frankfurter.dev/), 글꼴은 [Pretendard](https://github.com/orioncactus/pretendard)(OFL), 아이콘은 [Unicons](https://iconscout.com/unicons), 사진은 Unsplash를 썼습니다. 사진 속 쇼핑몰은 지어낸 것입니다. 하루 한 번 바뀌는 기준 환율이라 모든 금액은 예상액입니다.
