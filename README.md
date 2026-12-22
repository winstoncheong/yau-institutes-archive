# Yau Institutes Archive

Searchable index of talks from the institutes and congresses founded by
Shing-Tung Yau — BIMSA, YMSC, SIMIS, ICBS, ICCM — plus adjacent
Russian-school lecture channels. These institutions record their talks
but publish no unified program site or index, and the recordings are
scattered across YouTube, Bilibili, and KouShare (YouTube is blocked in
mainland China, so domestic platforms carry much of the corpus). This
archive collects speaker, title, year, and the retrieval link.

Live search page: https://winstoncheong.github.io/yau-institutes-archive/

## What is tracked

| Source | Platform | Status |
|---|---|---|
| ICBS congress talks (#ICBS2024/2025/2026) | YouTube (BIMSA channel) | Indexed, 1,143 talks in `talks.json` |
| Mathematical Physics School | YouTube | Indexed, 899 videos in `mathematical-physics-school.json` |
| BIMSA seminars/courses (non-ICBS) | YouTube (BIMSA channel) | Indexed, 361 videos in `bimsa-youtube-non-icbs.json` |
| BIMSA | Bilibili | Account identified (1,498 videos); largely duplicates YouTube |
| YMSC (丘成桐数学科学中心), posts ICBS domestically | Bilibili | Sweep in progress |
| SIMIS (数学与交叉学科研究院, Chinese name only) | Bilibili | Sweep in progress |
| Qiuzhen lectures (Bili_求真讲座) | Bilibili | Sweep in progress |
| BIMSA, YMSC, ICBS 2024/2025/2026 rooms | KouShare | Rooms identified, replays exist; not yet indexed |
| ICCM | — | No official account found on any platform |

Full channel registry with URLs: `channels.md`.

## Files

- `index.html` — search page (also served via GitHub Pages)
- `talks.json` — ICBS talk data
- `mathematical-physics-school.json` — MPS channel data
- `build-index.py` — regenerate the ICBS index from the BIMSA YouTube
  channel (requires yt-dlp)
- `channels.md` — every tracked channel/account, with counts and notes

Maintained by Winston Cheong. Talk recordings belong to their
institutes; this index only links to them.
