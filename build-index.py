#!/usr/bin/env python3
"""Regenerate talks.json and index.html from the BIMSA YouTube channel.

Usage: python3 build-index.py [path-to-yt-dlp]
Requires yt-dlp. Scrapes the channel video list, keeps #ICBS-tagged
talks, and rewrites talks.json + index.html beside this script.
"""
import json
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).parent
CHANNEL = "https://www.youtube.com/channel/UCiot6Jdkl9pVnSPOiC7qkuw/videos"


def fetch(yt_dlp: str) -> list[dict]:
    out = subprocess.run(
        [yt_dlp, "--flat-playlist", "--print", "%(id)s | %(title)s", CHANNEL],
        capture_output=True, text=True, check=True,
    ).stdout
    rows = []
    for line in out.splitlines():
        if " | " not in line or "#ICBS" not in line:
            continue
        vid, title = line.split(" | ", 1)
        m = re.search(r"#ICBS(20\d\d)", title)
        year = int(m.group(1)) if m else None
        title = re.sub(r"\s*#ICBS20\d\d\s*$", "", title)
        speaker, _, talk = title.partition(": ")
        if not talk:
            speaker, talk = "", title
        rows.append({
            "id": vid, "year": year, "speaker": speaker.strip(),
            "title": talk.strip(), "url": f"https://youtu.be/{vid}",
        })
    rows.sort(key=lambda r: (-(r["year"] or 0), r["speaker"].lower(),
                             r["title"].lower()))
    return rows


def render(rows: list[dict]) -> str:
    years = sorted({r["year"] for r in rows if r["year"]}, reverse=True)
    opts = "".join(f'<option value="{y}">{y}</option>' for y in years)
    data = json.dumps(rows, ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>ICBS Talk Archive</title>
<style>
body{{font-family:Georgia,serif;max-width:60em;margin:2em auto;padding:0 1em}}
input,select{{font-size:1em;padding:.3em}}
li{{margin:.25em 0}} .yr{{color:#666}}
</style></head><body>
<h1>ICBS Talk Archive</h1>
<p>International Congress of Basic Science talks recorded on the BIMSA
YouTube channel. {len(rows)} talks. Search by speaker or title.</p>
<input id="q" type="search" placeholder="Search speaker or title" size="40">
<select id="y"><option value="">All years</option>{opts}</select>
<p id="n"></p><ul id="list"></ul>
<script>
const TALKS={data};
const q=document.getElementById('q'),y=document.getElementById('y'),
list=document.getElementById('list'),n=document.getElementById('n');
function render(){{
  const s=q.value.toLowerCase(),yr=y.value;
  const hits=TALKS.filter(t=>(!yr||t.year==yr)&&
    (t.speaker+' '+t.title).toLowerCase().includes(s));
  n.textContent=hits.length+' talks';
  list.innerHTML=hits.map(t=>'<li><span class="yr">'+t.year+'</span> '+
    '<b>'+t.speaker+'</b> — <a href="'+t.url+'">'+t.title+'</a></li>').join('');
}}
q.addEventListener('input',render);y.addEventListener('change',render);render();
</script></body></html>
"""


if __name__ == "__main__":
    yt = sys.argv[1] if len(sys.argv) > 1 else "yt-dlp"
    rows = fetch(yt)
    (HERE / "talks.json").write_text(
        json.dumps(rows, indent=1, ensure_ascii=False) + "\n")
    (HERE / "index.html").write_text(render(rows))
    print(f"{len(rows)} talks")
