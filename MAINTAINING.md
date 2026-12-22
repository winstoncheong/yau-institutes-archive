# Maintaining this archive

Written 2026-12-22 so anyone (Winston, or an agent on his machines) can
take over without the original context.

## What this is

Index of talk recordings from Shing-Tung Yau's institutes/congresses
(BIMSA, YMSC, SIMIS, ICBS, ICCM) plus the Mathematical Physics School
channel. The institutions record talks but publish no unified program
site or index; recordings scatter across YouTube, Bilibili, KouShare.
YouTube is blocked in mainland China, so domestic platforms carry much
of the corpus and institutional homepages do not link the YouTube
channels (verified 2026-12-22: bimsa.cn and simis.cn have no YouTube
link in their HTML).

## Data files and how each was made

- `talks.json` — 1,143 ICBS talks from BIMSA YouTube channel
  (UCiot6Jdkl9pVnSPOiC7qkuw), titles tagged #ICBS2024/2025/2026.
  Regenerate: `python3 build-index.py [path-to-yt-dlp]`
  (rewrites talks.json + index.html).
- `index.html` — search page over talks.json, served by GitHub Pages
  from main branch root.
- `bimsa-youtube-non-icbs.json` — 361 remaining BIMSA YouTube videos
  (seminars, lecture series, youth classes, ICM 2030 bid).
  Made by listing the channel with yt-dlp --flat-playlist and removing
  ICBS-tagged titles.
- `mathematical-physics-school.json` — 899 videos, YouTube channel
  UCRACd55YrSwO8Fuy4Nx2oAA, same yt-dlp listing method.
- `channels.md` — registry of every tracked account with URLs/counts.
- `bilibili-sweep-2026-12-22.md` — partial Bilibili collection and
  exact resume points.

## Platform notes (verified 2026-12-22)

- YouTube: yt-dlp channel listing works cleanly. Primary source.
- Bilibili: space.bilibili.com returns HTTP 412 to bots; search.bilibili.com
  works but search APIs rate-limit (412 / -799) after bursts. Collection
  route: newest-first video search by account name, filter by author,
  paginate with &page=N, cool down between bursts. From a residential
  network space pages may load directly. Accounts: BIMSA mid 677074443
  (1,498 videos, largely duplicates YouTube), YMSC mid 301113942 (172),
  SIMIS mid 1617416313 (391, Chinese name 数学与交叉学科研究院 only —
  Latin "SIMIS" finds nothing), Qiuzhen mid 348446182 (672).
  No ICBS or ICCM account exists; YMSC posts ICBS domestically.
- KouShare: official rooms with full replays — BIMSA space/329643,
  YMSC space/329644, ICBS 2024 space/342209, 2025 space/395006,
  2026 space/442603. Search works in Chinese only (国际基础科学大会);
  Latin "ICBS" returns nothing. EdgeOne human-check on entry.
  No SIMIS/ICCM presence. Not yet indexed.

## Open work, in priority order

1. Finish Bilibili SIMIS (35/391) and Qiuzhen (36/672) listings;
   resume points in bilibili-sweep-2026-12-22.md.
2. Index KouShare ICBS rooms (may hold sessions not on YouTube).
3. Merge Bilibili/KouShare data into the search page (currently
   index.html covers talks.json only).
4. Periodic refresh: rerun build-index.py; re-list MPS and BIMSA
   non-ICBS; diff against committed JSON. No scheduled job — Winston
   triggers refreshes manually.

## Conventions

- Speaker/title split on first ": " or " - " in video titles; imperfect,
  fix by hand when noticed.
- Retrieval link in every record (`url` field).
- Repo renamed from icbs-archive 2026-12-22; GitHub redirect from the
  old name is intentional and harmless.
