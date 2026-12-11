---
name: "material-mindmap"
description: "Turn study material the user provides into an animated, interactive mind map: one self-contained HTML page with a concept tree that unfolds on tap, a short explanation card per concept with its source, a guided tour and cross-links between topics. Use for 'mind map', 'mindmap', 'peta konsep', 'peta pikiran', 'concept map' on a lecture, transcript, document, article or a set of them."
---

# Material Mindmap

Build a concept map the user can explore: a horizontal tree (root → branches → topics → concepts) that opens collapsed and unfolds with motion. Tapping a concept opens a card with 1–3 sentences and its source. A guided tour walks the branches and topics, and dashed cross-links show where one topic connects to another. The goal is seeing how the concepts fit together, not reading every detail: concepts over facts.

The page engine is fixed: `assets/template.html`, filled by `scripts/build_mindmap.py`. You write only the data. Never write the page HTML yourself, and never edit a generated page by hand: change the data and build again.

## 1. Require material, explicitly

- The user must name the material: an attachment, an `@`-referenced file, a project doc, pasted text, a URL, or a scope that points at files you can find (e.g. "everything for quiz 2", with the quiz's requirements available to read).
- **Never resolve the material from earlier conversation** when the user has not named it. Ask instead.
- Every concept, card and link comes only from that material. Never add outside knowledge. If a source cannot be read, say so and stop; do not fill the gap from memory.
- If the scope is unclear (which lectures, readings or not, which part of a long document), ask once, in a single message that lists your reading of the scope, and start when the user answers. If the scope is clear, do not ask: build.

With no material, reply with this and nothing else, in the user's language:

> Point me at the material: an attachment, an `@`file, a project doc, pasted text, a URL, or a scope like "lectures 2–8 with readings".
>
> You get one HTML page: a concept tree that unfolds as you tap it, a short card for each concept with its source, a guided tour, and cross-links between topics.
>
> Shortcuts, combinable on one line:
> - `full`: every point of the material, not only the main concepts
> - `artifact`: also publish the page as a private claude.ai artifact

## 2. Settings

| Keyword | Effect | Default |
|---|---|---|
| *(none)* | `brief`: the main concepts. About 15–20 topics and 60–80 concepts for a course-sized scope; fewer for less material (a single article may give 4–6 topics) | on |
| `full` | Every point of the material becomes a concept; topics may hold more concepts, and there may be more topics | off |
| `artifact` | After saving the file, publish it as a private claude.ai artifact (section 6) | off |

Everything else is fixed and needs no setting: the tour, cross-links, lecture tags, light and dark mode (it follows the device), the phone layout.

**Language** follows the language the user wrote the request in. Technical terms the material uses in English stay in English (e.g. *safety culture*, *bundle*, *PDSA*). The interface words come with the build script for Indonesian (`id`) and English (`en`); for any other language, give them in `ui` (section 4).

## 3. Build the tree

Read all the material first, then design the tree before writing any data.

- **Root**: the subject in a few words, and a 1–2 sentence summary of what the whole map covers (it is the first tour step).
- **Branches (2–6)**: the material's natural concept structure, not file order. Pick the grouping that answers the question the user is studying for: if they named a purpose (an exam, a quiz's requirements, a paper), organize by what that purpose asks. Each branch gets a 1–2 sentence summary for the tour.
- **Topics**: one coherent idea, case, model or organization each. Label at most ~45 characters (two lines on the node). Summary 1–2 sentences: what it is and why it matters here. Topic labels must be unique: links and the card's "related" buttons find topics by label.
- **Concepts**: label at most ~40 characters, naming the idea itself ("Fractal management", "Four components"), never "Introduction" or "Other". Card text is 1–3 sentences that state the claim, so it stands alone without reopening the source. Names, numbers, dates and terms exactly as the source has them.
- **Source** on every concept: precise enough to find it again, e.g. `Lecture 3, slides 12–14`, `Sood et al. 2017`, `Ch. 4, p. 88`. Use the material's own lecture or chapter ids.
- **Lecture tag** (`lecture`) on each topic, and on a concept when it differs from its topic, whenever the material spans several lectures, chapters or sources (e.g. `L3`, `L6.1`, `C04`). Leave it out for a single source.
- **Cross-links (`links`)**: 5–12 for a course-sized map, fewer for a small one. Each joins two topics in different places of the tree that share a concept, a method or a cause, and its label names that shared thing in 2–4 words. Only links the material supports; no link just to connect branches.
- Balance: no topic with one concept unless the material really has one point there; split a topic past ~8 concepts (in `full` past ~12).

## 4. Write the data and build

Write the data as a JSON file in a working folder (not next to the output), then run:

```bash
python3 <this skill's folder>/scripts/build_mindmap.py <data.json> <out.html>
```

The script checks the data and stops with a list of problems if it is invalid (missing text, a duplicate topic label, a link to a topic that does not exist, more than 6 branches). Fix the data and run it again. Read its warnings too: a long label is cut on the node, a long card should be shortened.

Data format (all text in the map's language, except `search`):

```json
{
  "language": "id",
  "title": "Short tab title",
  "heading": "Title shown on the page",
  "subtitle": "Optional line under the title, e.g. course and lectures covered",
  "search": "One English paragraph: what the map shows and what it looks like (an interactive concept tree with coloured branches).",
  "metadata": "Optional YAML (section 5), placed in an HTML comment at the top",
  "ui": {"tour": "...", "openAll": "..."},
  "root": {"label": "Subject", "summary": "What the whole map covers."},
  "branches": [
    {"label": "Branch", "summary": "Tour text for the branch.",
     "topics": [
       {"label": "Topic", "lecture": "L3", "summary": "Tour text for the topic.",
        "concepts": [
          {"label": "Concept", "text": "One to three sentences.", "source": "Lecture 3, slide 12"}
        ]}
     ]}
  ],
  "links": [{"from": "Topic", "to": "Other topic", "label": "Shared idea"}]
}
```

`ui` is only needed for a language other than `id` and `en`; its keys are listed in `UI_DEFAULT` in the script. `subtitle` defaults to a one-line usage hint.

If a headless browser is at hand, open the page once and check that it loads without page errors. Skip this where no browser is available.

## 5. Where the file goes

Name the file after the material and the topic, ending in `-Mind-Map.html`, with dashes and no spaces (e.g. `CsQPS-2-to-8-HCO-Mind-Map.html`).

- **In a repository or project with its own conventions** (a `CLAUDE.md` or README that says where study notes go), follow them. If those conventions define study-note front matter, put the same keys in `metadata` (with `format: mind-map`) so the page carries them in its top comment, and give `sources` as paths to the files used. An HTML map gets no Markdown twin. Commit and push only as those conventions say.
- **Otherwise**, save it where the environment keeps files for the user (the working folder, or the outputs folder in a chat), and leave `metadata` out unless the user asked for it.

## 6. `artifact`

Only when the user wrote `artifact`: after saving the file, publish that same file as a private claude.ai artifact with the artifact tools, titled with the map's `title`, and give the user its link. If no artifact tools are available here, say so in one line; the file is still the deliverable.

## 7. Reply

Short, in the user's language: where the file is (and the artifact link, if any), the size (branches, topics, concepts, links), and one line on how to use it: tap to unfold, tap a concept for its card, the tour button, the links button. Never print the data or the card texts in chat.
