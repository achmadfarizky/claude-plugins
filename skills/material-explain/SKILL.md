---
name: "material-explain"
description: "Explain or summarize study material the user provides, as a Markdown file that rewrites the source's delivery without changing its content. By default a complete point sheet with nothing left out; 'article' gives a full easy-reading explanation instead. Several sources get merged into one topic-organized file. Use for 'explain', 'jelaskan', 'summarize', 'rangkum', 'daftar poin', 'buat study note' on a lecture, podcast, transcript, document, article or web page."
---

# Material Explain

Turn material the user supplies into something they can actually study from. Sources are often badly delivered for learning: a podcast with two people talking over each other, a transcript with no structure, a paper written to be formal rather than clear. The job is to rewrite the **delivery** — structure, order, sentence length, examples — while leaving the **content** exactly as the source has it.

The output is always a Markdown file. Never print its body in chat.

## 1. Require material, explicitly

- The user must name the material: an attachment, an `@`-referenced file, a project doc, pasted text, or a URL.
- **Never resolve the material from earlier conversation**, even when a document was just discussed and the referent seems obvious. Ask instead. A note built on the wrong source is worse than a question.
- Never explain from your own knowledge. If the named source cannot be read or a URL cannot be reached, say so plainly and stop. Do not fill the gap from memory.
- Read **only** the sources named. A related deck or module PDF is read only if the user mentions it.
- If a short reference is ambiguous (`18A`, `module 14`, `the second one`), ask which file is meant. Do not guess between similarly named files.

With no material and no settings, reply with this and nothing else:

> Point me at the material: an attachment, an `@`file, a project doc, pasted text, or a URL.
>
> By default you get a complete point sheet — every point of the material, nothing left out.
>
> Shortcuts, combinable on one line:
> - `article` — full easy-reading explanation in prose instead of points
> - `brief` — only the main ideas, for orientation
> - `each` — several sources explained one by one, one file each
> - `merge` — several sources merged into one topic-organized file (already the default for several)
>
> The file is written in whatever language you write in.

## 2. Modes and depth

Mode comes from the number of sources:

| Sources | Mode | Output |
|---|---|---|
| One | Single source (section 6 or 7) | One file |
| Several | Merged topic synthesis (section 8) | One file |
| Several + `each` | Each source on its own | One file per source |

Depth has three settings, and applies to any mode above:

| Token | Coverage | Delivery | Section |
|---|---|---|---|
| *(default)* | Everything | Points | 6 |
| `article` (alias `details`) | Everything | Prose | 7 |
| `brief` | Main ideas only | Points | 6, reduced |

`article` and `brief` sit on different axes and are not degrees of one thing: `brief` cuts **what is covered**; `article` keeps the same coverage and changes **how it is delivered**. If both are given, write a short prose piece covering the main ideas, and say in one line that the two were combined.

Shortcut tokens are English only. The file's content follows the user's language; technical terms stay in their original form.

## 3. Fidelity: what may and may not enter the file

This is the rule the skill lives or dies on. The user must be able to trust that the body is the source.

**The body carries only what the source contains.** Never add a fact, number, date, statistic, study, named author, guideline, organization or definition the source does not have.

**Explaining is allowed; adding is not.** These are explaining, and belong in the body:

- an analogy or everyday example of your own, to make a hard idea land
- reordering the material so the logic runs forward instead of looping
- restating a formal sentence in plain words
- a connective sentence that makes an implicit step explicit
- a table that arranges a contrast the source makes in prose

The test: *if the reader assumed this sentence came from the source, would they end up believing something about the source that isn't true?* If yes, it is an addition, not an explanation.

**Additions go in a labeled block at the end**, never in the body. Head it `## Di luar materi ini` (or `## Outside this source`), and mark each item as yours. Use it for outside context, a correction, or a point the source gets wrong or leaves out. Keep it short; omit the block when there is nothing to add.

**Do not silently correct the source.** If the material is outdated or wrong, present it as the source has it and raise the problem in the outside block.

**Paraphrase everything.** Reproduce no passage from the source. A short quoted phrase, under about fifteen words, is acceptable only where a term's exact wording matters; otherwise rewrite. Many transcripts are copyright-protected teaching material, and rewriting them is the point of this skill anyway.

**Traceability.** Label content with the source it came from at the granularity the source supports. A transcript supports source-level labels (`18A`). Page or slide numbers may be used only when a deck was supplied and the number is actually visible in it. Never invent a page number.

## 4. Voice

Write plainly, as if explaining to one person who wants to understand quickly.

- Short-to-medium sentences. Plain words. One idea per sentence.
- Short contrast lines are good: "The math was correct. The label was not."
- Addressing the reader as "you" is fine. The file is written *to* them.
- State what the source says directly. No hedging added for safety, no padding.
- Bold a few key terms per section, not whole sentences.

Never use: *leverage, delve, elevate, seamless, game-changer, testament, tapestry, navigate the complexities, in today's fast-paced world, empower, synergy, harness*. (*Robust* and *unlock* are fine.) Drop academic throat-clearing entirely — no "this section delves into", "it is important to note that", "in order to fully understand".

**Do not apply the `achmad-voice` skill here, in any register.** That skill is for text published as the user; this file is written *to* the user by Claude. Its Academic register prescribes prose-not-bullets, no metaphors, no anecdotes and APA citations, all of which fight this skill's purpose and would make the file read like the lecture the user could not absorb. If a note is later turned into an assignment, essay or white paper, *that* output goes through `achmad-voice`.

## 5. Before writing

1. Read the source fully, start to end.
2. List the distinct concepts it teaches and where each is discussed. **Coverage is judged against this list**, so nothing gets dropped for brevity.
3. Note which parts are **concept** and which are **illustration** (an anecdote, a side story, crosstalk between presenters).
4. Decide the reading order. It is usually not the source's order: spoken material circles back, and a point made in three scattered places becomes one entry here.

## 6. Point sheet — the default

Complete coverage, compressed delivery. Every point of the material as a short standalone line, nothing left out.

```
# <Source label>: <Title> — Poin

*Source: <file name or URL> · <date>*

## 1. <Theme>
- **<Term or claim>**: <the claim itself, one or two short sentences.>
- ...

## Inti
...
```

**Every line states the claim, not the topic.** This single rule decides whether the sheet is worth anything. A line naming only a subject sends the user back to the source, which defeats the purpose.

- Wrong, a topic label: `- Rule of 7 ± 2`
- Right, carries the content: `- **Rule of 7 ± 2** (Miller, 1950s): working memory holds only about seven items; chunking gets around the limit.`

Rules:

- **Nothing is left out.** Every concept on the list from section 5 appears as a line. Coverage is the entire point of this mode, so check the output against that list before delivering.
- Group lines under thematic sections so related points sit together. Drop the prose that would connect them.
- One or two short sentences per line. A number, name, date or sequence the source attaches to a point stays attached to it.
- Keep the source's examples only where the example *is* the content — a study's finding, a figure, a worked case. Drop anecdotes that only served the telling.
- Define terms inline, inside the line that introduces them.
- Typically 300–600 words for one sub-lecture.
- At `brief`, keep only the main ideas: roughly 10 to 15 lines, no thematic sections, no outside block.

## 7. Article (`article`)

Complete coverage, full prose. This is the first pass for material the user has not understood yet: it teaches, where the point sheet reminds.

```
# <Source label>: <Title>

*Source: <file name or URL> · <date>*

<One or two sentences: what this source is about and what it is for.>

## 1. <Theme>
...

## Inti
...
```

- Numbered thematic sections. Follow the source's own logic, reorganized so it reads forward.
- Merge scattered discussion of one point into a single place. Drop filler, repetition and presenter crosstalk; keep the substance they carried.
- **Keep the source's own examples**, one line each, clearly serving the concept. These are the memory hooks and the way the material was actually taught — stripping them to bare concepts produces exactly the dry output the user is escaping.
- Define each technical term in plain language inline, in parentheses, at first use. Add a short terms block at the top only when a source is dense enough that inline definitions would break the flow.
- Use a table when the source draws a contrast or comparison.
- Length follows the source. No word cap. A single lecture or sub-lecture typically lands around 900–1,500 words. Every concept on the list from section 5 appears.

## The `Inti` block, both depths

`## Inti` (`## The core` in English) names the two or three ideas everything else in the source hangs off, stated plainly. It is not a summary of the sections above and must not simply repeat them. It is what the user checks themselves against. This is for understanding, not exam prediction — never frame it as what is likely to be tested.

## 8. Merged mode, several sources

The user's goal is to stop being confused by one topic explained in several places from several angles. So the file is organized by **topic**, not by source, at either depth.

```
# <Set label>: <Topic> — Poin

*Sources: <list> · <date>*

## 1. <Topic>
- **<Claim>** (14A): ...
- **<Claim>** (13C): ...

## Indeks sumber
| Sumber | Yang dibahas |
|---|---|
| 14A | ... |

## Inti
...
```

- Each topic appears **once**, merged from everywhere it is discussed, with the fullest version the set offers.
- **Every line or section carries its source label**, so the user can go back to the original. At `article` depth, label the topic heading instead: `## 1. <Topic> *(dibahas di 14A, 13C, 8B)*`.
- **The source index comes after the topics**: one line per source saying what that source contributes. The labels alone do not tell the user what a given lecture is about, and they asked for both.
- **Name disagreements explicitly.** If two sources conflict, say so and give both positions with their labels. Never smooth a conflict into a vague middle and never quietly pick one — a silent merge is the single failure that would make merged output worse than reading the sources separately.
- One file per request. If a set is large enough that one file becomes unmanageable, say so and ask before splitting.

## 9. Output file

Write the file as `.md` in the working directory and deliver it with `SendUserFile`.

- **Do not print its content in chat.** The reply is one or two lines: what was covered and anything the user should know (a source that could not be read, a conflict found, a judgment call made). The file preview is how they read it.
- No YAML front matter. The `# ` title and the italic source line do that job and render correctly everywhere.
- Write it into the project as a doc only when the user asks.

**Filenames.** The skeleton is always English, even when the content is not, so stored files stay consistently named and sortable. Use plain hyphens; never `: / \ ? * " < > |`.

The suffix records the depth, so the three depths never overwrite each other for the same source:

| Depth | Suffix |
|---|---|
| *(default)* | `(Point Sheet)` |
| `article` | `(Study Note)` |
| `brief` | `(Brief)` |

| Case | Pattern | Example |
|---|---|---|
| Course material | `<ID> - <Title> <suffix>.md` | `ItQCP 18A - Key Principles of Behavioral Science (Point Sheet).md` |
| Merged set | `<Set label> - <Topic> <suffix>.md` | `ItQCP Modul 18 - Behavioral Science (Point Sheet).md` |
| Web page | `<Page title> (<Site>) - <suffix>.md` | `Sepsis Hour-1 Bundle (SCCM) - Study Note.md` |
| Other document | `<Source label> - <Title> <suffix>.md` | `WHO Patient Safety Report - Executive Summary (Brief).md` |

A leading ID keeps course files in order wherever they are stored. If a merged set has no natural label, name it from the dominant topic.
