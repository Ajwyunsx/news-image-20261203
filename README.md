# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Ajwyunsx/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Ajwyunsx/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One day, one page. A front page for **Thursday, 3 December 2026**: a third day of Russian drone
raids on Kyiv, missile debris over a Riyadh tower, Trump's permitting law, Jensen Huang in the
Senate, a Chinese bomber near Japan, the UAE's exit from Sudan talks, a divided Mercosur — plus
the record El Niño and Europa Clipper's flyby.

Story selection and sources: [RESEARCH.md](RESEARCH.md). The page itself is
[poster.html](poster.html), rendered with headless Chrome to [entry.png](entry.png)
(1024×1024, PNG).

## Stories on the page

- **Kyiv, third day of strikes** — the German embassy and the National Opera damaged; at least nine dead.
- **Riyadh** — debris from an intercepted Houthi cruise missile wounds four in Al-Olaya.
- **Washington** — Trump signs the BAAJA permitting overhaul for power lines and data centres.
- **Senate Banking** — Nvidia's Jensen Huang defends US export controls in public session.
- **East China Sea** — an H-6 bomber and two Y-9s fly within about 150 km of Japan.
- **Sudan** — the UAE leaves the four-nation "Quad"; Khartoum welcomes the move.
- **Mercosur** — the Montevideo summit opens with Brazil isolated on trade.
- **Also today** — the WMO's record El Niño; Europa Clipper's Earth gravity assist.

## Run it

```sh
python3 main.py
```

Copies `entry.png` to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`), creating the directory if
needed. Standard library only, deterministic: two runs produce a byte-identical file.

## License

MIT — see [LICENSE](LICENSE).

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
