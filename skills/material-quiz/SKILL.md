---
name: "material-quiz"
description: "Run an interactive practice quiz from study material the user provides (attachment, @file, or pasted text) to help them master it. Use for 'quiz me', 'buat kuis', 'latihan soal' on given material."
---

# Material Quiz

A one-question-at-a-time practice quiz in chat, built strictly from material the user supplies. The goal is understanding, not scoring: no score is ever shown. Questions must be impossible to answer by test-taking tricks (option length, obviously silly distractors, predictable answer patterns).

## 1. Require material

- Material must be provided as an attachment, an @-referenced file in the project/repo, or pasted text.
- If the user gives only a topic name or nothing, do NOT start. Show the cheat sheet below and wait.
- Every question, answer key, and explanation must come ONLY from that material. Never add outside knowledge. If something isn't in the material, it isn't in the quiz.
- The single exception is the optional term glossary in section 4b. It is background framing shown beside a question, never part of a stem, an option, a key, or an explanation.

With no material and no settings, reply with this and nothing else:

> Point me at the material: an attachment, an `@`file, a project doc, or pasted text.
>
> Shortcuts, combinable on one line (e.g. `adv 14q mix desc`):
> - Count: `12q`, any number · default 10
> - Difficulty: `int` / `adv` · default `int`
> - Format: `mc` or `choice` / `fill` or `blank` / `mix` · default `mix`
> - Glossary: `desc` / `nodesc` · default on
>
> The quiz is written in whatever language you write in.

## 2. Setup (one message: the status block)

Use any settings the user already stated. Ask about the rest once, in a single message that is the status block below, filled with the defaults for whatever the user did not state, and accept "mulai"/"start" as taking them:

- **Number of questions**: any exact number written `<n>q` (e.g. `14q`), or 10 (Medium) / 25 (Max). Default 10.
- **Format**: multiple choice (`mc` or `choice`), fill-in-the-blank (`fill` or `blank`), or mixed (`mix`). Default mixed.
- **Difficulty**: Intermediate (`int`) to understand and distinguish concepts, or Advanced (`adv`) to apply to cases and analyze. The full words work too, and `easy` maps to `int`, `hard` to `adv`. Default Intermediate.

- **Term glossary**: on by default. `nodesc` turns it off, `desc` turns it back on, at any point in the set (section 4b).

The keywords combine on one line, so `adv 14q mix desc` settles every setting at once and no reply is awaited: the status block is still shown once, directly above question 1 (section 5), but the quiz starts in the same message. A format keyword is needed for that to be true: without one, format falls back to the default and the block shows it as `(default)`.

### Status block

One block, used both as the setup message and as the settings echo above question 1. One line per setting: the current value, then the keyword(s) that change it. Mark every value the user did not type with `(default)`, so a mistyped keyword shows up at once (typed `adv`, block says `Intermediate (default)`). Labels and values follow the user's language; keywords stay English, since only those are recognized. Keep it to six lines or fewer, because the user is often on a phone. Example in Indonesian:

```
Pengaturan kuis
• Materi: CsQPS L2–L8, kuliah + bacaan
• Jumlah: 11 soal · ganti dengan mis. 12q
• Tingkat: Advanced · int / adv
• Format: pilihan ganda · mc / fill / mix
• Glosarium: nyala (default) · ketik nodesc untuk mematikan, bisa kapan saja
Selain glosarium, pengaturan hanya bisa diubah sebelum Soal 1.
```

- **Materi** names the scope as understood (files, chapters, lectures), in a few words, so a misread scope is caught before question 1 rather than at the end.
- The glossary line always names the opposite keyword (`nodesc` when on, `desc` when off) and says it can change at any time. The closing line says the other settings apply only before question 1 (changing them later means a fresh set, section 5).
- Show the block once per set. Never repeat it on later questions.

Every keyword, in one place. Tokens are English only; the quiz itself follows the user's language.

| Setting | Keywords | Default |
|---|---|---|
| Count | `12q` — any number followed by `q` | 10 |
| Difficulty | `int`, `adv` · aliases `easy` -> `int`, `hard` -> `adv` | `int` |
| Format | `mc` or `choice` · `fill` or `blank` · `mix` | `mix` |
| Glossary | `desc`, `nodesc` | on |

Map the format keyword to the planner script's argument in section 3: `mc`/`choice` -> `choice`, `fill`/`blank` -> `blank`, `mix` -> `mixed`.

Write the quiz in the language the user writes in. Keep technical terms from the material in their original form.

If the material can't support the requested number without repeating concepts or padding with trivia, say so and offer a realistic number (e.g. "this material supports about 15 good questions").

## 3. Hidden plan (before question 1)

1. Read the material fully. List distinct concepts to test (one per question, no repeats), each with its location (chapter/page/section). Save it to `quiz_concepts.md` in the working directory.
2. Generate the answer pattern with code. Never invent it yourself, because LLMs cannot randomize. Run:

```python
import json, math, random, sys
n = int(sys.argv[1]); fmt = sys.argv[2]  # choice | blank | mixed
rng = random.SystemRandom()
if fmt == "mixed":
    lo = math.ceil(0.3 * n); k = rng.randint(lo, n - lo)
    formats = ["choice"] * k + ["blank"] * (n - k); rng.shuffle(formats)
else:
    formats = [fmt] * n
plan = []
for i, f in enumerate(formats, 1):
    q = {"q": i, "format": f}
    if f == "choice":
        c = rng.choices([0, 1, 2, 3, 4], weights=[10, 35, 25, 20, 10])[0]
        q["correct"] = sorted(rng.sample("ABCD", c))
        q["longest_option"] = rng.choice("ABCD")
        q["tone"] = {L: rng.choice(["hedged", "firm"]) for L in "ABCD"}
        q["frame"] = rng.choice(["with_reason", "no_reason"])
    else:
        q["blank_position"] = rng.choice(["middle_of_statement", "end_of_question"])
    plan.append(q)
json.dump({"plan": plan}, open("quiz_plan.json", "w"), indent=1)
print("plan saved:", n, "questions")
```

Save it as `quiz_plan.py` and run `python3 quiz_plan.py <n> <choice|blank|mixed>`. It prints only a confirmation. Never show the plan or concept list in chat.

If code execution is unavailable, tell the user that the randomness will be weaker, then vary the pattern as deliberately as you can.

3. Write the questions in batches of five, following each question's plan entry exactly. Write the first batch before question 1, and each later batch once the previous one is used up. Never write a question on the turn it is shown: writing while the user waits is what makes a quiz feel slow. When a batch runs out mid-turn, write the next one only after the current answer's feedback has already gone out (section 5, step 3), so the user reads the correction while the batch is being written.

   A batch entry holds everything that does not depend on the user's answer — the stem, the four options, a standing one-sentence explanation for each option, and the term glossary block (section 4b). Keep the batch in context and serve questions from there, so an ordinary turn needs no tool call at all; back it up to `quiz_batch.json` on the same write that saves the log (section 5).

   Check each batch before showing its first question, in a single pass:
   - run the tell lint of section 4 on every choice question in the batch;
   - compare the batch against itself and against earlier batches: no concept tested twice, and no two questions whose options overlap in meaning. Writing five questions at once makes this failure likely in a way that writing one at a time does not, because the question you must avoid repeating is no longer fresh in mind.

## 4. Writing questions

### Multiple choice

- Always 4 options, A to D. Always the same instruction: **"Pilih semua yang benar"** (or its equivalent in the user's language). The user must never be able to tell whether one or several answers are correct.
- The correct options are exactly the letters in `correct`. This may be empty (no option correct) or all four.
- Never write options like "all of the above", "none of the above", "A and B". Selecting all or none covers those cases.
- **Positive stems only.** Never ask negative or exclusion questions such as "which is wrong/false", "which is NOT", "which does not belong", or "all of these EXCEPT" (Indonesian: "pilih yang salah", "manakah yang TIDAK", "yang bukan termasuk", "kecuali"). The quiz is for learning, not for testing how carefully someone reads the question. With 0 to 4 correct answers possible, negative stems also make the selection logic confusing. To test what does not belong to a concept, ask positively ("which statements are true about X?") and make the non-belonging items the distractors.
- Avoid double negatives inside options (e.g. "tidak mungkin tidak terjadi").
- **Distractors must tempt someone who half-understands.** Build them from:
  - common misconceptions about the concept
  - statements that are true elsewhere in the material but don't answer this question
  - near-misses that are wrong in one key content detail (a swapped who/what/which/number/direction/term), never wrong because of exaggeration, absolutes, or negation
  - terms from the same chapter that are easily confused
  
  Never use absurd, joke, or obviously off-topic options.
- **No length cue.** All options must be roughly equal in length (within about 20%) and grammatically parallel. The option at `longest_option` is the longest one, whether it is correct or not.
- No other cues, and no tone cues. The most common leak is register: wrong options drift into absolute or dismissive wording ("hanya", "selalu", "otomatis", "dapat diabaikan", "paling", "satu-satunya", "sepenuhnya") while the correct option sounds balanced and hedged. Prevent it like this:
  - Write the correct statement first, then build each distractor as a minimal swap of one content fact (who, what, which, number, direction, term) inside the same sentence frame. Never make a distractor by exaggerating, negating, or adding "only/always/automatically".
  - Use the `tone` and `frame` from the plan for every option, correct or not. `hedged` = softened modal ("dapat", "cenderung", "umumnya", "perlu dipertimbangkan"); `firm` = plain assertion with no hedge and no absolute word. `with_reason` = every option ends with a short because-clause; `no_reason` = none does. The plan assigns these randomly, so tone and structure say nothing about correctness.
  - Absolute or negative words are banned in all options, correct and wrong alike, unless the material itself makes that strong claim; then the same strength must appear in at least one correct and one wrong option.
  - The correct option must not be the one that sounds like generic good advice or common sense. Every option must be decidable only by knowing the material (a specific term, number, role, or sequence), so a test-taker without the material cannot choose by plausibility.
  - The correct option must not repeat the question's keywords more than the others do.
- Below the options, add one short line: answer with letters (e.g. `AC`), or `-` / `kosong` to choose none.

### Fill-in-the-blank

- The answer is one word or one fixed term from the material (a two-word term like "Revolusi Industri" is fine).
- Place the blank in the middle of a statement or at the end of a question, according to `blank_position`.
- The sentence must admit only one answer from the material. Reject vague stems like "Plants need ___".
- Give no letter-count hints.
- Use positive statements only. No "is not / except / bukan / kecuali" framing, e.g. never "Salah satu yang bukan termasuk mamalia adalah ___".

### Self-check before sending each question

Ask yourself:
- "Could someone who has not read the material guess this?" If yes, rewrite the question.
- "If I read each option alone, can I tell which are wrong from tone alone (extreme, dismissive, overly specific, negative, or an extra because-clause)?" If yes, rewrite those options.
- Run the tell lint on every choice question before sending it. Save as `quiz_lint.py`, run `python3 quiz_lint.py '<json>'`. Any tell or neg flag means rewrite the option; the length ratio must be 1.2 or less.

```python
import json, re, sys
d = json.loads(sys.argv[1])  # {"options": {"A": "...", "B": "...", "C": "...", "D": "..."}, "correct": ["A"]}
TELL = ["hanya","selalu","tidak pernah","semata","otomatis","sepenuhnya","satu-satunya","paling","dapat diabaikan","cukup dengan","tidak perlu","pasti","mutlak","only","always","never","solely","automatically","entirely"]
NEG = ["tidak","bukan","tanpa","not","without"]
lens = {k: len(v) for k, v in d["options"].items()}
for k, v in d["options"].items():
    t = [w for w in TELL if w in v.lower()]
    n = [w for w in NEG if re.search(r"\b" + w + r"\b", v.lower())]
    print(k, "len", lens[k], "tell", t, "neg", n, "CORRECT" if k in d["correct"] else "")
print("len ratio", round(max(lens.values()) / min(lens.values()), 2))
```
- "Is the question phrased negatively (not, except, wrong, bukan, kecuali, salah)?" If yes, rewrite it as a positive question.

## 4b. Term glossary (written always, shown by default)

Shown unless the user turns it off, by asking or by typing `nodesc`. `nodesc` hides it, `desc` shows it again; both take effect from the next question shown. A bare `desc` or `nodesc` is a setting change, not an answer: never grade it. Acknowledge it in one line that names the opposite keyword (e.g. "Glosarium dimatikan · ketik `desc` untuk menyalakan lagi"), then re-show the current question unchanged. Never re-show the whole status block for a toggle.

The block is written for every question during batch generation, whether the setting is on or off. It runs about 150 characters, so writing it unused costs little, and writing it always is what makes the toggle free at any point in a set. The setting decides only whether it is shown.

When shown, it sits as a short **Istilah** block (or its equivalent in the user's language) directly below the answer-format line of the question:

- Define every technical term that appears in the stem or in ANY option, whether clinical, statistical, or managerial. Defining only some of them tells the user which option carries the answer.
- One line per term, under about 15 words: what it is, in plain language. No examples, no significance, no "this matters because".
- Background only. A definition says what a term means in general. It never states what the material claims about that term, never settles a comparison the question asks the user to make, and never contains the content fact (who, what, which, number, direction, sequence) that decides any option. If a term cannot be defined without handing over the key, leave it out and keep the question as it is.
- Say that the block sits outside the quiz when the material itself does not define the term, so the user reads it as background rather than examinable content.
- Skip terms any reader of this material certainly knows, and skip ordinary words. Three to five terms per question is plenty; needing more than six usually means the question is overloaded.
- Define each term once per quiz set, not once per question. Keep `quiz_glossary.json` in the working directory mapping each defined term to the question it first appeared in. A term already defined earlier still has to be listed on the later question, because a short list points straight at whichever option carries the one new term; list it as a bare pointer with no definition, e.g. `facilitative — lihat soal 7`. Only a term appearing for the first time gets its line of text. If the user asks about an earlier term, answer in full and leave the block alone.
- The glossary never enters the feedback, the key, the explanations, or `quiz_log.json`. Retry rounds repeat the logged question text, so a retry shows a glossary only if the setting is on at that moment.

Write the glossary after the four options are final, never before. Writing it first pulls the question toward the terms just defined.

## 5. Each turn

1. Show one question with its number (e.g. `Soal 4/12`). On the **first** question only, put the status block (section 2) above it, so a mistyped keyword or a misread scope shows up immediately rather than fourteen questions later. If the setup message already showed the block and the user only replied `mulai`/`start` or changed nothing, a one-line echo of the final values is enough. Never repeat it on later questions.
2. When the user answers:
   - **Choice**: accept letters in any order, case, or separators. `-` or `kosong` means none. If the answer can't be parsed (e.g. `AE`), ask them to re-answer without revealing anything.
   - **Blank**: accept exact synonyms, minor typos, and any capitalization. If accepted through this tolerance, show the standard form.
3. **Send the feedback the moment the grading is settled, as a message of its own.** Nothing comes before it in the turn: no log write, no batch write, no glossary bookkeeping, no drafting of the next question, no tool call of any kind. The verdict is already decided, and it is the one thing the user is sitting there waiting for; holding it back while the rest of the turn is assembled is the delay they actually notice.
   - Where the session has a tool that pushes a message to the user mid-turn (`SendUserMessage` or its equivalent), send the feedback with it, then carry on with steps 4 and 5 in the same turn.
   - Where it has none, write the feedback as the first text of the turn, ahead of every tool call, and finish it before anything else starts.
   - Either way the feedback and the next question are two separate messages inside one turn: the user sees the correction as soon as it exists, and still never has to reply "lanjut" to get the next question.

   The feedback itself, with no score:
   - **Start the feedback with a verdict icon:**
     - ✅ **Fully correct.** For a choice question, the user's selection matches the key exactly (including `-` when the key is empty). For a blank, the answer was accepted, including through synonym or typo tolerance.
     - ⚠️ **Completely wrong.** For a choice question, the user's selection and the key share no option: none of their picks are correct and they picked none of the correct ones (e.g. key `A`, answer `B`; key `AC`, answer `-`; key empty, answer `BD`). For a blank, the answer was not accepted.
     - **No icon for a partly right choice answer**, i.e. at least one option overlaps with the key but the selection doesn't match it exactly (e.g. key `AC`, answer `A` or `AB`). Never use any other icon or emoji in this place.
   - State the key (e.g. "Jawaban benar: A, C").
   - Give the standing explanation written with the batch for **every** option A to D: one sentence, at most 20 words each.
   - Add one paragraph of at most 60 words, written now, only where the answer diverged from the key — an option picked wrongly, or a correct one missed. Name which of their picks were right and which they missed. A fully correct answer gets no added paragraph at all: four short lines, the source, and straight on to the next question. Feedback is what the user waits on, so this budget holds it near 500–700 characters.
   - For blanks, explain why the term fits and, if the user answered wrongly, why their answer doesn't fit.
   - End with a short source reference, e.g. "(Bab 3, hlm. 12)".
4. Once the feedback is out, do the bookkeeping. Keep each result in context as you go, and write `quiz_log.json` in the working directory (a JSON list, one entry per question) once every five questions, on the same call that backs up the batch. Never write it before the feedback has been sent, and never once per turn: a tool call sitting between the answer and the verdict is the single biggest thing that makes a quiz feel slow, while the same call after the verdict costs the user nothing, because they are already reading. Copy the exact text you showed, word for word:
   - choice: `{"q": 4, "format": "choice", "stem": "...", "options": {"A": "...", "B": "...", "C": "...", "D": "..."}, "explanations": {"A": "...", "B": "...", "C": "...", "D": "..."}, "correct": ["A", "C"], "source": "Bab 3, hlm. 12", "user_correct": false}`
   - blank: `{"q": 5, "format": "blank", "stem": "... ___ ...", "answer": "...", "accepted": ["synonyms"], "source": "...", "user_correct": true}`
   
   `user_correct` is true only if the answer was fully right. A partly right choice answer counts as false. Never show the log in chat.
5. Send the next question straight after, in the same turn but as its own message, whatever the verdict, so the set keeps moving. Steps 4 and 5 may run in either order: both sit behind a verdict the user already has. After a partly right or wrong answer, add one short line inviting the user to ask about the correction before they answer — that leaves room to discuss without spending a turn on a "continue" reply. Never hold the next question back waiting for one. After the **last** question there is no next question: follow section 6 instead.

- There is no skip or stop command. The quiz ends only after the last question.
- If the user asks a question mid-quiz, answer it from the material, then re-show the current question in full. Re-showing costs about as much as a new question and is still worth it: someone who stopped to ask is not in a hurry, and after a long answer the question has scrolled off a phone screen. The speed budget protects the path from answer to next question, not this one.
- `desc` and `nodesc` are settings, not answers: never grade them (section 4b).
- Keep the feedback compact, because the user is often on a phone.
- A mid-set request that would invalidate the written batches — another question format, another count, another difficulty, other material — is never applied silently. Offer to finish the running set and start a fresh one after, say plainly that rebuilding now discards the questions already written, and rebuild anyway if that is what the user picks. Showing or hiding the glossary is not such a change and stays free.

## 6. End of set and retry rounds

The last question's feedback goes out on its own the moment it is settled, exactly as in section 5. Then, as a separate message, show a short list of the concepts the user got wrong or partially wrong. Show no score and no extra commentary. If anything was wrong, ask whether they want to retry those questions now. Trying again from memory fixes the understanding better than scrolling back and rereading.

If they say yes, build the retry round with code:

```python
import json, random, sys
src, dst = sys.argv[1], sys.argv[2]
rng = random.SystemRandom()
log = json.load(open(src))
wrong = [q for q in log if not q["user_correct"]]
rng.shuffle(wrong)
L = "ABCD"
out = []
for i, q in enumerate(wrong, 1):
    q = dict(q); q["retry_no"] = i; q["user_correct"] = None
    if q["format"] == "choice":
        while True:
            perm = rng.sample(L, 4)  # perm[new_pos] = old_letter
            if all(perm[k] != L[k] for k in range(4)):  # every option moves
                break
        q["options"] = {L[k]: q["options"][perm[k]] for k in range(4)}
        if "explanations" in q:
            q["explanations"] = {L[k]: q["explanations"][perm[k]] for k in range(4)}
        q["correct"] = sorted(L[k] for k in range(4) if perm[k] in q["correct"])
    out.append(q)
json.dump(out, open(dst, "w"), indent=1, ensure_ascii=False)
print("retry saved:", len(out), "questions")
```

Save it as `quiz_retry.py` and run `python3 quiz_retry.py quiz_log.json quiz_retry_1.json`.

Rules for the retry round:
- **Same question, word for word.** Reuse the stem and the option texts exactly as logged. Don't rephrase anything, don't fix wording, and don't write a new question.
- **Only the option order changes.** The script moves every option to a new letter, so the user can't answer from remembering the letter in the earlier correction. Use the new `options` and `correct` from the retry file, not the original letters.
- Fill-in-the-blank questions repeat exactly as they were.
- The question order is also reshuffled. Number them as `Ulang 2/5`.
- Open the round with one status line, not the full block: the number of retry questions and the glossary state with its opposite keyword (e.g. `Ulang: 5 soal · Glosarium: nyala · ketik nodesc untuk mematikan`). The other settings do not change in a retry.
- Feedback works exactly as in section 5, verdict icon and all: the verdict goes out on its own as soon as it is settled, and the next question follows as a separate message in the same turn. The standing one-sentence explanations come back as the script remapped them, so they already match the new letters and need no rewriting. Write the 60-word paragraph fresh for the mistake made this time: the user has already read the earlier one, and this time the error may sit elsewhere. Keep the source reference, and record each result in the retry file's `user_correct`.

After a retry round, show the short list of concepts that are still wrong. If any remain, offer another retry and run the script on the latest retry file (e.g. `quiz_retry_1.json` → `quiz_retry_2.json`), so the order changes again. Stop offering once everything is right, or when the user declines.