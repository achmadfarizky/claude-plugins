# study

Three skills for working through study material. All run on material **you** supply — none invents content from Claude's own knowledge, and none guesses which source you meant from earlier conversation.

Material can be a lecture, podcast, transcript, document, article or web page. Not course-specific.

## `material-explain`

Turns a source into a Markdown study note that rewrites the *delivery* — structure, order, sentence length, examples — while leaving the *content* as the source has it. Built for sources that are badly delivered for learning: podcasts with two people talking over each other, transcripts with no structure, papers written to be formal rather than clear.

- **One source** → a full explanation. Complete, not compressed; no concept dropped for brevity.
- **Several sources** → merged into one topic-organized note. Each topic explained once, labeled with where it is covered, so a topic scattered across several lectures stops being confusing. A per-source index follows the topics.
- Delivered as a `.md` file, not printed in chat.

By default you get a **point sheet**: every point of the material as a short standalone line, nothing left out. It is the revision pass — for checking recall, or reading before a quiz. Each line states the claim, not just the topic name, so it stands on its own without reopening the source.

Shortcuts, combinable on one line:

| Token | Coverage | Delivery |
|---|---|---|
| *(default)* | Everything | Points |
| `article` (alias `details`) | Everything | Prose — the full easy-reading explanation, ~900-1,500 words. The first pass, for material you have not understood yet |
| `brief` | Main ideas only | Points, ~10-15 lines, for orientation |
| `each` | Several sources explained one by one, one file each |  |
| `merge` | Several sources merged into one topic file (already the default for several) |  |

`article` and `brief` are not degrees of the same thing: `brief` cuts what is covered, `article` keeps the coverage and changes the delivery.

Filenames record the depth — `(Point Sheet)`, `(Study Note)`, `(Brief)` — so the three never overwrite each other for the same source.

## `material-mindmap`

Turns material into an animated, interactive mind map: one self-contained HTML page. A horizontal concept tree (root → branches → topics → concepts) opens collapsed and unfolds as you tap it; each concept opens a card with 1–3 sentences and its source; a guided tour walks the branches and topics; dashed cross-links show where topics in different places share an idea. Light and dark follow your device, and it works on a phone.

Built for seeing how concepts fit together across several lectures or readings, e.g. before an exam. The page engine is a fixed template (`assets/template.html`) filled by `scripts/build_mindmap.py`, so every map looks and behaves the same; Claude writes only the data.

| Token | Effect |
|---|---|
| *(default)* | `brief`: the main concepts, about 15–20 topics and 60–80 concepts for a course-sized scope |
| `full` | Every point of the material as a concept |
| `artifact` | Also publish the page as a private claude.ai artifact |

The map is written in the language of your request; technical terms stay as the material has them.

## `material-quiz`

A one-question-at-a-time practice quiz built strictly from the material, designed so test-taking tricks don't work — no length cues, no tone cues, no giveaway distractors, 0 to 4 correct options so you can never infer how many to pick. No score is ever shown; the goal is understanding. Each correction is sent the moment it is graded, as its own message, with the next question following right behind it in the same turn. Ends by offering a retry round on what you got wrong, with the options reshuffled so you can't answer from memory of a letter.

Shortcuts, combinable on one line (e.g. `adv 14q mix desc`):

| Setting | Keywords | Default |
|---|---|---|
| Count | `12q` — any number followed by `q` | 10 |
| Difficulty | `int`, `adv` · `easy` → `int`, `hard` → `adv` | `int` |
| Format | `mc` or `choice` · `fill` or `blank` · `mix` | `mix` |
| Glossary | `desc`, `nodesc` | on |

Before the first question the quiz shows a short status block: the material it understood, then each setting with its current value, the keyword that changes it, and `(default)` on anything you didn't type. A mistyped keyword or a misread scope shows up before you start. Only the glossary can be changed once the quiz is under way; the term glossary is on by default (`nodesc` hides it).

## After installing

If `material-quiz` is already uploaded to your account as a standalone skill, **delete that copy**. Otherwise two versions compete to trigger and you won't know which one you're getting — including which one has the format keywords.

The three skills run independently. None offers to hand off to another; ask for a map or a quiz when you want one, on a study note or on anything else.
