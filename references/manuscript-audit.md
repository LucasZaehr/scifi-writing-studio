# Manuscript audit

A deep inspection of the whole story or several chapters. Run it when the author asks, and offer it at the rhythm set in the book profile.

**The audit changes nothing in the text.** Its product is a report with flags and feedback.

## Contents

1. Procedure
2. Tension and climax test
3. Story basics test
4. What readers love
5. Science check
6. Report order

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
3. **Count the habits** from `references/prose-patterns.md`. Use `scripts/count_patterns.py` for exact numbers.
4. **Check voices** against the character bible. Does each line fit its speaker? Does each character's change follow the chapters?
5. **Check style harmony:** passages whose voice differs from the rest.
6. **List every full statement of each core idea,** with its location.
7. **Compare with the bibles and notes:** plants without payoff, payoffs without plant, notes the text contradicts, bible entries the text never uses.
8. **Run the tests** in sections 2 to 5.
9. **Write the report** (section 6).

After the audit, offer to apply the Fix items chapter by chapter, and to update the bibles.

---

## 2. Tension and climax test

**For each chapter:**

- **The question** it makes the reader ask.
- **The stakes:** what is lost if it goes wrong, and for whom.
- **The clock:** is the deadline or pressure felt?
- **A tension rating per scene,** from 1 (rest) to 5 (peak), so the curve is visible.
- **Drops:** each place where tension falls without intent. Usual causes:
  - an explanation or recap inside a peak
  - relief that comes too early
  - a rescue by luck or timing
  - a threat that is forgotten
  - a quarrel settled in the scene where it began
  - a stretch where the hero only listens
- **The ending:** a changed situation or an open question?

**For the climax:**

1. Does the outcome follow from a choice the hero makes? Which one?
2. Is the hero's inner weakness tested by the outer problem?
3. Does the theme pay off through action, without being stated?
4. Do the sacrifices cost something the reader has learnt to value?
5. Is the opponent beaten by a rule that was planted earlier? Name the plant.
6. Do the limits hold under pressure, or does anything become easy?
7. Is every helper's act earned by something the hero did before?

**Output:** a tension map (one row per chapter: question, peak, lowest point, ending), then the five changes that would help most, as suggestions.

---

## 3. Story basics test

Answer briefly, with locations. Rate each: strong, adequate or weak.

| Test | Question |
|---|---|
| **The "what if"** | What is the premise in one sentence? Does the story follow its second and third consequences: who profits, who is crushed, what black markets appear? |
| **Characters lead** | Is each scene driven by what someone wants? List scenes driven only by information. |
| **Stakes for everyone** | Does each main character, including the opponent, have a personal reason beyond saving the world? |
| **Clashing world views** | Do the allies disagree about method or belief? |
| **Opponents with a case** | Could each opponent argue that they are right? Must the hero answer an idea, not only escape a threat? |
| **Hard choices** | List the hero's choices between two things they value. List stretches where they only react. |
| **Real sacrifice** | What does each win cost, and did the reader know its value beforehand? |
| **Limits create suspense** | List each technology's limit. Flag anything without one. |
| **Feeling breaks logic** | Where does someone act against reason for a human cause? Is the cause visible? |
| **Twists earned** | For each twist, list the clues planted before it. Flag fewer than two. Does the twist change the meaning of a rule the reader thought they understood? |
| **Rules kept** | Is any rule bent to get the hero out of a corner? |
| **Everyday depth** | Do routines hint at a larger society than is explained? |
| **Theme shapes setting** | Do the pressures of the world serve the question the book asks? |
| **Familiar tropes** | List them. Does each have a fresh turn? |
| **Scope** | Does the cast or the world grow beyond what the story can carry? |
| **Explanations** | Follow the author's explainer setting. Test placement and delivery: does each arrive when a character needs it, and is it owned by someone in the scene? |

---

## 4. What readers love

Drawn from what critics and readers praise in the genre. Feedback only.

| Praise | Test question |
|---|---|
| A point of view that shows human blind spots | Does each part have a moment seen as only this book's narrator or character could see it? |
| Technology changing daily life | Does each chapter show one change in how people eat, work, parent or grieve? |
| No easy sides | Is each side partly right, and is a human partly to blame? |
| Quiet power | Is control shown through language, forms and soft words, not only force? |
| Ideas tested by events | Is each idea argued by something that happens before anyone states it? |
| Character first | Does each big event land on one person? |
| Recognition | Is there a moment that reflects the reader's own life with technology? |

---

## 5. Science check

Run when science checking is on.

1. **Place the book** between hard and soft science fiction, and list its few large inventions. Everything else should follow known science.
2. **List every real-world claim:** names, dates, discoveries, experiments, quotations, quantities.
3. **Verify each one** against a reliable source. Mark it verified, unverified or wrong, with the source.
4. **Check scale and time:** speeds, distances, temperatures, energies, durations, signal delays.
5. **Check the boundary.** A reader should be able to tell real from invented. Flag an invented claim dressed as real, and a real claim that sounds invented.
6. **Report as a table.** Correct nothing in the text.

---

## 6. Report order

1. Summary: the five most important findings
2. Tension map and climax answers
3. Story basics
4. What readers love
5. Science check
6. Logic and continuity flags
7. Core idea occurrences
8. Explainer flags
9. Style harmony and AI-sounding passages
10. Voice flags
11. Counts table, with change since the last audit if known
12. Typos and mechanics
13. New patterns, each with a suggested rule
14. What works and should be protected
15. Open questions for the author

Save the report with its date. Compare with the last one when there is one.
