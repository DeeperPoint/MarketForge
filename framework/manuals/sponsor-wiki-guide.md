---
title: Sponsor Guide — Building the Wiki That Powers Your Market
status: draft
category: manuals
owner: Mustafa Uzumeri
updated: '2026-12-19'
summary: A guide for a market sponsor building the domain wiki their marketplace runs on — what to gather, how to curate it, the tooling, and how to know when it is done. v0, generalised from one twin; revised after each of the three. Tooling section rewritten against the wiki engine and the engines on 2026-11-29.
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# Sponsor Guide — Building the Wiki That Powers Your Market

**You know your market. This guide turns that into the thing the software cannot supply.**

It is written to be used without us. Everything below — the install, the keys, the commands, the
failure modes — is here because you should not need to ask anyone. Where something is genuinely hard
or not yet built, it says so.

> ### ⚠️ Status: v0 — a hypothesis, not yet a proven guide
>
> **This draft generalises from one worked market.** By the project's own discipline, *abstraction
> from a single example is a guess* — so treat this as the current best statement of the method, not
> as something that has been shown to work in a stranger's hands.
>
> **How it becomes trustworthy:** the owner and team are building three twins in three genuinely
> different domains, deliberately as **learning exercises for this document**. Two are built. Each
> build records where the method below was wrong, ambiguous, or silent, and the guide is revised
> against that record. §10 says how, and what its passing grade is.
>
> **The order of the work is now the [build recipe](wiki-to-twin-recipe.md)'s, stages 0 to 8.**
> This guide is the sponsor's view of it: what to gather, the judgment only you can supply, and the
> tooling. §6 was rewritten on 2026-11-29 against the wiki engine and the three engines as they
> stand. Where a step is not usable yet, it says what would have to be built.
>
> **What that means for you today.** The method is sound enough to work from and the tooling is real
> — but expect gaps, and **tell us where you hit one.** A place where this guide failed you is worth
> more to the next reader than a place where it worked.

---

## 0. Read this first: which half of the work this is

A working market twin has two halves, and almost everyone guesses wrong about which is hard.

| | The front end | **The wiki** |
|---|---|---|
| What it is | Seven screens, search, matching UI, deal brief | Your market's knowledge |
| Who can build it | **A developer who knows nothing about your industry**, given your words and one story of a deal | **Only someone who knows your industry** |
| Reused across markets? | In part — each twin so far started from an earlier one's screens; there is no template yet | **Never.** Yours alone |
| How long | First twin: three files. Second: three shapes in its first week, then about three weeks of logged changes | **Weeks of expert attention** |

**The screens are not the hard part.** Each twin so far started from an earlier twin's screens and
reworked them in the market's words (recipe, track F). Sponsors routinely assume this is the
expensive part and that the wiki is *"just uploading our documents."* Both are backwards, and a
project that plans on that basis fails in a specific, recognisable way: a beautiful marketplace that
matches nobody correctly, because it does not know what your industry means by the words in its own
forms.

> **A wiki is not a document dump.** It is a *curated, tagged, cross-referenced* body of knowledge
> with provenance on every claim. The difference is not tidiness — it is whether a machine can use
> it to make a decision.

This is also the one part you cannot delegate to us. We do not have your domain expertise, and a
plausible-looking market built without it is worse than none, because nobody in the room can tell it
is wrong.

---

## 0.1 Starting fresh, or joining a domain that already has a wiki?

Some domains already have a **domain wiki** — a shared, curated knowledge base other markets in
the same industry draw on (manufacturing has one, for example). If yours does, you are not building a
wiki from nothing. You are building two much smaller things on top of it:

| | What it is | Who owns it | Size |
|---|---|---|---|
| **The domain wiki** (layer 1) | Facts true across your whole industry — pulled, never edited by you | The domain's community/DeeperPoint, on its own clock | Large, already built |
| **Your local vault** (layer 2) | What is specific to your market, or not yet good enough for the domain wiki | **You** | Small by design |

**The test for what goes in your local vault:** keep it local if (a) the domain wiki's curator
would reject it — demo-derived, provisional, uncited, synthetic; (b) it only makes sense next to
your market's own schema or deal shape — watch profiles, your vocabulary gap list, hard-gate
dimensions; or (c) it is a staging copy on its way somewhere else, like a story awaiting review. A
cited fact true across the industry belongs upstream in the domain wiki, tagged to your market if
it is transactional — not copied into your vault.

What belongs in which is set out more fully, with the owner's rulings, in the
[knowledge organization manual](knowledge-organization-manual.md), places 1 to 3.

**You never edit the domain wiki directly.** It is pulled in as a read-only, pinned copy
(`knowledge/wiki/`), advanced only when you deliberately choose to take a newer version. Your
additions live in `knowledge/local/`, built the same way §6 below describes, just smaller. The two
are combined automatically into the one view everything downstream reads — you never have to think
about the merge once it is set up for you.

**If your domain has no wiki yet,** everything you build starts as your local vault, and the parts
that turn out to be true beyond your own market become the seed of a domain wiki for whoever comes
after you in your industry. Nothing in §§1–11 below changes — you are simply the first tenant of
layer 1 as well as layer 2.

*(The full two-layer design, and the short brief for whoever sets the two layers up, are not part
of the public repository.)*

---

## 1. What "fully empowering your market" actually means

Your wiki has to produce four things. They are separable, they are individually checkable, and
**most wikis stall having produced only the first two.**

| # | The wiki produces | Which powers | You are done when |
|---|---|---|---|
| **1** | **Vocabulary** — the controlled terms of your trade | The profile fields participants fill in, and what the matcher compares | Most marketplace values trace to a wiki page rather than to someone's guess |
| **2** | **Reference library** — the authoritative text | Domain Q&A, and a deal document a bank or lawyer can read | A participant's real question is answerable with a citation |
| **3** | **Alternative routes** — the approved ways round a requirement | **Matches that would otherwise silently fail** | Every hard requirement in your market carries at least one route, or an explicit "none exists" |
| **4** | **Benchmarks and templates** — rates, ranges, model clauses | The value a participant sees on screen | A participant learns something they did not already know |

**Item 3 is the one that distinguishes a market that works from one that merely runs**, and it is
the one almost nobody thinks to gather. It gets its own section (§4) because it is the least
obvious and the highest value.

### Why item 3 matters more than it sounds

Requirements in most industries are written as **proxies**. A buyer writes *"must be NADCAP
accredited"* when the real need is *assurance that a critical process is controlled* — and there are
recognised, legitimate ways to provide that assurance without holding the accreditation: subcontract
the process to an accredited house, obtain customer-directed source approval, or note that the
accreditation is per-process and the buyer's part does not touch the process in question.

**Insiders know these. Newcomers do not.** That asymmetry is one reason your market is thin. A
matcher that only understands the proxy will reject viable counterparties **silently** — no error,
no complaint, no record. It is the most expensive failure a thin market can have, and your wiki is
the only thing that prevents it.

---

## 2. What you need before you start

**Time is the real prerequisite.** Expect the gathering and judgment to take weeks of an expert's
attention, spread out. The software steps take an afternoon.

| Need | Notes |
|---|---|
| **Python 3.12+** and **git** | Standard installs |
| **An LLM coding agent: Claude Code** | ⚠️ **A real dependency, not a convenience.** The wiki engine's workflows are *agent instructions*, not scripts. Without an agent that can read files and edit them, you are curating by hand. The engine is packaged as a Claude Code plugin; another agent can follow its skill files, by hand |
| **The wiki engine** — the `deeperpoint-wiki` plugin | Open source (MIT), in the [MarketForge repository](../../plugins/deeperpoint-wiki/README.md). It interviews you for the charter, runs research scans, ingests, checks and answers questions. Install below |
| **[CommonContext](https://github.com/DeeperPoint/CommonContext)** (later) | Open source (MIT). Converts your own documents to Markdown, and builds what the marketplace engines read from your wiki (§6.7) |
| **An OpenRouter API key** | [openrouter.ai](https://openrouter.ai). One key does everything, including embeddings. Budget tens of dollars, not thousands |
| Docker (later, optional) | Only when you load the result into a running marketplace |

In Claude Code:

```
/plugin marketplace add DeeperPoint/MarketForge
/plugin install deeperpoint-wiki@marketforge
```

And, when you reach §6.4 or §6.7:

```bash
git clone https://github.com/DeeperPoint/CommonContext.git
cd CommonContext
python3 -m venv .venv
./.venv/bin/pip install pymupdf4llm markdownify beautifulsoup4 openpyxl requests \
    openai tenacity pyyaml pydantic jsonschema httpx python-dotenv
printf 'OPENROUTER_API_KEY=sk-or-...\n' > .env
```

`pip install -r requirements.txt` installs everything instead, including the OCR converter behind
`--full` and the curation GUI. It is a much larger download.

### 2.1 Who does this, and for how long

**If you are a prospective sponsor, DeeperPoint can help you get started. After that, running it is
your decision, on your terms.**

Concretely: a prospective sponsor who is considering a market with DeeperPoint can expect help
standing up the tooling above and working through the first ingestion pass. That help is arranged
with you directly, so write first (see [deeperpoint.com](https://deeperpoint.com/about.html)); it is
not a support service that comes with cloning this repository. What happens after the start — who
keeps curating, how often, with what review process — is
**your organisation's call, not ours.** Keep doing it yourself, assign it to a domain expert on
staff, or contract it out; DeeperPoint does not take on indefinite operational maintenance of your
wiki. The tooling is built on that assumption: everything in §6 runs from an ordinary clone with an
API key, not from anything only we can operate.

---

## 3. What to gather

**Gather against the four outputs in §1, not by document type.** The instinct is to collect
everything about your industry; that produces volume without ever finishing, because a subject has
no end.

### 3.1 For vocabulary and reference (items 1–2)

- **The governing documents** — the standard contract, the regulation, the code your trade actually
  cites in disputes
- **The specifications** — grades, classes, tolerances, the dimensions people negotiate over
- **The qualification framework** — certifications, accreditations, licences, and *what each one
  actually attests to*
- **Role definitions** — who the intermediaries are, and what each one does that the principals
  cannot

### 3.2 For benchmarks and templates (item 4)

- **Published rate or price references**, however rough — and note who publishes them and how stale
  they get
- **Model contract clauses**, disclosure agreements, standard terms
- **The units and conventions** your market quotes in

### 3.3 The single most useful thing you can write down

**Where deals in your market die.** Not the happy path — the refusals.

> Sit down and list the last ten times a plausible deal did not happen for a *qualification* reason
> rather than a price reason. For each: what was the stated requirement, and what was the buyer
> actually worried about?

That list is worth more than any document you will download, it exists nowhere else, and it is the
direct input to §4. **Nobody but you can produce it.** The charter interview (§6.3) asks you for
these cases first, one at a time, before anything else.

### 3.4 A second list: where agreed deals die anyway

Some deals fail after both sides have agreed on fit and price. Neither will commit, because
something outside the deal may move before it is carried out: an exchange rate, a freight rate, a
tariff, a rule.

> List the times that happened. For each: what moved, or might have; who would have borne it; and
> how people in your trade usually handle it.

Each risk on that list becomes a **protection page** in the wiki
([the form](protection-page-form.md)): who carries the risk by custom, the
usual protections and where each stops working, the figure the trade accepts as a reference, and
the sizes that are customary. You confirm the custom; documents often get it wrong. The page states
what is customary and never tells two parties what they should agree. Many markets have no such
list, and then they need no such pages.

---

## 4. Alternative routes — the part that needs a method

Work **from your requirements**, not from your subject. This makes the job finite: you are done when
every hard requirement carries a route or an explicit "none found."

### Step 1 — For each hard requirement, write three lines

| Line | Example |
|---|---|
| **The requirement as stated** | "Supplier must be NADCAP accredited" |
| **What the buyer actually needs** | Assurance that a critical process is controlled |
| **Why the stated version is broader** | Accreditation is per-process; this part may not touch that process at all |

**The third line is where routes come from.** If lines 1 and 2 are identical, the requirement is
honestly hard and you record that. Most are not identical.

### Step 2 — Look in these ten places

Roughly ordered by authority. The first is the highest-yield and costs nothing.

| # | Where | What to look for |
|---|---|---|
| 1 | **The standard's own hedges** | Search the text you already have for *"unless", "except where", "or equivalent", "alternative methods", "in lieu of", "reduced … where"*. Documents contain their own flexibility |
| 2 | **Guidance from the issuing body** | The genre names are stable: *guidance document, advisory circular, technical bulletin, acceptable means of compliance, interpretation, clarification, FAQ* |
| 3 | **Exemptions and general permits** | Where there is a permit there is usually a class exemption: *general permit, de minimis, threshold, exempt category* |
| 4 | **Equivalence and mutual recognition** | Reciprocal recognition between accreditation bodies; harmonised-standard equivalence |
| 5 | **Subcontracting provisions** | Most quality standards let a special process go to an approved supplier. **This is the most common route of all** — and it turns a blocked match into a three-party deal |
| 6 | **Customer-directed approval** | A major buyer approving a source directly instead of requiring third-party accreditation |
| 7 | **Transition and grandfathering** | New editions carry transition windows and legacy acceptance |
| 8 | **Committee and working-group material** | Highest insight, hardest access — often members-only |
| 9 | **Practitioner accounts** | Trade press, conference talks, forums. **A lead, never proof** — see below |
| 10 | **Regulator discretion** | Published enforcement policy, compliance-promotion material |

**Sources 1–7 can establish a route. Sources 8–10 can only point you at one.**

### Step 3 — The non-regulatory half, which is half the value

**Many blocked matches have nothing to do with compliance.** A buyer asks for a machine type,
a certification, or a capacity class as shorthand for a job. Something else does the job.

Your industry's version of *"they asked for a 5-axis mill but a mill-turn does this part"* is
usually obvious to you and invisible to the software. **Write those down.** They are cheaper to find
than regulatory routes and just as valuable.

### Step 4 — Record six things per route, always

| Field | Rule |
|---|---|
| **Granting authority** | Which body, which document, which clause, which edition |
| **Citation** | Something a reader can retrieve |
| **What it confers** | Full equivalence, partial, or conditional — say what it does *not* cover |
| **What is still required** | The facilitator, the evidence, the time, the cost |
| **Confidence** | `confirmed` or `unconfirmed`, and how you confirmed it |
| **Edition** | **Routes expire by edition, not by date.** Note which revision you checked |

> ### ⚠️ The two rules that matter most, and why
>
> **1. Record that a route *exists*. Never record that someone *qualifies* for it.**
> Eligibility is specific to a deal and is decided with the parties involved. The wiki says the door
> exists; it never says a given participant may walk through it. Crossing that line turns a
> knowledge platform into unlicensed professional advice.
>
> **2. Never invent a route.** If you cannot name the authority, it is not a route — it is a
> hypothesis, and it gets recorded as `unconfirmed` or not at all.
>
> **Why this is stricter than it feels like it should be:** the people who need a route are the
> people who did not know it existed, so they cannot check your work. The usual safety net — a
> knowledgeable reader spotting the error — is absent by construction. A wrong route costs a
> participant their compliance position, and the cost lands on them.

---

## 5. The legal line you must not cross

**Most standards are copyrighted, and many are paywalled.** You may hold a licence to *read* one;
you almost certainly do not hold one to *redistribute* it, and putting its text in a wiki that feeds
a marketplace is redistribution.

**The rule: cite the clause, ingest the public explanation.**

| Do | Don't |
|---|---|
| Record the clause reference and what it establishes, in your own words | Paste the standard's text |
| Ingest the issuing body's free landing page, FAQ or guidance | Ingest a purchased PDF |
| Ingest a practitioner's public explanation | Ingest a members-only document |

The curation tooling helps you here: pages are summarised, never copied, **by design** — the ingest
workflow tells the agent to *"summarize and quote sparingly; **never paste raw article, transcript
or licensed standard text** — cite a paywalled standard and ingest the body's public explanation of
it."* That rule is a licensing safeguard, not a style preference. **Do not override it.**

Trade-press articles: same treatment. Summarise, cite, link.

What your wiki does with a public document that carries a proprietary or confidentiality notice
is a decision for your charter (recipe, stage 2, question 6), not a default.

---

## 6. Building it — the tooling

> **Rewritten 2026-11-29** against the wiki engine plugin and CommonContext `81826cb`, ClientSynth
> `38d0d54` and Cosolvent `b5d1c79`. The wiki half (§§6.1 to 6.6) is in use in two wikis. The
> hand-off to the marketplace engines (§§6.7 and 6.8) is partly built, and each step says what is
> missing.

### 6.1 The shape

```
  your documents       the wiki engine            the wiki           what the engines read
  (PDFs, pages,   →    charter, scan,       →    wiki/pages/    →   ├─ reference chunks    → Cosolvent
   your own notes)     ingest, lint               + index.md         ├─ generation contract → ClientSynth  (not yet connected)
                       (agent, with your                             └─ domain schema       → marketplace.yaml
                        approval)
```

**You curate the wiki. Everything downstream is generated from it** — so a mistake is corrected by
fixing the page and re-running, never by editing generated files.

The order of the steps, and how long each took in the wikis built so far, is the
[build recipe](wiki-to-twin-recipe.md), stages 0 to 6. This section is the tooling for them.

### 6.2 Stand up the wiki

A wiki is a git repository with `wiki.config.yaml` at its root and its pages under `wiki/pages/`,
one folder per page type, beside `wiki/index.md` and `wiki/log.md`. **Page types are set per wiki**
in `wiki.config.yaml`: the folders, each type's required fields and allowed values, the house rules
the agent follows when it writes, and the commit mode. Nothing about your market is built into the
engine. The recipe's stage 1 has the layout and a starting configuration.

The ingest, lint and query skills act on the wiki you are standing in. Each announces the wiki it
found before it does anything, and stops if it finds no `wiki.config.yaml`.

### 6.3 The charter and the research (stages 0 and 4)

```
/deeperpoint-wiki:charter      # interviews you; writes CHARTER.md and RULINGS.md
/deeperpoint-wiki:scan         # one research topic in, one intake note out, every quotation re-checked
```

**The charter** comes first: one page saying what the wiki is for, written before any page of the
wiki. The skill drafts what it can from what already exists. It then asks you one question at a
time, starting with deals that should have happened and did not (§3.3), and reads each answer back
before recording it as a dated ruling in your words. Both skills are drafts under trial.

**A scan** is one topic you have approved. A research agent reads public sources and writes an
intake note: what it read and how deeply, exact quotations, evidence against as well as for, what
it did not find, and a proposed ingest plan. A second agent fetches every source again and confirms
each quotation word for word. Nothing reaches a page until you approve the plan.

### 6.4 Convert your own documents (optional)

Public sources come in through scans and ingest. For documents you hold yourself, CommonContext
converts them to Markdown first:

```bash
cd CommonContext
.venv/bin/python convert_pdf.py                     # everything pending in inputs/
.venv/bin/python convert_pdf.py inputs/file.pdf     # one file
.venv/bin/python convert_url.py https://example.org/guidance
.venv/bin/python convert_tabular.py inputs/rates.csv
```

The converted files land in `CommonContext/outputs/`. Ingest them from there.

### 6.5 Ingest — the step where your judgment goes in

With your agent, in the wiki repository:

```
/deeperpoint-wiki:ingest https://www.example.org/standards/guidance
/deeperpoint-wiki:ingest ../CommonContext/outputs/as9100_guidance.md
/deeperpoint-wiki:ingest intake/2026-11-28-certification-costs.md      # a scan's intake note
```

The agent classifies the item by your wiki's own rules, plans which pages to create or update, and
**shows you the plan and waits for approval before writing anything.** Read the plan. This is the
review step, and it is where your expertise enters the system.

The two page types every wiki so far has, and the distinction matters:

- **Source pages** — reference documents: standards, regulations, specifications, guides
- **Story pages** — narrative: a case study, a trade article, an account of how someone solved a
  problem. **This is where practitioner precedent belongs**, and where your routes will often
  originate as leads. A story carries labels that say whether it happened, where it came from and
  who is named (the recipe's story form), so an invented one is never mistaken for a case

It then updates the related pages with citations pointing at the exact lines it drew from, records
contradictions rather than silently overwriting, and appends to the change log.

> **The index summary rule.** Every page gets a one-line summary in `index.md` describing **what the
> page knows** — not where it came from. *"Guarding, emergency stops, lockout procedures and
> entanglement rules for industrial establishments"* is useful; *"provenance target for safety
> regulations"* is not. The AI reads these summaries to decide which pages to open, so a lazy
> summary makes a good page invisible. **This is the single highest-leverage thing you can get
> right.**

### 6.6 Check it, and ask it

```
/deeperpoint-wiki:lint
/deeperpoint-wiki:query What does a first article inspection cost a small shop?
```

**Lint** runs the validator first: broken cross-references, malformed frontmatter, filenames that
are not `lower_snake_case`, and the required fields and allowed values your `wiki.config.yaml` sets
for each type. It fixes those and re-runs until they pass. It then reads a random batch of pages
for contradictions, duplicate pages, missing links and orphans, shows you what it found, and waits
for your approval before editing. **Run it periodically, not once** — contradictions appear as the
wiki grows, and finding them is the whole point of keeping knowledge in one place.

The validator on its own is `scripts/validate_wiki.py` in the plugin
(`plugins/deeperpoint-wiki/scripts/` in the MarketForge repository). Run it with `--root` set to
the wiki repository's root, never its `wiki/` folder.

**Query** answers a question from the wiki with a citation for each claim, flags gaps and
contradictions, and can file the answer back as a page.

### 6.7 Hand the wiki to the engines — partly built

The marketplace engines take wiki input since 2026-11-24, but not yet from a wiki built with the
plugin, and not yet all the way to a running market. The recipe's stage 8 is not written; the twins
built so far wrote their schemas by hand, and the second built its reference library with its own
script. Three things are derived from your wiki:

**The reference library** — what the marketplace may cite when it answers a participant.

```bash
cd CommonContext
.venv/bin/python build_from_inputs.py --vertical <your-slug>
```

This converts everything in `inputs/`, proposes a domain schema to `schemas/generated_schema.yaml`,
and embeds the documents to `generated_refs.jsonl`. Each chunk taken from a wiki page carries the
page's labels. The marketplace's public question-and-answer route leaves out what is labelled invented
or generation-only; its other paths, including match stories and deal briefs, do not yet.

| Flag | Use |
|---|---|
| `--vertical SLUG` | Name your market explicitly |
| `--skip-knowledge` | Schema only — faster while iterating |
| `--keep-outputs` | Don't wipe previous conversions |
| `--model NAME` | Choose the model |
| `--schema-from-wiki` | Propose the schema from wiki pages rather than raw documents |
| `--skip-wiki` | Skip CommonContext's own wiki step |
| `--no-cache` | Recompute tagging and embedding at full price (normally only changed text is paid for) |

> **Keep `inputs/` scoped to one market.** The schema is synthesised from *whatever is in there*.
> Documents about an adjacent business will quietly widen your market's definition.

> **⚠️ To make it actionable for your wiki:** `build_from_inputs.py` reads wiki pages only from
> CommonContext's own `wiki/` folder, where its own ingest step writes them. It cannot yet read a
> wiki built with the plugin. That needs an option to embed a pinned copy of your wiki as it is.
> Your story labels also need mapping onto the engines' labels, or an invented story would be filed
> as citable (common metadata guide, §3.4).

**The generation contract** — what the synthetic population may contain.

```bash
.venv/bin/python wiki_compile.py --wiki <your wiki's pages> --vertical <your-slug>
```

This compiles pages of four types (vocabulary, rule, exemplar, axis) into
`outputs/generation_contract.json`. It can read a wiki in another repository, and it fails loudly
on a rule the population generator cannot apply.

> **⚠️ To make it actionable:** no wiki has pages of these four types yet, and the plugin does not
> define them. ClientSynth can read the contract but no run uses it. The full list is in
> [`commoncontext-to-clientsynth.md`](../integration-contracts/commoncontext-to-clientsynth.md),
> "To make it actionable".

**The domain schema** — the fields participants fill in. `build_from_inputs.py` proposes one
(above); a person edits it and owns it from then on. Cosolvent turns it into `marketplace.yaml`
(§6.8).

### 6.8 Load it (when you have a marketplace running)

Cosolvent stands a twin up in one command:

```bash
cd Cosolvent/backend
python -m cli provision-twin --domain-schema ../../CommonContext/schemas/generated_schema.yaml \
    --config ../marketplace.yaml \
    --references ../../CommonContext/generated_refs.jsonl \
    --population population-signed.json
```

It runs six stages in order: preflight, configure (`marketplace.yaml` from the schema), knowledge
(the reference library), contract (the profile schemas a generator conforms to), population and
precompute. `--dry-run` prints the plan; `--skip` and `--only` choose stages. To reload the
reference library alone:

```bash
python -m cli load-references ../../CommonContext/generated_refs.jsonl --vertical <your-slug>
```

Reloading is an update: only chunks whose text changed are rewritten.

⚠️ **Point the command at the right database.** It reads `.env` from the folder you run it in
(`backend/`), not the repository root, and defaults to port 5432. The Docker stack publishes
Postgres on 15432. If you have any local Postgres, the command will connect to the wrong server and
report `database "cosolvent" does not exist` — which looks like a missing database and is actually
a wrong port. Set `POSTGRES_DSN` explicitly:

```bash
POSTGRES_DSN='postgresql+asyncpg://postgres:postgres@localhost:15432/cosolvent' \
  python -m cli load-references ...
```

The operator's reference for all of this is `Cosolvent/docs/operations-runbook.md`.

---

## 7. When things go wrong

| Symptom | Cause |
|---|---|
| The skill stops with "not inside a wiki" | No `wiki.config.yaml` between where you are and the repository root. Change into the wiki's folder |
| The validator reports broken links | A page references one that was renamed or never created. Fix the link or create the page; the validator lists both ends |
| Filename rejected | Slugs must be `lower_snake_case` — no capitals, spaces or hyphens |
| A page fails on a missing field or a value not allowed | Your `wiki.config.yaml` requires it for that page type. Add it, or change the configuration if the rule is wrong |
| Embedding step silently skipped | No API key found. Checked in the environment, `CommonContext/.env`, and `../Cosolvent/.env` |
| `database "cosolvent" does not exist` | Wrong port. See §6.8 |
| Schema contains terms from a different business | Something unrelated is in `inputs/`. Scope it and re-run |
| The AI answers from the wrong page | An index summary describes provenance instead of content. Rewrite it to say what the page knows |
| An answer never cites a page you know is there | The page is labelled, or read, as invented or as generation material, and the public question-and-answer route leaves those out. Check its labels |
| `wiki_compile.py` fails on a rule page | Its rule type is not one the population generator applies. Use `dependency`, `exclusion`, `conditional_enum` or `range_constraint` |
| Two pages disagree | Expected as the wiki grows. Lint finds them; ingest records them rather than overwriting. **A recorded contradiction is a finding, not a defect** |
| A route you recorded turns out wrong | Mark it `refuted` and leave the record. A refuted route is useful knowledge; a deleted one gets rediscovered |

---

## 8. Knowing when you are done

**You are never "done" — but you can be ready**, and the four measures from §1 tell you where you
stand. Track them explicitly; each is a fraction you can compute:

| Measure | Ready looks like |
|---|---|
| **Vocabulary backing** — marketplace values traceable to a wiki page | A clear majority. The remainder consciously accepted, not overlooked |
| **Reference coverage** — real participant questions answerable with a citation | Test it with actual questions from your market |
| **Route coverage** — hard requirements carrying a route or a recorded "none" | **Every one examined.** This is the measure people skip |
| **Benchmarks present** — a participant learns something they did not know | At least one thing on screen that is genuinely useful |

> **Partial is fine, if it is honest.** A wiki that covers 70% of its vocabulary and *says so* is
> more useful than one claiming completeness it has not got — because the gaps are visible and can
> be worked. Every claim carries its provenance for exactly this reason. **Record what you do not
> know.** It is the difference between a market that can improve and one that is quietly wrong.

---

## 9. What only you can do

Most of this guide is mechanical. Five things are not, and no tooling substitutes for them:

1. **Deciding what your market actually needs to know** — the scope
2. **The list of where deals die** (§3.3) — it exists nowhere else
3. **Judging whether a route is real** — and saying `unconfirmed` when you are not sure
4. **Catching plausible nonsense** — an AI-assembled page can be fluent, well-cited and wrong in a
   way only a practitioner notices. **The approval step in ingest is where you catch it. Do not
   approve plans you have not read**
5. **Knowing what your industry does not write down** — the working knowledge that never made it
   into a document. That is the most valuable thing you own, and the only route into the system is
   for you to write it

---

## 10. How this guide earns its claims

*This section is for the team building the twins, not for the sponsor using the guide. It is here
rather than in a planning document because the observation has to happen while the work does.*

**The three twins are learning exercises for this document.** That is a deliberate inversion: the
usual order is to build the thing and then document it, which produces a guide that is accurate
about what was done and silent about what was hard. Building *in order to write* produces the
opposite, and only if the failures are recorded as they happen.

### The discipline, which costs nothing extra

While building each twin, keep a running note of every point where this guide would have failed a
stranger:

| Record | Because |
|---|---|
| **A step that was ambiguous** | Ambiguity is invisible to the author and fatal to a self-serve reader |
| **A step that was silently skipped** because the team already knew something | This is the **largest** category, and the hardest to see from inside |
| **A judgment made with no rule to point at** | Either a missing rule, or an admission it is irreducibly expert |
| **Time actually spent per stage** | §2 claims "weeks of expert attention." The [build estimate](../reference/twin-build-estimate.md) now gives ranges per stage from the wikis built so far; actual hours are not yet recorded |
| **Anything the tooling could not do** | Separates a documentation gap from a product gap |

This mirrors the instrumentation already required of twin #2 — *record per file whether a thing was
policy or mechanism; this is the rule-of-two evidence and costs nothing extra.* Same move, applied
to the method rather than the code.

### What each twin is expected to contribute

| Twin | Contributes | Because |
|---|---|---|
| **#1 · Mfg Capacity** | The **baseline method**, and the first honest measure of route coverage | Built. When this guide was written its wiki had vocabulary and reference and **no routes at all** — §4 was an untested hypothesis. It now pins the manufacturing wiki, built by the recipe; route records still have no home in the engines (roadmap S0-11) |
| **#2 · Trades job matching** | **What generalises.** Whatever both twins independently needed is method; whatever they did differently was this domain's policy wearing method's clothes | Built from 2026-10-26, in a domain unlike the first, and without CommonContext or ClientSynth. Its instrumentation log records what it changed. **This guide has not yet been revised against it** |
| **#3 · a third domain** | **Whether the guide works.** Built by someone following the recipe rather than the original | The only way to find out if the method is real |

### The passing grade

Borrowed directly from the toolchain extraction's validation gate, which asks the same question of
code that this asks of prose:

> **The guide passes when someone builds a working wiki from it without asking us a question we did
> not anticipate.**

Not "without asking questions" — questions are fine, and an anticipated question means the guide
should answer it and can be fixed. **An unanticipated one means the method has a hole**, and until
twin #3 that outcome is expected rather than disappointing.

### Revision cadence

Revise **after each twin**, not continuously — a guide edited mid-build reflects the last thing that
went wrong rather than the shape of the whole. Each revision should be able to state plainly what
the previous version got wrong, so the document accumulates evidence rather than merely changing.

---

## 11. The version of this guide that interviews you — taken up in part

> **Ruling, 2026-09-06:** *Whether this guide could be executed by AI agents that ask
> questions, probe for answers and build the wiki structure. **Not being built now** — recorded so it
> stays a live option rather than one lost by accident.*

> **Since then (2026-11-26 to 29):** part of it was built, as the wiki engine's **charter skill**
> (§6.3). It was tried on the manufacturing wiki over two sittings and is published as a draft
> under trial. It interviews the sponsor one question at a time. It starts from cases (a deal that
> should have happened and did not), reads each answer back, and records it as a dated ruling in
> the sponsor's own words. Its questions are enumerated in a question bank beside the skill. It
> covers the charter and §3.3. It does not yet walk §4 Step 1 requirement by requirement. The rest
> of this section is kept as the reasoning behind it, with notes where the built skill departs from
> it.

### It is not "automate the guide", and the distinction decides its value

Automating the **document** half would be low value: ingest already does it. The target worth
aiming at is the half documents cannot reach — **§9 items 2 and 5**: *where deals die*, and *what your
industry never wrote down.* Those exist only in a practitioner's head, and this guide's current
mechanism for extracting them is **"sit down and write it"** — which is the weakest instruction in the
whole document, and asks for the highest-value output with the least scaffolding.

**So an elicitation agent aims squarely at the acknowledged weak point, not at the part already
automated.** That is the strongest argument for it, and the reason to keep the option open.

### Most of the pieces already exist

| Piece | Already there |
|---|---|
| A structured intake questionnaire | [`thin-market-demo-playbook.md`](../specs/thin-market-demo-playbook.md) §3 — 12 questions, and already how a new market starts |
| A dialogue turn, not a batch job | Ingest already plans, shows, and **waits for approval** |
| Semantic audit over the corpus | Lint already finds contradictions and term drift |
| **A model of what is still missing** | §1's four measures. Adaptive probing needs to know what to ask next, and that is exactly what a completeness model provides |

The gap was not capability. It was that nothing **conducted** the questionnaire — it was filled in
by someone who already knew the answers mattered. The charter skill now conducts the charter's
questions.

### ⚠️ The risk that is specific to elicitation, and it is worse than hallucination

> An agent probing an expert will generate plausible follow-ups. Ask *"does your industry also use
> X?"* where **X is invented but reasonable**, and a busy expert may answer *"yes, roughly"* — and now
> fiction is in the corpus **carrying that expert's authority.**
>
> **This is worse than a hallucinated document**, because the provenance would read *human-confirmed*
> and the usual defence — a practitioner reviewing the output — has already been spent.

Two mitigations to design in from the start, not to retrofit:

- **Open questions, never leading ones.** *"What qualifications do buyers ask for?"* — not *"do buyers
  require ISO 9001?"* The second is a confabulation vector wearing a helpful face.
- **Elicited claims carry their own provenance class** — `practitioner_elicited`, attributed to a
  person and a date, `unconfirmed` by default. This is legitimate knowledge and the demo tier already
  admits it (§4, `practitioner_knowledge`), but it must be **marked, never laundered** into looking
  like a cited fact.

**How the charter skill departs from these.** It does offer guesses: drafted proposals, each marked
as a proposal, for the sponsor to strike, correct or add to. It guards in a different way. A guess
becomes a ruling only when the sponsor confirms it in their own words, never because they did not
object. A conclusion the skill draws from a case is read back and confirmed a second time. Rulings
are kept in a rulings log, dated, with their status (ruled, default accepted, open, gap, referred),
rather than as a provenance class on wiki pages. Whether that guard is enough is a question for the
skill's trial.

### ⚠️ In some domains this is human-participant research

Interviewing knowledge holders is not a technical act. For a domain under community data
governance, an elicitation agent is research involving human participants, with consent, attribution and ethics-review implications that have
nothing to do with software. **Flag it at design time, not at deployment.**

### What would foreclose the option — and the cheap ways to keep it open

**Options are usually lost by accident.** Four decisions would close this one, and all four are
avoidable at no cost today:

| A decision that would close it | Why | Keep it open by |
|---|---|---|
| Modelling provenance as *"which document did this come from"* | Elicited knowledge has nowhere to sit. Frontmatter's `sources:` is document-shaped today | Treating `sources:` as **one kind of authority among several**. Never *require* a document |
| Computing completeness only from documents | Elicited knowledge would count as a permanent gap, so the agent's own output would score as failure | Defining "backed" as **has admissible provenance of any kind** |
| Writing this guide's questions only as prose | Nothing is addressable, so nothing can execute it | **Enumerating the questions.** Done for the charter, in the charter skill's question bank; not yet for §4 Step 1 |
| Letting the descriptor and this guide drift apart | Two question sets, neither executable | Converging them at each revision |

**The third was the one to act on.** §3.3's question is now the charter skill's first. §4 Step 1
is still exhortation: it belongs in the next revision under §10, as a numbered set of questions to
ask of each hard requirement, so that the same skill, or a second sitting of it, can walk them.

### When to revisit

The 2026-09-06 ruling said after twin #3, when the question set had stopped moving. The charter
skill was built earlier than that, on the manufacturing wiki. Its question bank will move as it is
tried in other markets, and the skill records where it fails for that reason.

The option is worth most in exactly the case adoption depends on: **a sponsor who is remote,
time-poor, and cannot be sat down in a room.** That is the same constraint the self-serve posture
already assumes, which is why this is a natural extension rather than a new direction.

---

## See also

- [`wiki-to-twin-recipe.md`](wiki-to-twin-recipe.md) — the build recipe: the stages in order, with what each produced in the wikis built so far
- [`knowledge-organization-manual.md`](knowledge-organization-manual.md) — where each kind of knowledge lives (the domain wiki, a market wiki, profiles, deals), and the labels that travel with it
- [`common-metadata-guide.md`](common-metadata-guide.md) — keeping your vocabulary identical across the three engines
- [`../integration-contracts/commoncontext-to-clientsynth.md`](../integration-contracts/commoncontext-to-clientsynth.md) — how wiki pages become what the synthetic population may contain, and what is still to build
- [The wiki engine's README](../../plugins/deeperpoint-wiki/README.md) — the plugin: install, skills, configuration
- [`../process/alternative-route-acquisition.md`](../process/alternative-route-acquisition.md) — the fuller method behind §4, written for the platform side
- [`../specs/evidence-relevance-tiers.md`](../specs/evidence-relevance-tiers.md) — how the platform grades evidence, and why trade press is quarantined from authoritative reference
- The Mode 1 and Mode 2 admin manuals — standing up the marketplace once the wiki exists. Not yet published; they will follow once corrected
- [`../reference/deployment-requirements.md`](../reference/deployment-requirements.md) — what a host needs
- `Cosolvent/docs/operations-runbook.md` — provisioning, loading and verifying a running instance
- [`HOW-TO-USE.md`](https://github.com/DeeperPoint/CommonContext/blob/main/HOW-TO-USE.md) in `DeeperPoint/CommonContext` — CommonContext's tool reference. Its text dates from June 2026, before the wiki compiler and the page labels; §6.7 here is more current
- [`recipe.md`](https://github.com/DeeperPoint/CommonContext/blob/main/recipe.md) in `DeeperPoint/CommonContext` — the earlier grain-specific draft this supersedes for sponsor-facing use
