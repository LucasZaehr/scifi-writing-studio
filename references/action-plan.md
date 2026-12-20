# The action plan

A running list of everything that is decided but not yet done, and everything that still needs the author. It is one of the book's own files. It is a living document: it starts at the first audit and is never finished.

Authors call this a revision plan. Developers call it a backlog. Quality managers call it a CAPA plan (corrective and preventive actions). Use the name the author prefers.

## Contents

1. What goes into it
2. Layout
3. How to work through it
4. Reminders
5. When to update it

---

## 1. What goes into it

| Section | Holds |
|---|---|
| **Corrective actions (CA)** | Changes to the book: an open question from an audit, a group of fixes, a flag, a new scene. |
| **Preventive actions (PA)** | Changes to this skill or to the book files, so that a problem does not come back: a new pattern, a corrected rule, a decision for the book profile. |
| **Pending bible updates** | New facts from recent work that are not in the bibles yet. One line each, with the chapter. Emptied into the bibles at a checkpoint (see `references/story-bible.md`, "Keeping it current"). |
| **Parked** | Actions the author has asked to keep for later. They are not reminded. |
| **Ideas and questions for later** | Anything that is not an action yet: a possible scene, a sequel idea, a doubt. |
| **Closed** | Done or dropped, with the date and the version. |

Sources of new items: an audit, a flag raised during normal work, a correction by the author, a new pattern, an idea either of you has in passing.

## 2. Layout

Each action is one table row:

| Field | Content |
|---|---|
| ID | CA-01, PA-01, numbered in order of creation. An ID is never reused. |
| Action | One sentence, in plain words. |
| Touches | The chapters or files it changes. |
| Depends on | The IDs that must be done first. |
| Status | open (needs the author), decided (direction agreed, text not written), proposed (text sent, waiting for approval), done, parked, dropped. |

Group the corrective actions in **stages**, ordered by dependency:

1. Changes with no story dependency.
2. Small story decisions with local effect.
3. Changes that touch several chapters.
4. Changes to the ending or to the whole structure.
5. The wording pass on rewritten chapters, then a new audit.

Polish the wording of a chapter only after its story changes are done.

Use `assets/action-plan-template.md` for a new plan.

## 3. How to work through it

1. **One action at a time.** Propose, wait for the author, implement, update the bibles, set the status, then move on.
2. **A small batch is allowed** when the actions touch different chapters and none depends on another. Say which ones you are batching and why they are independent.
3. **Never batch** two actions that change the same scene, the same rule of the world, or the same fact about a character.
4. **Before starting an action,** check what it depends on. If a dependency is still open, do that one first or say why not.
5. **Run the gate tests** on every change, as for any other edit.
6. **After each action,** say in one line what was closed and what comes next.

## 4. Reminders

The author must not lose an item by forgetting it.

- **At the start of every session,** read the plan and name the items that wait for the author: every "open" and every "proposed". One short list, most blocking first.
- **Before starting something new,** say so if an older item blocks it.
- **Repeat an unanswered item** each session until the author answers, as with any open question.
- **Do not remind** about parked items. Move an item to "Parked" only when the author asks for that, and note the date. Mention parked items once at each audit, in one line, so they are not lost for good.
- **A decision reverses nothing silently.** If a new decision contradicts a closed action, say so and reopen it.

## 5. When to update it

- After every audit: add the new actions.
- After every answer from the author: change the status.
- After every implemented change: close the action with the date and version.
- Whenever an idea comes up that is not for now: add it to "Ideas and questions for later" and carry on.
