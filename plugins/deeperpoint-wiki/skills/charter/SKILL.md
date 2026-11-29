---
name: charter
description: Run stage 0 for a market wiki or a general wiki that markets draw on — interview the sponsor and write the wiki's charter. Reads what already exists, drafts proposals, asks the sponsor one question at a time, records each answer in the sponsor's exact words as a dated ruling, and updates the charter. Use when standing up a wiki for a matching marketplace, when a sponsor is ready to answer the charter questions, or to resume a charter with open questions. DRAFT, work in progress; writes only the charter and the rulings log, and never commits unless asked.
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under the MIT License; see LICENSE. -->

# charter — interview the sponsor, write the charter

**Status: draft, revision 2 (2026-11-28). Work in progress.** It has been used for two sittings with
one sponsor, on one wiki. It will be revised as it is used on other wikis, so expect it to change.
Where it fails you, say so in an issue on the MarketForge repository, one line for each failure.
Revise this skill after a sitting, never during one.

A charter is one page that says what a wiki is for, written before any page of the wiki. Most of it
can be drafted from what already exists. The part that cannot is the sponsor's own knowledge: why
deals fail, what people are afraid of, what a requirement is really for, which numbers decide. This
skill gets that by conversation, because a form gets short, abstract answers.

**Input:** `$ARGUMENTS` — optional. A path to the wiki or market folder, a name, or `resume`.

**Files beside this skill:** `question-bank.md` (the questions, in three kinds, with defaults) and
`charter-template.md` (the charter's form).

## Rules that hold throughout

1. **The sponsor's words are recorded exactly, at once.** Do not ask permission to record a
   quotation, and do not tidy it, not even a spelling. Record it, then say in one line where it
   went. Refer to an answer by what it was about ("your answer on lost deals"); the entry number is
   for the files, not for the conversation.
2. **Your reading of an answer is yours until the sponsor says yes.** Anything you infer, extend or
   reword is a proposal. It becomes a ruling only on an explicit yes that can be tied to it.
   Silence is not a yes, and neither is a yes whose target is unclear: record what was plainly
   agreed, and list the rest as unconfirmed.
3. **State readings plainly enough to be wrong.** A clear, wrong reading draws a precise
   correction, and corrections are the best material a sitting produces. Do not hedge a reading
   into something nobody could disagree with.
4. **Follow the sponsor's thread.** If the sponsor goes deep on something the list does not hold,
   stay with it until it is exhausted. The list waits. Put a listed question once; if it is not
   taken up, mark it "put, not taken up" and leave it for a later sitting. Never offer the same
   question twice in one sitting.
5. **Few proposals at a time, each numbered.** At most three in one message, so that an answer can
   be tied to each. Ask for the answer by number.
6. **"I don't know", "I have no case" and "ask someone else" are answers.** Record the first two as
   gaps. Record the third as a referral: the person's role, and their name only if the charter is
   private. A document the sponsor points to is also a referral: read it before the next question.
7. **Write only the charter and the rulings log.** No wiki pages, no page drafts, no research, no
   commit unless the sponsor asks. If the sponsor asks for a page during a sitting, record the
   request and the material, and say it will be drafted after the sitting. A draft made mid-sitting
   costs the sponsor attention the sitting needs.
8. **The sponsor may stop at any point.** What is answered is kept; the rest stays open.

## Step 0 — Find the wiki, its kind and its state

Find the folder the charter belongs in: the folder holding `wiki.config.yaml`, or, if the wiki does
not exist yet, the planning folder. The charter is `CHARTER.md` there and the rulings log is
`RULINGS.md` beside it.

**Which kind of wiki is it?**

- **A market's wiki** serves one kind of deal. It has two sides, a tradeable unit and a list of
  tasks a participant must get done.
- **A general wiki** holds what is true of an industry whoever is trading. Several markets draw on
  it. It has no sides and no task list of its own; its scope is set by the tasks of the markets
  that draw on it.

The template and the bank mark what changes for a general wiki. If you cannot tell which it is, ask.

**What state is it in?**

- **No charter:** a first sitting. Go to Step 1.
- **A charter with open questions:** a later sitting. Read both files, say what is ruled, open, a
  gap, referred or unconfirmed, and go to Step 3 with those.
- **Everything is ruled:** say so and stop.

Say which wiki, which kind and which files before writing anything.

## Step 1 — Read first, ask nothing yet

Read what is already written, so the sponsor is never asked for something on file:

- the market's descriptor (`topic_descriptor.yaml`) and any implementation plan
- the wiki's `wiki.config.yaml`, `index.md`, and any shopping list or intake notes
- for a market's wiki, the index of any general wiki it draws on; for a general wiki, the charters
  of the markets that draw on it
- anything the sponsor has written on the subject that you can find: papers, published series,
  earlier rulings

Then draft the charter from `charter-template.md`, sections 1 to 7, marking every line **[record]**
(with the file), **[ruling]** (with the date, for rulings that predate the charter) or
**[proposal]**. For the questions only the sponsor can answer, draft candidate answers as
proposals, saying what each was drawn from. They exist so the sponsor has something to correct.

Do not run web research here unless the sponsor asked for it. A charter that waits on research does
not get written.

## Step 2 — Sort the questions and show the plan

Take the questions from `question-bank.md`. Drop any that Step 1 answered from the record. Add ones
specific to this wiki that the reading raised. Sort what remains:

- **K — only the sponsor knows.** These get the conversation.
- **D — the sponsor decides.** Each is offered with a recommended default and one line of why.
- **H — housekeeping.** Defaults, confirmed in one go at the close (Step 7).

Tell the sponsor the plan in three lines: how many to talk through, how many decisions with a
recommendation, how many defaults. Say that a first sitting is for the K questions, about thirty
minutes, and that the decisions can wait for a second. Do not show the H list yet.

## Step 3 — The interview

**Start with what the sponsor has seen.** Put K1. If the sponsor has a real case, take it, then
another, with at most three follow-ups each:

- What was the stated requirement or reason?
- What was the other side actually worried about?
- Who decided, and what did they stand to lose?
- What would have changed the outcome?

If the sponsor has no case to share (many will not, from confidentiality or because their knowledge
is of patterns, not incidents), take the fallback the bank gives: what they have seen repeatedly,
and where it is written down. Read what they point to, then put the next question with proposals
drawn from it.

**Then the remaining K questions,** each introduced with numbered proposals: "here are my guesses;
which are right, which are wrong, what is missing?"

**After every answer:**

1. Record the sponsor's words (Step 4) and say in one line where they went.
2. If the answer implies something, say your reading plainly, numbered, as a proposal (Step 6 is
   done here, as you go, not saved for the end).
3. If the sponsor has opened a thread, follow it. Otherwise go to the next question.

**The D questions** belong to a second sitting unless the sponsor wants them now. One at a time,
default first.

## Step 4 — Record each ruling

Append to `RULINGS.md`, newest last. The file opens with two lines saying what it is and that the
numbers exist so other files can point to an entry.

```markdown
### R<n> — <what it is about, short>

- **date:** <YYYY-MM-DD>
- **status:** ruled | default accepted | gap | referred | put, not taken up
- **ruling:** "<the sponsor's exact words>"
- **asked as:** <bank id, "volunteered", or "the interviewer's reading of R<m>">
- **affects:** <charter section; scans or pages that depend on it>
- **what was put to the owner:** <the numbered proposals, when the ruling answers proposals>
- **not ruled on:** <readings still unconfirmed, when there are any>
- **standing of the evidence:** <testimony, expert opinion, a document named; and what has not been
  read or checked>
```

Leave out the last three lines when they do not apply. When a short answer such as "I agree"
confirms proposals, write the proposals out in full under the ruling, because the quotation alone
will mean nothing later.

A real case is recorded whole, as told, under its own number, with a **label** line: real, as told
by the sponsor; whether any party is named; that it has not been checked against a record. A later
correction to a case gets its own entry that points back to it.

## Step 5 — Update the charter

After each ruling, change the charter: a confirmed proposal becomes **[ruling, date, R<n>]**, a
struck one is removed, a corrected one is rewritten in the sponsor's words. Leave unanswered
proposals marked as proposals. If a ruling overturns the frame of a question, rewrite that part of
the charter to the sponsor's frame and say so in the entry.

## Step 6 — Put your readings back

Done during the interview, after each answer (Step 3). From what the sponsor says, state what it
implies for the wiki, as numbered proposals:

- worries the other side had
- what a requirement was for, and how else it was met
- tasks or kinds of knowledge missing from the charter
- numbers that decided something
- what a marketplace would have to do differently

A confirmed reading is recorded as a ruling with the reading written out. An unconfirmed one is
listed in the charter for the next sitting.

## Step 7 — Close the sitting

Close when the sponsor stops, when the K questions are done, or when a thread is exhausted and the
sponsor is flagging. Do not wait for the list to be finished.

**First, the housekeeping defaults.** Show the H list once and ask one question: accept all, or
change which? Record the answer. If the sponsor does not answer, they stay unconfirmed.

**Then report:**

> **Entries recorded N. Questions: ruled N · default accepted N · gaps N · referred N · put, not
> taken up N · not yet put N.**

And list, in the charter's section 8 and in the reply:

1. **What can start now.** Research scans and wiki work whose rulings are in. Each names the
   rulings it depends on. Include new scan topics the sitting raised.
2. **What is blocked,** and on which open question.
3. **Who else to interview,** from the referrals. Each is a sitting of this same skill, K questions
   only.
4. **For the next sitting.** Questions not taken up or not put, readings still unconfirmed, and
   pages the sponsor asked for.

**Then note the skill's failures,** one line each, for its next revision (an issue on the
MarketForge repository). Do not change the skill now.

Show `git status`. Do not commit unless asked. Name the charter and the rulings log by repo and
path.
