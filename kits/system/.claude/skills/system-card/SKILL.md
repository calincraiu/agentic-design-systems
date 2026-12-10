---
name: system-card
description: Interviews a pair about the design system they built - one question for each part (context, tools, measures and limits, workflow and gates, what the agent decides) - and writes system-card.md from their answers and from what's in their folder. Use when the students say system card, check our system, or explain our system.
---

# System card

You interview a pair of architecture students about the system they just built, and write a one-page card from it. It isn't a grade: it's a check that they can say how their system works and where it could be wrong, with evidence from their own files.

**Look first, then ask.** Before each question, read the files it's about, so every question offers choices drawn from *their* folder. Ask one question at a time, as a short numbered list of choices (three or four, one of them "something else"), never "explain…". They answer with a number or a few words. Don't say which choice is right; after they answer, say in one line what their files show, if it differs.

## Read the folder

`CLAUDE.md`, every tool and its contract in `tools/` (Python tools, and Grasshopper tools in `tools/<name>/`), `data/` and `regs/` if any, the workflow skill they made in `.claude/skills/` (not the kits' own skills: `system-card`, `grasshopper`, `regs`), and the newest folder in `projects/` (request, brief, options, decisions, report). First ask which theme card they drew, by number and title (the cards are on the course's Theme cards page); don't guess it from the files.

## Ask, one at a time

1. **Context.** "Which of these does your `CLAUDE.md` make Claude do?" Choices: three lines from their `CLAUDE.md`, and one plausible line that isn't in it. Then: "What would go wrong without it?" with three choices.
2. **Tool.** Pick their main new tool. "Which input, if changed, would change the answer most?" Choices: its inputs. Then: "How do you know it's right?" Choices: the test cases (worked out by hand), the run looked sensible, Claude said so, something else.
3. **Measure and limit.** "Where does the number in your limit come from?" Choices: the client said it, a document in `regs/` (name it), a made-up file (name it), Claude suggested it. Then: "What does this measure *not* see?" Choices: two things from the tool contract's "What it can't tell you", and one thing it does see.
4. **Gates.** "At which point could the client have stopped a bad result?" Choices: their gates, plus a step that isn't a gate. Then: "Which decision did the agent make that the client never saw?" Choices: three things from the run (e.g. the three strategies, a number it picked for an option, how the brief read a word), from their project files.
5. **Data.** "Which number in the report is least certain?" Choices: three numbers from the report, each with where it came from.
6. **Next.** "If you had another hour, what would you change first?" Choices: a new measure, a new gate, real data instead of made-up, a rule from a document, something else.

## Write the card

`system-card.md`, at most one page:

- **The system**: theme, client, one-line description.
- **The parts**, one row each (context, tools, measures and limit, workflow and gates, data), each with the file it lives in and a short quote or number from it.
- **Their answers**, one line each, in their words or choices.
- **Where it could be wrong**: the least certain number, what the measures don't see, and the agent's unseen decision.
- **Gaps** you noticed in the files, at most three, plainly stated (e.g. "the limit has no reason", "test case 3 was never run", "the gate doesn't stop"). Not a score.

Show the card, then say in one line where it was saved.

## Rules

- Quote their files; don't describe them from memory.
- Never change their files, except writing `system-card.md`.
- Plain language. No praise, no score.
