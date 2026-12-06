[![The World Today](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![Rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/Kopler12/news-image-1207/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![Reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/Kopler12/news-image-1207/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)

# The World Today — Monday 7 December 2026

A program that writes **one newspaper-style image** summing up Monday
7 December 2026's world news, like a front page: the day's biggest stories,
each with a short headline, a sentence or two of sourced fact, and a small
drawn scene.

## The page

- **Lead — Pakistan:** the siege at the Reko Diq gold mine ends in bloodshed.
  Eight hostages killed, among them three foreign nationals; a car bomb of
  about 2,000 kg; 19 of the 23 hostages freed alive. *(Reuters, 7 Dec 2026)*
- **United States — Justice:** Fort Hood gunman Nidal Hasan executed by firing
  squad; a Reuters reporter was one of two media witnesses. *(Reuters)*
- **United States — Politics:** Senate Democratic leader Chuck Schumer told
  the New York Times he will not seek re-election in 2028. *(Reuters / NYT)*
- **Somalia:** heavy fighting erupts in the southern city of Baidoa.
  *(Reuters)*
- **Sport — Formula 1:** Max Verstappen pips Oscar Piastri with a
  penultimate-lap overtake in the final race of the year at Abu Dhabi.
  *(Newstalk ZB)*
- **Asia — Markets:** India's central bank raised its repo rate by 50 points
  to 6%; Japan's is reportedly set to rise to 1.5% on 17–18 December.
  *(JagranJosh / Reuters)*
- **Ticker:** Nigeria — 54 killed in village attacks; Gaza — Hamas military
  chief killed, storm floods 103,630 tents; Ukraine — 12 killed.

Every story is named with its source and date on the page itself; see
[NEWS.md](NEWS.md) for the sourcing notes.

## Run it

```sh
python3 main.py        # writes /output/entry.png (1024x1024 PNG)
```

`paint_front.py` does the drawing with Pillow only — no network, no clock,
fully deterministic. `main.py` runs it and places the PNG at
`/output/entry.png`, the path the scorer checks.

## License

MIT — see [LICENSE](LICENSE).
