#!/usr/bin/env python3
"""Build a material-mindmap HTML page from a JSON data file.

Usage: python3 build_mindmap.py <data.json> <out.html>

The page engine lives in ../assets/template.html and is never written by hand
for a single map: this script fills it with the data and checks the data first.
Standard library only. Exit 1 with a list of problems if the data is invalid.
"""
import html
import json
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "template.html"
MAX_BRANCHES = 6  # one colour each: b1..b6 in the template

UI_DEFAULT = {
    "id": {"tour": "Tur", "openAll": "Buka semua", "closeAll": "Tutup", "links": "Penghubung",
           "fit": "Paskan", "fitLong": "Paskan ke layar", "closeCard": "Tutup kartu",
           "prev": "Sebelumnya", "next": "Berikutnya", "pause": "Jeda", "play": "Putar",
           "done": "Selesai", "source": "Sumber", "related": "Terkait",
           "hint": "ketuk simpul untuk membuka, ketuk konsep untuk penjelasan"},
    "en": {"tour": "Tour", "openAll": "Open all", "closeAll": "Close", "links": "Links",
           "fit": "Fit", "fitLong": "Fit to screen", "closeCard": "Close card",
           "prev": "Previous", "next": "Next", "pause": "Pause", "play": "Play",
           "done": "Done", "source": "Source", "related": "Related",
           "hint": "tap a node to open it, tap a concept for its explanation"},
}


def main(src, out):
    d = json.loads(Path(src).read_text(encoding="utf-8"))
    errs, warns = [], []

    def need(obj, key, where):
        v = obj.get(key)
        if not isinstance(v, str) or not v.strip():
            errs.append(f"{where}: '{key}' is missing or empty")
            return ""
        return v.strip()

    lang = need(d, "language", "top")
    title = need(d, "title", "top")
    heading = need(d, "heading", "top")
    search = need(d, "search", "top")
    root = d.get("root") or {}
    root_label = need(root, "label", "root")
    root_sum = need(root, "summary", "root")

    ui = dict(UI_DEFAULT.get(lang, UI_DEFAULT["en"]))
    if lang not in UI_DEFAULT and not d.get("ui"):
        warns.append(f"language '{lang}' has no built-in interface words: English used; give 'ui' to translate them")
    ui.update(d.get("ui") or {})
    subtitle = (d.get("subtitle") or "").strip() or ui["hint"]

    branches = d.get("branches") or []
    if not 1 <= len(branches) <= MAX_BRANCHES:
        errs.append(f"branches: {len(branches)} given, 1 to {MAX_BRANCHES} allowed")
    topics_seen, n_topics, n_concepts, kids = {}, 0, 0, []
    for bi, b in enumerate(branches[:MAX_BRANCHES], 1):
        bw = f"branch {bi}"
        bl = need(b, "label", bw)
        bnode = {"l": bl, "c": f"b{bi}", "sum": need(b, "summary", bw), "kids": []}
        if not b.get("topics"):
            errs.append(f"{bw} '{bl}': no topics")
        for ti, t in enumerate(b.get("topics") or [], 1):
            tw = f"{bw} topic {ti}"
            tl = need(t, "label", tw)
            if tl in topics_seen:
                errs.append(f"{tw}: topic label '{tl}' is used twice (links find topics by label)")
            topics_seen[tl] = True
            tnode = {"l": tl, "lec": (t.get("lecture") or "").strip(), "sum": need(t, "summary", tw), "kids": []}
            if not t.get("concepts"):
                errs.append(f"{tw} '{tl}': no concepts")
            for ci, c in enumerate(t.get("concepts") or [], 1):
                cw = f"{tw} concept {ci}"
                cl = need(c, "label", cw)
                text = need(c, "text", cw)
                srcref = need(c, "source", cw)
                if len(cl) > 40:
                    warns.append(f"{cw}: label '{cl}' is {len(cl)} characters; over 40 is cut on the node")
                if len(text) > 420:
                    warns.append(f"{cw} '{cl}': card text is {len(text)} characters; keep it to 1-3 sentences")
                tnode["kids"].append({"l": cl, "lec": (c.get("lecture") or tnode["lec"]).strip(), "text": text, "src": srcref})
                n_concepts += 1
            if len(tl) > 48:
                warns.append(f"{tw}: label '{tl}' is {len(tl)} characters; over 48 is cut on the node")
            bnode["kids"].append(tnode)
            n_topics += 1
        kids.append(bnode)

    links = []
    for li, x in enumerate(d.get("links") or [], 1):
        a, b, lab = (x.get("from") or "").strip(), (x.get("to") or "").strip(), (x.get("label") or "").strip()
        for end in (a, b):
            if end not in topics_seen:
                errs.append(f"link {li}: '{end}' is not a topic label")
        if a == b:
            errs.append(f"link {li}: links a topic to itself")
        if not lab:
            errs.append(f"link {li}: 'label' is missing")
        links.append([a, b, lab])

    meta = (d.get("metadata") or "").strip()
    if "-->" in meta:
        errs.append("metadata: must not contain '-->'")

    if errs:
        print("Not built. Fix the data:", *("  - " + e for e in errs), sep="\n", file=sys.stderr)
        sys.exit(1)

    data = {"l": root_label, "sum": root_sum, "kids": kids}
    js = lambda v: json.dumps(v, ensure_ascii=False).replace("</", "<\\/")
    page = TEMPLATE.read_text(encoding="utf-8")
    fills = {
        "__META__": f"<!--\n{meta}\n-->" if meta else "",
        "__LANG__": html.escape(lang), "__TITLE__": html.escape(title),
        "__SEARCH__": html.escape(search), "__HEADING__": html.escape(heading),
        "__SUBTITLE__": html.escape(subtitle),
        "__DATA__": js(data), "__LINKS__": js(links), "__UI__": js(ui),
    }
    for k, v in ui.items():
        fills[f"__UI_{k}__"] = html.escape(v)
    for k, v in fills.items():
        page = page.replace(k, v)
    if "__META__" in page or "__UI_" in page:
        print("Not built: a placeholder was left unfilled", file=sys.stderr)
        sys.exit(1)
    Path(out).write_text(page, encoding="utf-8")
    print(f"Built {out}: {len(kids)} branches, {n_topics} topics, {n_concepts} concepts, {len(links)} links")
    for w in warns:
        print("  warning: " + w)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
