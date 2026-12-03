# The World in One Day — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/DullVentura/make-fun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/DullVentura/make-fun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One square image that packs a whole day of world news into a single frame: **13 illustrated stories from 12 regions**, plus an index of **24 more stories** — **37 stories in total**, all from Thursday 3 December 2026.

## The 13 illustrated stories

1. **Kyiv, Ukraine** — A strike on a shopping mall killed 4 people, another person was killed elsewhere in Kyiv, and 33 civilians have died over three days of attacks.
2. **Climate** — November averaged 2.05°C above pre-industrial levels, the first month on record to pass 2°C; the WMO called it the strongest El Niño since 1950.
3. **Kim Jong Un** — Wrapped up his first state visit to China after touring the port of Tianjin.
4. **Kim Keon Hee** — South Korea's Supreme Court upheld a 5-year bribery sentence; her total sentence is 9 years.
5. **Nepal** — The death toll reached 5,366, after 3,915 people missing since the August floods were declared dead.
6. **Mauritania** — A migrant boat from Senegal carried 395 passengers; 171 survived and 224 are feared dead (not yet confirmed by the government).
7. **Nvidia** — Jensen Huang testified before the US Senate about AI chips reaching China.
8. **Nobel** — Norway did not renew the chair of the Peace Prize Committee — the first time in 125 years.
9. **Riyadh** — Debris from an intercepted Houthi missile hit a tower, injuring 4 people.
10. **Eisenkot** — A Bennett ally turned against him; his effort to oust Netanyahu goes on.
11. **Orbital weapons** — The Pentagon confirmed China tested an anti-satellite weapon in orbit; the US acknowledged its own orbital weapons.
12. **Epstein** — The Senate passed the Epstein files bill unanimously; it now awaits Trump's signature.
13. **Gaza** — A US general said 500 troops could deploy within 60 days if ordered.

## Index: 24 more stories in the image

- Rubio warned the Ukraine war could spread.
- Trump authorised US military aid for Syria.
- The UAE left the Sudan peace group.
- Germany summoned Russia.
- Ukraine struck the Taneco refinery.
- The US cut Pakistan's UBL bank off from dollar access.
- Canada revoked export permits after a cyberattack.
- The US Supreme Court split over an assault-weapons ban.
- Bitcoin fell to a two-year low after an NSA crypto warning.
- Google launched Gemini 4 Live.
- Denmark and France signed a nuclear deterrence pact.
- Bad Bunny topped Spotify Wrapped for a fifth time.
- Newcastle beat Man Utd 2-1.
- Brentford held Arsenal 1-1.
- South Sudan parties threatened to boycott the election.
- Australia approved the largest NSW coal mine expansion.
- Gambia voted with marbles.
- A storm flooded 20,000 tents in Gaza.
- The US proposed its first definition of ultra-processed food.
- Ford will end Cologne car production in June 2028.
- The NSA urged a faster switch to post-quantum crypto.
- South Korea marked 2 years since martial law.
- Germany planned a €6.7 billion offensive space package.
- Trump said the US also tests weapons in space.

## Sources

BBC, Reuters, AP, AFP, Al Jazeera, CNN, WMO, Copernicus — reported 3 December 2026.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` copies `art.png` (1024x1024, 152896 bytes, under the 1 MiB limit, sha256 `8f914b212ae301a97ac6ce53e668c646ba6943a90a70d14fa86f3a837e336e11`) to `$MAKEFUN_OUTPUT_DIR/entry.png`. Before copying it verifies the PNG is intact — signature, IHDR plus CRC, 8-bit RGB truecolour, exact dimensions, and the IEND chunk — and after writing it checks the copy matches byte for byte, so two runs produce byte-identical output.

<sub>Entered on [make.fun](https://make.fun/?ref=39p607f8&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
