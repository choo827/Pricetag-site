<p align="center"><img src="assets/img/pricetag-mark.svg" width="72" alt=""></p>
<h1 align="center">PriceTag</h1>
<p align="center">Select a price on any website and see it in your currency, right below it.</p>
<p align="center"><a href="https://chromewebstore.google.com/detail/jcchpbkchdipihciiidmgcjedffbhbfb">Get the extension</a> · <a href="https://choo827.github.io/Pricetag-site/en/">Website</a> · <a href="README.ko.md">한국어</a></p>

[![Chrome Web Store](https://img.shields.io/chrome-web-store/v/jcchpbkchdipihciiidmgcjedffbhbfb?label=Chrome%20Web%20Store&color=2E39A9)](https://chromewebstore.google.com/detail/jcchpbkchdipihciiidmgcjedffbhbfb)

![Selecting ¥16,500 on a shop page shows $ 101.59 below it, then copies it](docs/images/demo.gif)

PriceTag is a Chrome extension by Seungwon Choo. This repository holds its [website](https://choo827.github.io/Pricetag-site/en/) and tells the story of how it was designed. The extension's own code is private.

## ⚽ Why I made it

I like browsing overseas stores, mostly for football and baseball merchandise. Every price is in a foreign currency, and searching Google for the won-to-dollar rate each time got tiresome.

The hint was in the Google Translate extension I use every day. You select some words and the translation appears. **Why not translate the price the same way?** That is why PriceTag calls itself a currency translator, not a converter.

I built the first version in 2023 and rebuilt it with AI in 2026. Writing a single regular expression was hard for me. Work that would have taken me a year alone took AI a day, and it carried the project to the finish I had only been able to picture. The goal was never to have the most users. It was to finish the thing exactly as I imagined it.

## 💬 One idea, carried through

A converted price is something the page *says back to you*, so it is a speech bubble. The bubble is round except for **one square corner, which always points at the price it came from**. The logo is the same shape, and everything else follows from that rule:

- 🏷️ Bubbles are for prices only. Statuses, fields and buttons look like something else.
- 🔵 One blue, reserved for the converted price and the main action.
- ✨ Motion explains. A bubble grows out of its square corner, and its buttons slide out from behind it.
- ↩️ Anything you delete can be brought back for a few seconds.

<p>
<img src="docs/images/popup-convert-en.png" width="300" alt="The popup calculator with its currency tray open, and past answers laid out like a chat">
<img src="docs/images/popup-saved-ko.png" width="300" alt="Saved prices in Korean, with their total and the duty-free state">
</p>

The values are in [`design/tokens.json`](design/tokens.json).

## 🤔 Decisions behind it

| Question | Choice | Why |
|---|---|---|
| Is `1.099` a thousand or one? | Check the whole number, not just the separators | Germany, Japan, Brazil and India all write prices differently |
| Which dollar is `$`? | Read the page's language | On a Canadian store it is a Canadian dollar |
| What leaves the browser to get a rate? | Two currency codes | The amount and the page are nobody else's business |
| How does it survive every shop's styles? | Draw it in a closed shadow root | Neither side's styles can reach the other |
| What is worth paying for? | What you will actually pay | Pro adds card fees and shipping, plus Korean import tax for people who pay in won |

It uses no frameworks and no packages. It speaks Korean and English down to its screen reader labels, and follows dark mode and reduced motion.

## 🌐 This website

Plain HTML, CSS and JavaScript on GitHub Pages, in two languages, with its fonts and images included and no analytics. A short [Python script](build.py) builds the pages from [one content file](src/content.json).

```sh
python3 build.py
```

Notes for maintaining it are in [`docs/maintaining.md`](docs/maintaining.md) (Korean).

## 🙌 Credits

Imagined and designed by Seungwon Choo, built together with [Claude Code](https://claude.com/claude-code). Exchange rates from [Frankfurter](https://frankfurter.dev/), type is [Pretendard](https://github.com/orioncactus/pretendard) (OFL), icons are [Unicons](https://iconscout.com/unicons), photos from Unsplash. The shops in the pictures are made up. Rates are daily reference rates, so every amount is an estimate.
