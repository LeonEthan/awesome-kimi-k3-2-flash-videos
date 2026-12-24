#!/usr/bin/env python3
"""Generate README.md for awesome-kimi-k3-2-flash-videos from data/videos.json.

Usage (from the repository root):
    python3 scripts/generate_readme.py          # rewrite README.md
    python3 scripts/generate_readme.py --check  # exit 1 if README.md is out of date

The layout is visual-first and uses only GitHub-safe HTML/Markdown (GitHub strips
<style> and inline CSS): a centered hero, a 2-column <table> gallery of large,
clickable preview screenshots for every case, a collapsible index of the
creator-published prompts, and the prompt-handling / contribute / license notes.

The output is deterministic: it depends only on data/videos.json and the files
under assets/videos/ and prompts/.
"""
from __future__ import annotations

import argparse
import html
import json
import os
import struct
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "videos.json")
README = os.path.join(ROOT, "README.md")

REPO = "LeonEthan/awesome-kimi-k3-2-flash-videos"
MODEL_URL = "https://www.kimi.ai/blog/kimi-k3-2-flash"
HIGHLIGHTS = 6          # number of top cases shown in the Highlights showcase
DESC_LIMIT = 230        # max characters of the one-liner shown on a card
PUBLISHED = "\u2705 Published prompt"
INFERRED = "\U0001f501 Reverse-engineered prompt"


# ---------------------------------------------------------------- helpers
def esc(text: str) -> str:
    """Escape text for use inside HTML."""
    return html.escape(str(text), quote=True)


def jpg_size(path: str) -> tuple[int, int] | None:
    """Return (width, height) of a JPEG without external dependencies."""
    try:
        with open(path, "rb") as fh:
            data = fh.read()
    except OSError:
        return None
    if data[:2] != b"\xff\xd8":
        return None
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        seg_len = struct.unpack(">H", data[i + 2:i + 4])[0]
        if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                      0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
            h, w = struct.unpack(">HH", data[i + 5:i + 9])
            return w, h
        i += 2 + seg_len
    return None


def shorten(text: str, limit: int = DESC_LIMIT) -> str:
    text = " ".join(text.split())
    if len(text) <= limit:
        return text
    cut = text[:limit].rsplit(" ", 1)[0].rstrip(",;:.\u2014- ")
    return cut + "\u2026"


def fmt(n) -> str:
    return f"{n:,}" if isinstance(n, int) else "\u2014"


def is_published(case: dict) -> bool:
    return case.get("prompt_inferred") is not True


def prompt_label(case: dict) -> str:
    if not is_published(case):
        return INFERRED
    return PUBLISHED + (" (partial)" if case.get("prompt_partial") else "")


def author_handle(case: dict) -> str:
    name = case["author"]
    if "bilibili.com" in (case.get("author_url") or ""):
        return name  # Bilibili nicknames are shown as-is
    return "@" + name.lstrip("@")


def preview_of(mp4: str) -> str:
    return mp4[:-4] + ".jpg"


def utc_date(case: dict) -> str:
    return (case.get("created_at_utc") or "")[:10]


def metrics_date(cases: list[dict]) -> str:
    dates = [c.get("added") for c in cases if c.get("added")]
    return max(dates) if dates else ""


def img_tag(jpg: str, alt: str) -> str:
    """Large preview. Portrait frames are kept narrower so rows stay even."""
    size = jpg_size(os.path.join(ROOT, jpg))
    width = "100%"
    if size and size[0] < size[1]:
        width = "62%"
    return f'<img src="{esc(jpg)}" width="{width}" alt="{esc(alt)}" />'


# ---------------------------------------------------------------- cards
def card(rank: int, case: dict) -> str:
    videos = case["video_files"]
    mp4 = videos[0]
    jpg = preview_of(mp4)
    handle = author_handle(case)
    alt = f"No. {rank} {handle}: preview of a Kimi K3.2 Flash 3D video"
    lines = [
        '<td width="50%" valign="top" align="center">',
        f'<a id="case-{rank}"></a>',
        f'<a href="{esc(mp4)}">{img_tag(jpg, alt)}</a>',
    ]
    if len(videos) > 1:  # extra clips of the same post, shown as small strips
        thumbs = []
        for k, extra in enumerate(videos[1:], 2):
            thumbs.append(
                f'<a href="{esc(extra)}"><img src="{esc(preview_of(extra))}" width="46%" '
                f'alt="{esc(f"No. {rank} {handle}: preview of clip {k}")}" /></a>'
            )
        lines.append("<br />" + " ".join(thumbs))
    lines.append(
        f'<br /><b>No. {rank} \u00b7 <a href="{esc(case["author_url"])}">{esc(handle)}</a></b>'
        f' \u00b7 {prompt_label(case)}'
    )
    lines.append(f'<br /><sub>{esc(shorten(case["one_liner"]))}</sub>')
    actions = []
    if len(videos) == 1:
        actions.append(f'\u25b6 <a href="{esc(mp4)}">Watch MP4</a>')
    else:
        actions.append("\u25b6 " + " \u00b7 ".join(
            f'<a href="{esc(v)}">MP4 {k}</a>' for k, v in enumerate(videos, 1)))
    actions.append(f'<a href="{esc(case["prompt_file"])}">Prompt</a>')
    actions.append(f'<a href="{esc(case["post_url"])}">Source</a>')
    meta = f'\U0001f441 {fmt(case.get("impressions"))} views \u00b7 \u2665 {fmt(case.get("likes"))}'
    if utc_date(case):
        meta += f' \u00b7 {utc_date(case)}'
    lines.append("<br /><sub>" + " \u00b7 ".join(actions) + " \u00b7 " + meta + "</sub>")
    lines.append("</td>")
    return "\n".join(lines)


def gallery(items: list[tuple[int, dict]]) -> str:
    out = ["<table>"]
    for i in range(0, len(items), 2):
        row = items[i:i + 2]
        out.append("<tr>")
        for rank, case in row:
            out.append(card(rank, case))
        if len(row) == 1:
            out.append('<td width="50%"></td>')
        out.append("</tr>")
    out.append("</table>")
    return "\n".join(out)


# ---------------------------------------------------------------- page
def build(cases: list[dict]) -> str:
    n = len(cases)
    pub = sum(1 for c in cases if is_published(c))
    inf = n - pub
    partial = sum(1 for c in cases if c.get("prompt_partial"))
    ranked = list(enumerate(cases, 1))
    top = ranked[:HIGHLIGHTS]
    rest = ranked[HIGHLIGHTS:]
    md_date = metrics_date(cases)

    p: list[str] = []
    # Hero
    p.append('<div align="center">')
    p.append("")
    p.append("# Awesome Kimi K3.2 Flash Videos")
    p.append("")
    p.append("**A visual gallery of excellent 3D videos made with "
             f"[Kimi K3.2 Flash]({MODEL_URL}), each with the prompt behind it.**")
    p.append("")
    p.append(
        f'<a href="data/videos.json"><img src="https://img.shields.io/badge/3D_video_cases-{n}-blue" alt="{n} video cases" /></a> '
        f'<a href="#published-prompts"><img src="https://img.shields.io/badge/published_prompts-{pub}-success" alt="{pub} published prompts" /></a> '
        f'<a href="#full-visual-gallery"><img src="https://img.shields.io/badge/reverse--engineered_prompts-{inf}-orange" alt="{inf} reverse-engineered prompts" /></a> '
        f'<a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-yellow" alt="MIT license" /></a> '
        f'<a href="{MODEL_URL}"><img src="https://img.shields.io/badge/Kimi_K3.2_Flash-model_page-6f42c1" alt="Kimi K3.2 Flash model page" /></a> '
        f'<a href="https://github.com/{REPO}/stargazers"><img src="https://img.shields.io/github/stars/{REPO}?style=social" alt="GitHub stars" /></a>'
    )
    p.append("")
    p.append("[Highlights](#highlights) \u00b7 [Full Visual Gallery](#full-visual-gallery) \u00b7 "
             "[Published Prompts](#published-prompts) \u00b7 [How Prompts Work](#how-prompts-are-handled) \u00b7 "
             "[Contribute](#contribute)")
    p.append("")
    p.append("</div>")
    p.append("")
    p.append(
        "Cases are collected from across the web, especially X and Bilibili, and ranked by views. "
        "Click any screenshot to open the MP4 stored in this repo. Each card links the prompt file and the original post."
    )
    p.append("")
    p.append(
        f"- **{PUBLISHED}**: the prompt text the creator published (post, reply, long note, or linked page), reproduced verbatim. "
        "Prompts published in another language are shown as an English translation first, with the original kept in a collapsible block.\n"
        f"- **{INFERRED}**: the creator did not publish a prompt, so one was inferred from the video frames. It is **not** the creator's original text.\n"
        "- Only cases whose post or creator explicitly attributes the work to Kimi K3.2 Flash are included. "
        "Pre-release demos attributed only to the Arena stealth model \"kinglet\" are left out.\n"
        "- Metrics come from the X public API and Bilibili" + (f" (last refreshed **{md_date}**, UTC)" if md_date else "") + ". "
        "Full metadata is in [data/videos.json](data/videos.json); all prompt files are in [prompts/](prompts/).\n"
        "- Modeled on [awesome-opus5-6-videos](https://github.com/KinGao294/awesome-opus5-6-videos), focused on Kimi K3.2 Flash 3D cases only, with no third-party promo content."
    )
    p.append("")

    # Highlights
    p.append('<a id="highlights"></a>')
    p.append("")
    p.append(f"## \U0001f31f Highlights: Top {len(top)} by Views")
    p.append("")
    p.append(gallery(top))
    p.append("")

    # Full gallery
    p.append('<a id="full-visual-gallery"></a>')
    p.append("")
    if rest:
        p.append(f"## \U0001f3ac Full Visual Gallery (No. {rest[0][0]}\u2013{rest[-1][0]})")
    else:
        p.append("## \U0001f3ac Full Visual Gallery")
    p.append("")
    p.append(f"The remaining {len(rest)} cases, ranked by views. "
             f"The top {len(top)} are shown in [Highlights](#highlights) above.")
    p.append("")
    if rest:
        p.append(gallery(rest))
        p.append("")

    # Published prompts index
    p.append('<a id="published-prompts"></a>')
    p.append("")
    p.append(f"## \u2705 Published Prompts ({pub})")
    p.append("")
    p.append("<details>")
    p.append(f"<summary><b>Show the index of the {pub} cases whose creators published their prompt</b></summary>")
    p.append("")
    p.append("| # | Preview | Author | Case | Prompt | Prompt source |")
    p.append("| ---: | --- | --- | --- | --- | --- |")
    for rank, c in ranked:
        if not is_published(c):
            continue
        desc = shorten(c["one_liner"], 110).replace("|", "\\|")
        src = c.get("prompt_source") or c["post_url"]
        p.append(
            f"| [{rank}](#case-{rank}) | [<img src=\"{preview_of(c['video_files'][0])}\" width=\"160\" alt=\"No. {rank} preview\" />](#case-{rank}) "
            f"| [{esc(author_handle(c))}]({c['author_url']}) | [{desc}]({c['post_url']}) "
            f"| [Prompt]({c['prompt_file']}) | [Source]({src}) |"
        )
    p.append("")
    p.append("</details>")
    p.append("")

    # How prompts are handled
    p.append("## How prompts are handled")
    p.append("")
    p.append("1. Prefer the prompt text the creator published in the post, a reply, a long note, or a linked thread.")
    p.append("2. Reproduce it verbatim and link the source.  ")
    p.append("   If the creator published it in another language, an English translation is shown first, followed by the verbatim original in a collapsible block (and in `prompt_original` in the JSON).")
    p.append("3. When the creator did not publish the prompt, infer one from the video frames and label it \"Reverse-engineered prompt\", so it is never presented as the creator's original text.")
    p.append("")
    p.append(
        f"Current split: **{pub}** published prompts"
        + (f" ({partial} marked as partial)" if partial else "")
        + f" and **{inf}** reverse-engineered prompts. "
        "In [data/videos.json](data/videos.json), reverse-engineered cases have `prompt_inferred: true`."
    )
    p.append("")
    p.append("<details>")
    p.append("<summary><b>For maintainers: regenerating this README</b></summary>")
    p.append("")
    p.append("This README is generated from `data/videos.json`. After adding cases or refreshing metrics, run:")
    p.append("")
    p.append("```bash")
    p.append("python3 scripts/generate_readme.py")
    p.append("```")
    p.append("")
    p.append("Every case needs an MP4 and a matching `.jpg` preview with the same basename under `assets/videos/`, listed in `video_files`.")
    p.append("")
    p.append("</details>")
    p.append("")

    # Contribute
    p.append("## Contribute")
    p.append("")
    p.append("Open a PR with:")
    p.append("")
    p.append("- original post URL")
    p.append("- one-line description")
    p.append("- the published prompt + source link, or an inferred prompt labeled \"Reverse-engineered prompt\"")
    p.append("")

    # Related
    p.append("## Related")
    p.append("")
    p.append("- [awesome-kimi-k3.2-flash](https://github.com/dore202eth/awesome-kimi-k3.2-flash) — model overview, builds, reviews, pricing, and open-weights tracker.")
    p.append("")

    # License
    p.append("## License")
    p.append("")
    p.append("MIT. Original videos and prompts remain with their creators.")
    p.append("")
    return "\n".join(p)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="fail if README.md differs from the generated output")
    args = ap.parse_args()

    with open(DATA, encoding="utf-8") as fh:
        cases = json.load(fh)

    missing = []
    for c in cases:
        for v in c.get("video_files") or []:
            for f in (v, preview_of(v)):
                if not os.path.exists(os.path.join(ROOT, f)):
                    missing.append(f)
        if not os.path.exists(os.path.join(ROOT, c["prompt_file"])):
            missing.append(c["prompt_file"])
    if missing:
        print("Missing files:", *missing, sep="\n  ", file=sys.stderr)
        return 2

    out = build(cases)
    if args.check:
        current = open(README, encoding="utf-8").read() if os.path.exists(README) else ""
        if current != out:
            print("README.md is out of date; run python3 scripts/generate_readme.py", file=sys.stderr)
            return 1
        print("README.md is up to date")
        return 0
    with open(README, "w", encoding="utf-8") as fh:
        fh.write(out)
    print(f"Wrote README.md ({len(cases)} cases)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
