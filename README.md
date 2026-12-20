# Sci-fi writing studio

A skill for Claude that helps an author write, continue, edit, audit and translate a science-fiction manuscript, as a novel or as an audio script.

The author stays in control. The skill fixes wording, and asks before it touches the story.

## What it does

| Job | What you get |
|---|---|
| **Setup** | A short interview that sets the format, the add-ons and how much the AI may change by itself. It drafts your book profile, story bible, character bible and lexicon from your manuscript. |
| **Edit** | Cleaner prose without AI-sounding habits. A list of what was fixed and a table of what needs your decision. |
| **Continue the story** | A scene plan first, then the scene, tested against your world rules, timeline, reveals and character sheets. |
| **Action plan** | A running list of what is decided, what is waiting for you, what is parked and what is only an idea. The skill works through it one item at a time and reminds you of anything left open. |
| **Manuscript audit** | A report with a full summary, then sections on tension, the climax, story basics, what readers love, science, logic, prose patterns and voices. Each section explains what it tests and ends with its top three suggestions. Nothing is changed. |
| **Bibles and lexicon** | Guides and templates for the three reference files that keep a long book consistent. |
| **Convert** | Audio script to book, or book to audio script. |
| **Translate** | A rewrite in the target language from a style sheet, not word for word. |

## How it is built

```
scifi-writing-studio/
  SKILL.md                      the core method, always loaded
  references/
    setup.md                    the setup interview
    prose-patterns.md           do's and don'ts for prose
    gate-tests.md               tests every change must pass
    continuing-the-story.md     writing new scenes and chapters
    manuscript-audit.md         the deep inspection
    story-bible.md              guide and structure
    character-bible.md          guide and sheet
    lexicon.md                  guide and table
    translation.md              translation and rewriting
    format-audio.md             rules for audio scripts
    format-book.md              rules for books
    sound-and-voice.md          add-on: sound cues and voice engines
    conversion.md               audio to book and back
  assets/
    book-profile-template.md    the form for your own book
  scripts/
    count_patterns.py           exact counts of writing habits
```

The skill is generic. Everything about your book lives in your own files:

- **Book profile:** your settings, your decisions, examples from your manuscript, open questions
- **Story bible**
- **Character bible**
- **Lexicon**
- **Manuscript,** one file per chapter

Your book profile overrides the skill. Keep these files private if your book is unpublished.

## Getting started

1. Add the skill to Claude. The package is the file `scifi-writing-studio.skill`. Whether you can add custom skills depends on your plan and your organisation's settings.
2. Start a conversation, attach your manuscript and notes, and say: **"Set up the sci-fi writing studio for my book."**
3. Answer the setup questions. The first one is the language you want to work in. The skill is written in English, but it can talk with you and write its reports in your language. You can say "use the default" at any point.
4. Review the drafted book profile, bibles and lexicon. Fill the gaps marked "not in the text", or leave them.
5. Save those files where you keep your manuscript.

## Everyday use

Attach or point to your book files, then ask in plain words:

- "Edit chapter 4."
- "Continue the story from the end of chapter 9."
- "Run a manuscript audit on chapters 1 to 6."
- "Run the tension and climax test."
- "Update the character bible with what changed today."
- "Convert chapter 2 to book format."
- "Build the style sheet for the French version."

Each task ends with the text, a list of direct fixes, a test table and a flag table. Flags come with options. Nothing flagged is changed until you decide.

## Settings you can change at any time

| Setting | Say |
|---|---|
| Format | "Switch to book format." / "Switch to audio format." |
| Sound and voice add-on | "Turn the sound add-on off." |
| How much the AI changes | "Be more cautious." / "You may fix dialogue voice directly." |
| Explainers | "Never cut my science." / "You may suggest trims." |

## Three levels of freedom

| Level | The AI fixes directly | The AI asks first |
|---|---|---|
| **Cautious** (default) | Typos, spelling, punctuation, formatting | Everything else |
| **Balanced** | Also sentence habits, AI-sounding prose, stock words, close repetition | Content, structure, character, science |
| **Free hand** | Also how explanations are delivered, variation of callbacks and epithets | Plot, character, world rules, cuts, new elements |

Plot, character, world rules, structure and cuts are always your decision.

## The counting script

```
python scripts/count_patterns.py path/to/manuscript --extra "a phrase,another phrase"
```

It prints how often common habits occur, per 10,000 words, and lists phrases repeated four times or more. It gives numbers only. What is too many is your call.

## Keeping it up to date

- After each session the skill offers to update your book files with new facts and decisions.
- When something would help any author, it proposes a change to the skill itself and shows you the exact text first.
- Questions you have not answered are kept in your book profile and repeated until you answer them.

## Limits

- The skill does not replace an editor or a translator. It gives you a consistent second reader that knows your bibles.
- A test can only check what the AI has been given. If a chapter or bible is missing from the conversation, the result says "cannot tell".
- Real-world facts are checked against sources when science checking is on. Check anything important yourself.

## Contributing

Suggestions and corrections are welcome. Please keep examples free of text from unpublished manuscripts.
