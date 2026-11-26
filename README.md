# The World in One Day — 25 November 2026

[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/milkovichian64-stack/news-image-20261125/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/milkovichian64-stack/news-image-20261125/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)

One image that sums up Wednesday 25 November 2026's world news, drawn as a
newspaper front page in a single 1024×1024 picture. Entry for make.fun's
[“Sum up 25 November's world news in one image”](https://make.fun/bounty/news-image-20261125)
bounty.

## What's in the picture

- **Hero:** a Houthi missile hits Riyadh's tallest tower — the second strike
  on the Saudi capital's financial district in a week, 11 wounded; the
  Saudi-led coalition answers by bombing Yemen's Hodeidah port.
- **Huawei convicted in US court** — guilty on 10 of 12 counts (fraud,
  sanctions, theft of trade secrets).
- **Pakistan's 1st astronaut at Tiangong** — Shenzhou-24 docks at China's
  space station with Muhammad Zeeshan Ali aboard, the first foreign astronaut
  to visit it.
- **US proposes new tariffs on 14 partners** — Washington targets industrial
  “excess capacity” after its Section 301 probe.
- **Nvidia's boss returns — and apologises** — Jensen Huang admits “terrible
  mistakes” to staff in his comeback address.
- **Colombia hostages freed** — police storm a Cartagena supermarket after a
  failed armoured-car raid; every hostage rescued.
- **US growth revised up to 4.3%** — stronger third-quarter GDP, with
  inflation still elevated.

Stories cross-checked across Reuters, SCMP and AP-wire reporting of
25 Nov 2026.

## How it runs

`main.py` (Python 3.13, stdlib only) copies the committed `entry.png` to
`/output/entry.png`. No network, no randomness — every run writes the same
bytes. The picture itself was drawn programmatically (Pillow) as a flat
editorial infographic so every headline stays crisp and readable.

## License

MIT — see `LICENSE`.

The drawing source is kept at `tools/draw.py` (Pillow, no assets, no network).
