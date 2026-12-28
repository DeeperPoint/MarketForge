---
title: Twin Build Estimate — Scope, Skills, Hours and Schedule
status: draft
category: reference
owner: Mustafa Uzumeri
updated: '2026-12-19'
summary: 'How to estimate what it takes to stand up a digital twin: the questions
  to answer, the roles and skills, a task catalogue keyed to the build recipe''s stages
  with hours by role, the order the tasks must run in, how to turn hours into a schedule
  and a Gantt chart, and how actual hours are recorded so the estimates improve. Hours
  are estimates; few are measured.'
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# Twin Build Estimate — Scope, Skills, Hours and Schedule

> **Work in progress.** This guide is a draft. It will be updated as real builds record their
> hours and the details are settled, so expect its figures to change. Where it failed you, say so
> in an issue on this repository.

This is the companion to the [build recipe](../manuals/wiki-to-twin-recipe.md). Give it a new
market's answers to ten questions and it yields an estimate: what is in scope, which skills are
needed, how many hours each role spends, the order the tasks must run in, a schedule and a Gantt
chart. An agent can follow it from start to finish; so can a person with a spreadsheet.

> **State: proposed, and mostly unmeasured.** Few hours in this guide were timed. They come from
> three places, and each figure says which:
>
> - **measured**: timed or counted in a worked example (agent tokens and minutes per scan; elapsed
>   days in the recipe);
> - **roadmap**: the parametric effort model in the project roadmap (a programme document that is
>   not part of this repository), written before the build began with the wiki and never checked
>   against a build;
> - **guess**: this guide's own estimate from how the worked examples went, not timed.
>
> Treat every total as a range for planning, never as a quotation. Totals are given to the nearest
> 100 hours, because the figures are no better than that. The hours for each task are left as they
> are, so that a schedule can be built from them. Section 7 says how actual hours are recorded so
> that the next estimate is better.

---

## DeeperPoint's headline figures

DeeperPoint's own estimates (18 December 2026), for a market of moderate complexity. No build has
logged its hours.

| What is built | Hours |
|---|---|
| A demonstration wiki | 50 to 100 |
| A first wiki to operate on | 200 to 400 |
| A twin mockup with the market's front end, a developer working with AI | 100 to 200 |
| A production market | Several hundred more, sponsor and developer, then maintenance and support with no end date |

The two twins built so far work and are limited: each rests on a preliminary wiki of moderate depth,
and neither is fit to carry real operations. The task catalogue in section 4 was written before these
figures. Use it for the order of the work; where its totals differ, take the figures above.

**Fine tuning and experiments are outside these figures.** The hours for a twin cover building it.
Trying design choices on it afterwards (recipe, stage E) takes more of the sponsor's and the
developer's time, and no one has measured how much.

**Risk handling is outside these figures.** In a market where outside risks bind, protection pages
(recipe, track R) add to the wiki's hours. Anything a market builds beyond recording the terms its
parties agree, such as working out a term or connecting a provider, is not estimated here, and no
market has built it.

---

## 1. The ten questions

Answer these first. Each answer changes the scope, the hours or the schedule.

1. **Does a general wiki for the field exist?** Yes, partly, or no. If yes, the market draws on it
   and stages 0 to 6 are run for a smaller market wiki
   ([knowledge organization manual](../manuals/knowledge-organization-manual.md), section 3).
2. **How complex is the market?** Score the five dimensions in section 2 and take the tier.
3. **Twin or production?** This guide estimates a twin. A production marketplace adds the
   sponsor's business operations, which the roadmap calls not meaningfully parameterizable.
4. **Mode 1 only, or the live application as well?** The suite's rule has been Mode 1 first; the
   second twin moved its screens to the live application in its first week. The answer also sets the
   front end's starting point and its hours (track F).
5. **Ask, the question page, or not?** It is optional and adds about a week.
6. **A marketmap at stage I, or not?** Optional.
7. **Do the reference documents exist,** or must they be found from scratch?
8. **How many hours a week can the sponsor give?** The sponsor is usually the constraint.
9. **How many developer hours a week,** and is a domain reviewer available for the population?
10. **Is this the first, second or third twin** this team has built on the toolchain?

## 2. Scope: the complexity tier

From the project roadmap (section 6.1), unchanged. Score each dimension low, medium or high.

- **Participant types:** 2 (buyer and seller); 3 to 4; 5 or more.
- **Jurisdictions:** one country; 2 to 3 under one trade agreement; 5 or more.
- **How differentiated the product or service is:** a commodity; 10 to 20 attributes; 50 or more,
  some subjective.
- **Reference documents:** 5 to 15; 15 to 50; 50 to 200 or more.
- **Deal structure:** price and quantity; 5 to 8 negotiable terms; 10 or more, multi-stage.

**Tier** is the level most dimensions sit at. Tier 1 is simple (a local farmers' market), tier 2
moderate (specialty manufacturing B2B, one grain corridor), tier 3 complex (defence procurement,
cross-border health services).

**Scale factor on the hours in section 4,** which are given for tier 2: tier 1 × 0.4, tier 2 × 1,
tier 3 × 2.3 (from the ratios of the roadmap's tier totals, 30–60, 72–144 and 156–356 hours).

## 3. Roles and skills

- **Sponsor.** Knows the market from the inside and makes every judgment the recipe stops for:
  scope, rulings, approving each research note, whether a path is real, the anchor story, the
  configuration review. Cannot be replaced by anyone else on the team.
- **Developer with an LLM coding agent.** Runs the skills and the wiki engine, writes
  configuration, orchestrates the research and ingest agents, keeps the citations and the
  validator clean. Needs git, Python and enough of the domain to read a source critically.
- **Domain reviewer.** Checks the synthetic population for plausibility, and reviews any layer page
  that only a member of a group may confirm. Often the sponsor; sometimes someone the sponsor names.
- **Operator.** Builds and releases Mode 1; stands up Mode 2 if wanted.
- **Front-end developer.** Every twin needs its seven screens in its own words and look (the
  recipe's track F). Often this is the developer with an agent; a separate front-end developer or
  designer is needed when the look or the live application goes beyond a fork. The roadmap puts
  vertical-specific UI at 80 to 200 hours and leaves it out of its totals.
- **Reviewer of the screens.** Someone who did not build them reads the running demo against the
  market's thesis (track F, step 9).
- **Agents.** Not a person, but a cost and a duration. Measured on the two scans of 2026-11-29 in the
  second worked example: a research agent used about 250,000 to 330,000 tokens over 10 to 14 minutes;
  the quotation check 130,000 to 170,000 tokens over about 5 minutes; an ingest agent about 310,000
  to 340,000 tokens over about 10 minutes. About 0.7 to 0.8 million tokens per scan, end to end.

## 4. The task catalogue

Hours are for **tier 2, first twin, twin grade**, given as low to high, by role. Multiply by the tier
factor (section 2) and the experience factor (section 5). **Needs** names the tasks that must finish
first. **Basis** says where the figure comes from.

### Stage I · Idea

- **I.1 Write the idea in a paragraph.** Sponsor 1–2 h; developer 1 h. Needs: nothing. Basis: guess.
- **I.2 Marketmap (optional).** Developer 1–3 h, plus model cost. Needs I.1. Basis: guess.
- **I.3 Anchor story.** Sponsor 2–4 h; developer 2–4 h. Needs I.1. Basis: guess.
- **I.4 Catalog entry.** Developer 0.5–1 h. Needs I.1. Basis: guess.
- **I.5 Decide where the knowledge lives; decide the grade.** Sponsor 1–2 h; developer 1–2 h. Needs
  I.1. Basis: guess.
- **I.6 Decision to build.** Sponsor 1 h. Needs I.3, I.5. Basis: guess.

The roadmap gives its market-description phase 8–16 hours at tier 2; the stage's tasks sum to
somewhat more.

### Stages 0 to 6 · The wikis

- **0.1 Read what exists; draft the charter.** Developer 2–4 h. Needs I.6. Basis: guess.
- **0.2 First charter sitting.** Sponsor 1–2 h; developer 1–2 h. Needs 0.1. Basis: guess (two
  sittings in the second example; not timed).
- **1.0 Stand up the wiki.** Developer 2–4 h. Needs 0.2. Basis: measured as "part of day 1" in the
  first example.
- **2.0 Govern: the rules.** Sponsor 2–4 h; developer 2–4 h. Needs 0.2. Basis: measured as "days 1
  to 2" in the first example; it continues through stage 4.
- **3.0 Seed: page types and anchor pages.** Sponsor 2–4 h; developer 6–12 h. Needs 1.0, 2.0. Basis:
  measured as "days 1 to 3" in the first example.
- **4.n Research scans.** Per scan: developer 2–5 h (brief, read the note and the check, report,
  ingest, reconcile, commit); sponsor 0.5–1 h (read the note, decide). Basis: guess for the hours;
  agent load measured (section 3).
  - **How many scans:** a new general wiki at tier 2, 15–30; a market wiki beside an existing
    general wiki, 6–12. Basis: guess, from about 45 batches in the first example and nine scans in
    the second.
  - Scans run in batches of about three; the first batch needs 3.0.
- **0.3 Second charter sitting.** Sponsor 1–2 h; developer 1–2 h. Needs the first batch of 4.n.
  Basis: guess.
- **4.L A lint after each few batches.** Developer 2–4 h; sponsor 0.5–1 h to approve, per lint; about
  one lint per three batches. Basis: guess.
- **5.0 Publish to read (optional for a market wiki).** Developer 4–8 h the first time, then minutes
  per republish; sponsor 1 h. Needs the first batch of 4.n. Basis: measured as "day 4" in the first
  example; the tooling is not packaged.
- **6.0 Close the lint.** Developer 8–12 h; sponsor 2–4 h. Needs every 4.n. Basis: measured as "one
  long day" in the first example.
- **A.0 Ask (optional).** Developer about 40 h; sponsor 4–8 h to read stored answers. Needs 6.0.
  Basis: measured as "about a week" in the first example, with $4 of model cost for model selection.

The roadmap gives knowledge curation 24–48 hours at tier 2, assuming the documents exist. This
guide's tasks for a new general wiki sum to roughly 100 to 200 developer hours and under 100 sponsor
hours, most of it in the scans. The difference is the research discipline the roadmap did not
foresee: one scan, one note, a quotation check and a decision for each topic.

### Stage 7 · Pin, and the market wiki

- **7.0 Pin the export.** Developer 1–2 h. Needs 6.0. Basis: guess; the stage is not written.
- **7.1 The market wiki, if the market draws on a general wiki.** Run stages 0 to 6 for it, with the
  smaller scan count above. Basis: guess; no market wiki has been built yet.

### Stage 8 · Hand to the twin

- **8.1 Configuration** (vocabulary, schema, `marketplace.yaml`, gates). Developer 8–16 h; sponsor
  4–8 h to review. Needs 7.0 and I.3. Basis: roadmap (12–24 hours at tier 2). No guide exists.
- **8.2 Freeze the vocabulary and schema.** The one-way door. Sponsor and developer 1 h to sign
  off. Needs 8.1. Basis: guess.
- **8.3 Population.** Developer 6–12 h. Needs 8.2. Basis: roadmap (8–16 hours). No guide exists.
- **8.4 Plausibility check of the population.** Domain reviewer 2–4 h. Needs 8.3. Basis: guess.

### Track F · The front end, beside stages 0 to 8

Hours are for screens forked from an earlier twin's static front end, unless marked live. **No front
end has been timed:** both twins built theirs without recording hours.

- **F.1 The walk.** Sponsor 2–4 h; developer 3–6 h. Needs I.3. Basis: guess.
- **F.2 Framing, words and look,** on a design canvas. Developer or designer 6–16 h; sponsor 1–2 h.
  Needs F.1. Basis: guess.
- **F.3 Fork the starting point; copy and look on placeholder data.** Developer 8–16 h; live
  application 16–40 h. Needs F.2. Basis: guess; the second twin's plan gave its static fork 10–16
  hours, a plan figure that was never timed.
- **F.4 The knowledge on screen:** labels generated from the schema, routes with their citations,
  Ask, computed figures. Developer 8–20 h. Needs 8.2. Basis: guess.
- **F.5 Wire to the twin's data; the walk from both sides; a reset.** Developer 4–12 h; live
  application 16–40 h. Needs F.4, 8.4 and 9.1 (9.3 for the live application). Basis: guess.
- **F.6 Browser test and the three readings, with the fixes they cause.** Developer 12–40 h;
  sponsor 2–4 h; reviewer of the screens 2–4 h; domain reviewer 1–2 h. Needs F.5. Basis: guess; the
  second twin went through several rounds of this, untimed.

The track comes to about 100 developer hours or less for a fork of static screens, and about 100 to
200 for the live application, against the roadmap's 80–200 for vertical-specific screens.

### Stage 9 · Assemble and deploy

- **9.1 Assemble and release Mode 1.** Operator 4–8 h. Needs 8.4. Basis: roadmap.
- **9.2 Rehearse the walkthrough and give the first showing.** Developer 2–4 h; sponsor 2–4 h.
  Needs F.6 and 9.1. Basis: guess. The roadmap's 16–32 hours for simulation and demonstration now
  sit mostly in track F.
- **9.3 Mode 2 (optional).** Operator 16–40 h for the live stack, plus whatever the gap worklist
  says the engine cannot yet do. Needs 9.1. Basis: roadmap, from its production-infrastructure line;
  the Mode 2 manual is held back for correction.

## 5. Adjustments

- **Experience.** Second twin on the toolchain × 0.6–0.7; third × 0.4–0.5. Basis: roadmap
  assumption, unmeasured.
- **Documents must be found from scratch.** The scan counts above already assume that the wiki's
  research finds them; the roadmap's separate allowance (20–60 hours at tier 2) applies only if you
  used its knowledge-curation figure instead.
- **A layer that a group must review.** Add the group's reviewer, and time for each layer page to be
  read; no figure exists yet.
- **Production grade.** Out of scope here. The roadmap's launch figures (technical 32–80 hours;
  sponsor business operations over 3 to 18 months) are a first pointer.

## 6. From hours to a schedule

**The order of the work.** These must run in sequence: I.1 → I.3 and I.5 → I.6 → 0.1 → 0.2 → 1.0
and 2.0 → 3.0 → the scans → 6.0 → 7.0 → 8.1 → 8.2 → 8.3 → 8.4 → 9.1 → F.5 → F.6 → 9.2. These can
overlap: 5.0 and the second charter sitting run during the scans; the front end's F.1 to F.3 run
beside the wiki stages once I.3 is done, and F.4 once 8.2 is; Ask runs beside stage 7 onward; Mode 2
runs after 9.1.

**The critical path is almost always the scans,** and within them the sponsor's turnaround on each
note, not the developer's hours or the agents' minutes. An agent finishes a scan and its check in
under twenty minutes (measured); a note then waits for the sponsor. **After the population, the front
end's test and readings are on the critical path:** they cannot start until the walk runs on the
twin's own data.

**Elapsed time, stage by stage.** For each stage, take the larger of:

- developer hours ÷ developer hours per week;
- sponsor hours ÷ sponsor hours per week;
- for the scans: number of batches × the sponsor's turnaround per batch (a day if the sponsor
  answers the same day, a week if weekly).

Add the stages along the order above, overlapping where the order allows.

**The Gantt chart.** Write it as a Mermaid `gantt` block, one bar per task or batch, each bar
`after` the task it needs, with a nominal start date. Section 8 has an example.

**What to report.** One line per role with its total hours, low to high; the elapsed weeks (low to
high); the critical path in one sentence; the skills needed; the Gantt chart; and the assumptions,
each marked measured, roadmap or guess. **Round each total to the nearest 100 hours,** and write
"under 100" where that is all that can be said. Work out the schedule from the task hours before
rounding.

## 7. Recording actual hours

An estimate improves only if the actuals are written down. For each twin built:

1. Keep a table in the twin's own folder of actual hours per task in section 4, by role, and the
   elapsed dates of each stage.
2. At the end of the build, compare it with the estimate, task by task.
3. Revise section 4 with the actuals, change each revised figure's basis to **measured** and name
   the twin, and say in the change what the previous figures got wrong.

The agent loads in section 3 are the only per-task figures measured so far.

## 8. Worked example (an illustration of the method, not a commitment)

**The answers.** A market wiki beside an existing general wiki (question 1: yes); tier 2; twin
grade; Mode 1 only, with the screens forked from an earlier twin's static front end; no Ask; no
marketmap; the documents are found by the scans; sponsor 4 hours a week, answering within a week;
developer 20 hours a week, doing the front end as well; first twin on the toolchain.

**Hours** (middle of each range, before the experience factor; the stages are shown as worked, the
total is rounded):

- **Stage I:** sponsor 7, developer 6.
- **Stages 0 to 6, with 9 scans in 3 batches, one lint and no publish:** sponsor 20, developer 65.
- **Track F, a fork of static screens:** sponsor 8, developer 76, reviewer of the screens 3, domain
  reviewer 1½.
- **Stage 7:** developer 2.
- **Stage 8:** sponsor 7, developer 22, domain reviewer 3.
- **Stage 9:** sponsor 3, developer 3, operator 6.
- **Total:** developer about 200 (100 to 200 at the ranges' ends); sponsor, operator, domain
  reviewer and reviewer of the screens each under 100.

**Schedule.** The developer's hours take about 9 weeks at 20 a week, and fit only because F.1 to F.3
use the developer's slack while scan notes wait for the sponsor. The sponsor's take about 11 weeks at
4 a week, and three batches at a week's turnaround each sit on the critical path. After the
population, the front end's wiring, test and readings add about two weeks to the tail. The estimate
is therefore **about 12 to 15 weeks: sponsor-bound through the wiki, then bound by the front end's
test and readings.** Doubling the sponsor's time, or a same-day turnaround on notes, shortens the
first part more than doubling the developer's; starting the front end's walk the week stage I ends
keeps it off the critical path until the population exists.

```mermaid
gantt
  title Example: tier 2 market wiki beside an existing general wiki (nominal dates)
  dateFormat YYYY-MM-DD
  axisFormat %d %b
  section Idea
  Idea, anchor story, places, decision  :i1, 2027-01-04, 14d
  section Wiki
  Charter, first sitting                :c1, after i1, 5d
  Stand up, govern, seed                :s1, after c1, 7d
  Scan batch 1                          :b1, after s1, 7d
  Second sitting                        :c2, after b1, 3d
  Scan batch 2                          :b2, after b1, 7d
  Scan batch 3                          :b3, after b2, 7d
  Close the lint                        :l1, after b3, 4d
  section Twin
  Pin                                   :p1, after l1, 1d
  Configuration and vocabulary freeze   :f1, after p1, 7d
  Population and plausibility check     :g1, after f1, 5d
  Mode 1 build and release              :m1, after g1, 3d
  section Front end
  The walk                              :fe1, after i1, 5d
  Framing, words and look               :fe2, after fe1, 10d
  Fork; copy and look on placeholders   :fe3, after fe2, 10d
  Knowledge and labels on screen        :fe4, after f1, 5d
  Wire to the data; walk both sides     :fe5, after m1 fe4, 3d
  Browser test and three readings       :fe6, after fe5, 10d
  section Showing
  Rehearse; first showing               :d1, after fe6, 3d
```

---

## 9. How this guide changes

Every change is recorded, with the reason in its own words, in a revision log the maintainers keep.
The first revisions are expected to come from the first twin built on the revised recipe (section 7).
The figures from the roadmap stay labelled as such until a build replaces them.
