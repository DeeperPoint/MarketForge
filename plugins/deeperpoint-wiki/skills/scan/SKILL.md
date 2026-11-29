---
name: scan
description: Run one research scan for a wiki — one topic in, one intake note out — and check its quotations. A research agent searches and reads public sources and writes the note in the wiki's intake form (read depth per document, exact quotations, evidence against as well as for, what was not found, an unapproved ingest plan). A second agent re-fetches every source and confirms each quotation word for word. Use when the sponsor has approved a scan topic. DRAFT, work in progress; writes only to the wiki's intake folder, never to wiki pages, and never commits unless asked.
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under the MIT License; see LICENSE. -->

# scan — one topic, one intake note, quotations checked

**Status: draft, revision 2 (2026-11-28). Work in progress.** It has been run on one wiki, in
several batches. It will be revised as it is used on other wikis, so expect it to change. Where it
fails you, say so in an issue on the MarketForge repository, one line for each failure. Revise after
a batch, never during one.

A scan finds out what public sources say about one topic and writes it down so that the sponsor can
decide what enters the wiki. It does not write wiki pages. The note it produces is not a source: a
wiki page later cites the original documents, never the note.

**Input:** `$ARGUMENTS` — the topic, and the wiki it is for. Optional: the rulings it rests on.

**Files beside this skill:** `scan-brief.md` (handed to the research agent) and `check-brief.md`
(handed to the checking agent).

## Rules

1. **One scan, one topic, one note.** A topic that turns out to be two is reported as two; the
   second is not run without the sponsor's say.
2. **The sponsor has approved the topic.** A scan is not run on the agent's own initiative.
3. **Evidence against is searched for as hard as evidence for.** A scan that starts from the
   sponsor's rulings will find support for them. The brief requires a separate search for
   disagreement, and a section saying what it found.
4. **Nothing from memory.** Every factual statement in the note comes from a document read in this
   scan, with its address and how much of it was read. If web access fails, the scan stops and says
   so.
5. **Nothing private goes out.** Search queries and requests carry the topic only: never the
   sponsor's name, the organisation, the project or the wiki's name.
6. **No licensed text.** A paywalled standard is cited by clause; the body's public explanation is
   what gets read and quoted.
7. **The check is done by a different agent,** which is given the note and not the research
   agent's reasoning.

## Step 0 — Set up

Find the wiki (the folder with `wiki.config.yaml`) and read its `intake/README.md`; that file's
rules override this skill where they differ. Read the wiki's `index.md` so the scan knows what the
wiki already holds. Read the rulings the topic rests on in `RULINGS.md`, if there are any.

Name the note: `intake/<YYYY-MM-DD>-<topic-slug>.md`.

## Step 1 — Research

Start one research agent with `scan-brief.md`, filled in with: the topic, what the scan should
establish, the wiki's subject and place, what the wiki already holds on it, the sponsor's rulings
quoted exactly, and the note's path. The agent writes the note and returns a short summary.

Run the first scan of a batch alone. Read its note before starting others, and fix the brief if the
note shows a fault. Later scans in the batch may run in parallel.

## Step 2 — Check the quotations

Start a second agent with `check-brief.md` and the note's path. It re-fetches each source, looks
for each quotation word for word, and writes its results into the note under "Quotation check". It
does not change the body of the note.

## Step 3 — Report

Read the note and the check. Tell the sponsor, per scan:

- what was established, in three or four lines
- what cut against the sponsor's rulings
- what was not found or was blocked
- the check: quotations confirmed, not found, and sources that could not be re-fetched
- the proposed ingest plan's size (how many pages), unapproved

Keep three numbers that tell whether the skill is working: quotations failing the check, the
sponsor's minutes to review the note (ask), and findings the sponsor rejects (after the decision).
Report them with any failure.

Show `git status`. Do not commit unless asked. Name each note by repo and path.

## What happens next is not this skill

The sponsor reads the note and decides: promoted, declined or split. A dated Decision block is
appended to the note. Promoted items go through the wiki's ingest skill, each with its own
plan-and-approve step.
