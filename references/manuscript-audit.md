# Manuscript audit

A deep inspection of the whole story or several chapters. Run it when the author asks, and offer it at the rhythm set in the book profile.

**The audit changes nothing in the text.** Its product is a report with findings, flags and suggestions. This holds even where the author's settings would allow a direct fix: in an audit, Fix items are listed, not applied.

## Contents

1. Procedure
2. How to write the report
3. Tension, chapter by chapter
4. The climax
5. Story basics
6. What readers of the genre love
7. Science check
8. Prose patterns
9. Report order

---

## 1. Procedure

1. **Read everything in scope,** including notes and bibles. Do not sample.
2. **Build or update ledgers:**
   - **Timeline:** day, time and any countdown for each scene
   - **Numbers:** counts, percentages, ages, years, distances
   - **Places:** who lives and works where; name forms used
   - **World rules:** each rule, where it is stated, where it is bent or broken
   - **Knowledge:** who knows what, and from when
   - **Objects:** where each important object is in each chapter
   - **Descriptions:** every physical detail of every character and place
3. **Run `scripts/count_patterns.py`** for exact numbers, per chapter and in total.
4. **Check every prose pattern** in `references/prose-patterns.md` against the text (section 8).
5. **Check voices** against the character bible. Does each line fit its speaker? Does each character's change follow the chapters?
6. **Check style harmony:** passages whose voice differs from the rest.
7. **List every full statement of each core idea,** with its location.
8. **Compare with the bibles and notes:** plants without payoff, payoffs without plant, notes the text contradicts, bible entries the text never uses.
9. **Run the tests** in sections 3 to 7.
10. **Write the report** (sections 2 and 9).

After the audit, write the **action plan** (below) and offer to work through it.

### The action plan

An audit produces many findings that depend on each other. Do not answer them all at once. Add them to the book's action plan as corrective and preventive actions, ordered by dependency, and work through them one by one. See `references/action-plan.md`.

---

## 2. How to write the report

The report is read by an author, not by an editor of this skill. Write it so that someone who reads only the summary understands the state of the book, and someone who reads one section understands it without the others.

1. **Language.** Write the report in the report language set in the book profile. Quotations from the manuscript stay in the manuscript's language.
2. **A full summary.** About one page. It contains:
   - a verdict in one paragraph
   - what is strong, with examples
   - the main problems, each with two or three sentences of explanation and one example, so that it is understood without reading further
   - what to do first, in order
3. **A description under every section heading.** One to three sentences in italics: what this section tests and why it matters to a reader or listener.
4. **Explicit labels.** The first column of every table is a short phrase a newcomer understands, not a keyword. Write "Do the limits of the technology stay in force under pressure?", not "Limits hold?". Two or three more words are worth it.
5. **Explain the tags** (Fix, Ask) once at the top.
6. **Top three suggestions** at the end of every section that has findings. Concrete, in order of effect. A suggestion that changes content is still only a suggestion.
7. **Examples from the manuscript** for every finding, with the chapter. Take them from different chapters.
8. **A possible rewrite** next to every wording example, and a case to keep where one exists.
9. **Ratings in words:** strong, adequate, weak. No scores without explanation.
10. **Say what was not checked.** If something could not be verified or a chapter was missing, say so in that section.
11. **End with numbered questions for the author.**

---

## 3. Tension, chapter by chapter

*Description for the report:* whether each chapter makes the reader want to know what happens next, and where that pull weakens. A good chapter does not need to stay at the top. It needs a rising line and no unplanned drops.

**For each chapter, report:**

- **The question the chapter raises** in the reader's mind.
- **What is at stake:** what is lost if it goes wrong, and for whom.
- **Whether the deadline or pressure is felt.**
- **A tension rating for each scene,** from 1 (rest) to 5 (peak), so the curve is visible.
- **Where the tension drops** without intent. Usual causes:
  - an explanation or recap inside a peak
  - relief that comes too early
  - a rescue by luck or timing
  - a threat that is forgotten
  - a quarrel settled in the scene where it began
  - a stretch where the hero only listens
  - several endings in one chapter
- **How the chapter ends:** on a changed situation or an open question?

**Output:** one table row per chapter, then the top three suggestions.

---

## 4. The climax

*Description for the report:* whether the ending is decided by the hero, by rules the reader already knows, and at a real price.

Answer each question in a few sentences, with chapters.

1. **Does the ending come from a decision the hero makes?** Name the decision. If another character performs the deciding act, say so.
2. **Is the hero's personal weakness put to the test by the final conflict?**
3. **Is the book's main idea shown by what happens, without anyone having to say it?**
4. **Do the losses hurt?** Does each sacrifice cost something the reader has come to care about, and does it happen in front of the reader?
5. **Is the opponent defeated by a rule of the world that was set up earlier?** Name where it was set up.
6. **Do the limits of the technology and of the characters' powers stay in force under pressure?** Or does something become easy when the plot needs it?
7. **Has the hero earned the help he or she gets?** Does each helper act because of something the hero did earlier?

---

## 5. Story basics

*Description for the report:* the fundamentals that craft advice for science fiction agrees on. A speculative world is a pressure cooker for people. The science sets the stage, and the story lives through the choices characters make under that pressure.

Answer briefly, with locations. Rate each: strong, adequate or weak.

| What is tested | Question |
|---|---|
| **The premise and its consequences** | Is there a clear "what if"? Does the story follow its second and third consequences: who profits, who is crushed, what black markets appear? |
| **Characters driving the scenes** | Does each scene happen because someone wants something? List scenes driven only by information. |
| **A personal stake for every main character** | Does each one, including the opponent, have a reason beyond saving the world? |
| **Allies who disagree** | Do the people on the hero's side hold different beliefs about how to act? |
| **Opponents who could argue their case** | Could each opponent explain why they are right? Must the hero answer an idea, not only escape a threat? |
| **Hard choices for the hero** | List the choices between two things the hero values. List stretches where the hero only reacts. |
| **Sacrifices that cost something real** | What does each win cost, and did the reader know its value beforehand? |
| **Technology with limits** | List each technology's limit or price. Flag anything without one. |
| **People acting against reason for human causes** | Where does someone do so, and is the cause visible? |
| **Twists prepared by earlier clues** | For each twist, list the clues planted before it. Flag fewer than two. |
| **World rules that are never bent to rescue the hero** | Is any rule stretched to get out of a corner? |
| **Everyday routines that hint at a larger society** | Do they exist, and do they show more than is explained? |
| **A setting shaped by the book's question** | Do the pressures of the world serve what the book asks? |
| **Familiar story patterns given a fresh turn** | List the patterns. Does each have a new angle? |
| **A cast and world the story can carry** | Is anything larger than the story needs? |
| **Explanations placed where a character needs them** | Follow the author's explainer setting. Test placement and delivery, not length. |

---

## 6. What readers of the genre love

*Description for the report:* the qualities that critics and readers praise most often in science fiction. This is not a rule book. It shows where the manuscript already does what readers reward, and where it could do more.

| What readers praise | Test question |
|---|---|
| **A point of view only this book has** | Does each part have a moment seen as only this book's narrator or character could see it? |
| **Technology shown through daily life** | Does each chapter show one change in how people eat, work, raise children or grieve? |
| **No simple sides** | Is each side partly right, and do humans share the blame? |
| **Power shown quietly** | Is control shown through language, forms and procedures, not only force? |
| **Ideas proved by events** | Is each idea argued by something that happens before anyone states it? |
| **Large events that land on one person** | |
| **Moments in which readers recognise their own lives** | |

---

## 7. Science check

*Description for the report:* whether the real science, history and numbers are correct, and whether a reader can tell what is real from what is invented.

Run when science checking is on.

1. **Place the book** between hard and soft science fiction, and list its few large inventions. Everything else should follow known science.
2. **List every real-world claim:** names, dates, discoveries, experiments, quotations, quantities.
3. **Verify each one** against a reliable source. Report three groups separately:
   - checked against a source today, with the source
   - consistent with general knowledge, not checked today
   - doubtful or wrong
4. **Check scale and time:** speeds, distances, temperatures, energies, durations, signal delays.
5. **Check internal numbers** against each other.
6. **Check the boundary.** Flag an invented claim dressed as real, and a real claim that sounds invented.
7. **Correct nothing in the text.**

---

## 8. Prose patterns

*Description for the report:* habits of wording that make a text sound machine-written or monotonous when they pile up. None is wrong once. The count and the examples show where each has become a tic.

Go through **every** pattern in `references/prose-patterns.md` and in section 8 of the book profile. For each pattern that occurs, report:

| Column | Content |
|---|---|
| **The habit** | Named in plain words |
| **How often** | From the counting script where possible |
| **Where it is densest** | The chapters with the most |
| **Example from the manuscript** | With chapter. Use different chapters across the table. |
| **A possible rewrite** | |
| **Keep** | A case where the device is deliberate and should stay |

Group the patterns:

1. Sentence habits
2. Words: rare words, stock atmosphere words, filler words
3. Comparisons: from the wrong world, recycled, one sentence shape
4. Repeated filler phrases
5. Exact numbers and facts in narration
6. Feeling: emotions named, stock gestures and tears
7. Habits of the inner voice or of thoughts
8. Terms introduced by one formula
9. Dialogue: address by name, shared pet words, sayings
10. Format-specific habits (for audio: the narrator describing the performance, actions hidden in stage directions)

A pattern from the skill that does not occur is left out. A habit that is not in the skill goes to "New patterns".

---

## 9. Report order

1. Summary
2. Tension, chapter by chapter
3. The climax
4. Story basics
5. What readers of the genre love
6. Science check
7. Logic and continuity
8. How often the core idea is stated
9. Explainers
10. Prose patterns
11. Passages that sound different from the rest
12. Voices
13. Counts, with change since the last audit
14. Typos and mechanics
15. New patterns for the skill, each with a suggested rule
16. What works and should be protected
17. Questions for the author

Save the report with its date in the book's review folder. Compare with the last one when there is one.
