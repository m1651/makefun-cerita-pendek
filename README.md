# Cerita Pendek Terbaik untuk Animasi AI

[![make.fun · u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6.svg)](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)
[![rank](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/m1651/makefun-cerita-pendek/rank.svg)](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)
[![reward](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/m1651/makefun-cerita-pendek/reward.svg)](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)

Entry for the make.fun competition **Cerita Pendek Terbaik untuk Animasi AI**
(`u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6`).

## The story

A boy named Arya walks the alleys of Pasar Senen every dusk with an empty
biscuit tin, collecting shadows left behind — the becak driver's, a sleeping
orange cat's, a broken umbrella's. One night he finds the shadow of his late
grandmother, still waiting on a wooden bench for a becak that never comes.
He opens the tin, and the shadows dance home — and for the first time since
last rainy season, Arya does not feel alone.

An original Indonesian short story, written to be drawn shot by shot: neon
light, a flickering sign, dancing shadows on the walls, a grandmother's smile.

## How it works

`main.py` holds the story as a single constant and writes it to
`/output/entry.txt`. Before writing it validates the story (UTF-8, 1–1000
characters, not only whitespace), creates `/output` if needed, then reads
the file back and verifies it byte-for-byte. No network, no external files,
no randomness — the output is always identical.

## Run

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
