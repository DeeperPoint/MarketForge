---
title: Sponsor Guide — Building the Wiki That Powers Your Market
status: draft
category: manuals
owner: Mustafa Uzumeri
updated: '2026-11-17'
summary: A guide for a market sponsor building the domain wiki their marketplace runs on — what to gather, how to curate it, the tooling, and how to know when it is done. v0, generalised from one twin; revised after each of the three.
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
> different domains, deliberately as **learning exercises for this document**. Each build records
> where the method below was wrong, ambiguous, or silent, and the guide is revised against that
> record. §10 says how, and what its passing grade is.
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
| Who can build it | **A developer who knows nothing about your industry** | **Only someone who knows your industry** |
| Reused across markets? | Yes — it is inherited, already built | **Never.** Yours alone |
| How long | Days, mostly styling and copy | **Weeks of expert attention** |

**The screens already exist.** They are inherited from the framework and configured, not written.
Sponsors routinely assume this is the expensive part and that the wiki is *"just uploading our
documents."* Both are backwards, and a project that plans on that basis fails in a specific,
recognisable way: a beautiful marketplace that matches nobody correctly, because it does not know
what your industry means by the words in its own forms.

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
| **[CommonContext](https://github.com/DeeperPoint/CommonContext)** | Open source (MIT). This is the curation engine |
| **An OpenRouter API key** | [openrouter.ai](https://openrouter.ai). One key does everything, including embeddings. Budget tens of dollars, not thousands |
| **An LLM coding agent** — Claude Code or equivalent | ⚠️ **A real dependency, not a convenience.** The curation workflows (`/wiki-ingest`, `/wiki-lint`) are *agent instructions*, not scripts. Without an agent that can read files and edit them, you are curating by hand |
| Docker (later, optional) | Only when you load the result into a running marketplace |

```bash
git clone https://github.com/DeeperPoint/CommonContext.git
cd CommonContext
python3 -m venv .venv
./.venv/bin/pip install pymupdf4llm markdownify beautifulsoup4 openpyxl \
    openai tenacity pyyaml httpx python-dotenv
printf 'OPENROUTER_API_KEY=sk-or-...\n' > .env
```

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
direct input to §4. **Nobody but you can produce it.**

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

The curation tooling helps you here: story pages are summarised, never copied, **by design** — the
workflow instructs the agent to write a summary and takeaways and to *"never copy-paste raw article
text."* That rule is a licensing safeguard, not a style preference. **Do not override it.**

Trade-press articles: same treatment. Summarise, cite, link.

---

## 6. Building it — the tooling

> ### ⚠️ This section is behind the tooling (noted 2026-11-17)
>
> The commands and folder names below were written before the wiki engine was packaged as one
> plugin. The shape of the work is unchanged: convert, ingest with your approval, check, derive.
> The command names have changed (the engine's skills are `/deeperpoint-wiki:ingest`, `:lint` and
> `:query`), and page types are now set per wiki in `wiki.config.yaml`, not fixed at four. For the
> current first steps, follow [`wiki-to-twin-recipe.md`](wiki-to-twin-recipe.md) stages 1 to 4.
> This section will be rewritten against the engine at the guide's next revision.

### 6.1 The shape

```
  your documents          curation              the wiki             derivation
  (PDFs, pages,     →   /wiki-ingest      →   wiki/pages/     →   ├─ vocabulary → schema
   your own notes)       (agent, with           + index.md         └─ chunks → reference library
                          your approval)
```

**You curate `inputs/`. Everything downstream is generated from it** — so a mistake is corrected by
fixing the source and re-running, never by editing generated files.

### 6.2 Convert your documents

```bash
cd CommonContext
.venv/bin/python convert_pdf.py                     # everything pending in inputs/
.venv/bin/python convert_pdf.py inputs/file.pdf     # one file
.venv/bin/python convert_url.py https://example.org/guidance
.venv/bin/python convert_tabular.py inputs/rates.csv
```

### 6.3 Ingest into the wiki — the step where your judgment goes in

With your LLM agent, in the wiki repository:

```
/wiki-ingest outputs/as9100_guidance.md
/wiki-ingest https://www.example.org/standards/guidance
```

The agent classifies the document, plans which pages to create or update, and **shows you the plan
and waits for approval before writing anything.** Read the plan. This is the review step, and it is
where your expertise enters the system.

It produces two kinds of page, and the distinction matters:

- **Source pages** — reference documents: standards, regulations, specifications, guides
- **Story pages** — narrative: a case study, a trade article, an account of how someone solved a
  problem. **This is where practitioner precedent belongs**, and where your routes will often
  originate as leads

It then updates concept and entity pages with inline citations pointing at the exact lines it drew
from, flags contradictions rather than silently overwriting, and appends to the change log.

> **The index summary rule.** Every page gets a one-line summary in `index.md` describing **what the
> page knows** — not where it came from. *"Guarding, emergency stops, lockout procedures and
> entanglement rules for industrial establishments"* is useful; *"provenance target for safety
> regulations"* is not. The AI reads these summaries to decide which pages to open, so a lazy
> summary makes a good page invisible. **This is the single highest-leverage thing you can get
> right.**

### 6.4 Check it

```bash
python scripts/validate_wiki.py
```

Catches broken cross-references, malformed frontmatter, and filenames that are not
`lower_snake_case`. Pages must sit in `concepts`, `entities`, `sources` or `stories`, and every page
needs a `title` and a `type`.

Then the judgment-level check with your agent:

```
/wiki-lint
```

which looks for contradictions, redundancy and drifting terminology across the wiki. **Run it
periodically, not once** — contradictions appear as the wiki grows, and finding them is the whole
point of keeping knowledge in one place.

### 6.5 Derive the market configuration

```bash
cd CommonContext
.venv/bin/python build_from_inputs.py
```

Converts everything in `inputs/`, synthesises a domain schema to
`schemas/generated_schema.yaml`, and embeds the documents to `generated_refs.jsonl`.

| Flag | Use |
|---|---|
| `--vertical SLUG` | Name your market explicitly |
| `--skip-knowledge` | Schema only — faster while iterating |
| `--keep-outputs` | Don't wipe previous conversions |
| `--model NAME` | Choose the model |

> **Keep `inputs/` scoped to one market.** The schema is synthesised from *whatever is in there*.
> Documents about an adjacent business will quietly widen your market's definition.

### 6.6 Load it (when you have a marketplace running)

```bash
cd Cosolvent/backend
POSTGRES_DSN='postgresql+asyncpg://postgres:postgres@localhost:15432/cosolvent' \
  .venv/bin/python -m cli load-references \
  ../../CommonContext/generated_refs.jsonl --vertical <your-slug>
```

⚠️ **Pass `POSTGRES_DSN` explicitly.** The CLI does not read the project `.env` and defaults to port
5432, while the Docker stack publishes 15432. If you have any local Postgres, it will connect to the
wrong server and report `database "cosolvent" does not exist` — which looks like a missing database
and is actually a wrong port.

---

## 7. When things go wrong

| Symptom | Cause |
|---|---|
| `validate_wiki.py` reports broken links | A page references one that was renamed or never created. Fix the link or create the page; the validator lists both ends |
| Filename rejected | Slugs must be `lower_snake_case` — no capitals, spaces or hyphens |
| Embedding step silently skipped | No API key found. Checked in the environment, `CommonContext/.env`, and `../Cosolvent/.env` |
| `database "cosolvent" does not exist` | Wrong port. See §6.6 |
| Schema contains terms from a different business | Something unrelated is in `inputs/`. Scope it and re-run |
| The AI answers from the wrong page | An index summary describes provenance instead of content. Rewrite it to say what the page knows |
| Two pages disagree | Expected as the wiki grows. `/wiki-lint` finds them; the ingestion workflow flags them rather than overwriting. **A recorded contradiction is a finding, not a defect** |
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
   way only a practitioner notices. **The approval step in `/wiki-ingest` is where you catch it.
   Do not approve plans you have not read**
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
| **Time actually spent per phase** | §2 claims "weeks of expert attention." One data point exists; three would make it a number |
| **Anything the tooling could not do** | Separates a documentation gap from a product gap |

This mirrors the instrumentation already required of twin #2 — *record per file whether a thing was
policy or mechanism; this is the rule-of-two evidence and costs nothing extra.* Same move, applied
to the method rather than the code.

### What each twin is expected to contribute

| Twin | Contributes | Because |
|---|---|---|
| **#1 · Mfg Capacity** | The **baseline method**, and the first honest measure of route coverage | Already built. Its wiki has vocabulary and reference and **no routes at all** — §4 is currently an untested hypothesis |
| **#2 · a second, unrelated domain** | **What generalises.** Whatever both twins independently needed is method; whatever they did differently was this domain's policy wearing method's clothes | The rule of two. A second domain is the first real test |
| **#3 · a third domain** | **Whether the guide works.** Built by someone following the extraction rather than the original | The only way to find out if the method is real |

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

## 11. Deferred option — the version of this guide that interviews you

> **Ruling, 2026-09-06:** *Whether this guide could be executed by AI agents that ask
> questions, probe for answers and build the wiki structure. **Not being built now** — recorded so it
> stays a live option rather than one lost by accident.*

### It is not "automate the guide", and the distinction decides its value

Automating the **document** half would be low value: `/wiki-ingest` already does it. The target worth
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
| A dialogue turn, not a batch job | `/wiki-ingest` already plans, shows, and **waits for approval** |
| Semantic audit over the corpus | `/wiki-lint` already finds contradictions and term drift |
| **A model of what is still missing** | §1's four measures. Adaptive probing needs to know what to ask next, and that is exactly what a completeness model provides |

The gap is not capability. It is that nothing currently **conducts** the questionnaire — it is filled
in by someone who already knows the answers matter.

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
| Writing this guide's questions only as prose | Nothing is addressable, so nothing can execute it | **Enumerating the questions.** Costs nothing, and a numbered question set is better for a human reader too |
| Letting the descriptor and this guide drift apart | Two question sets, neither executable | Converging them at each revision |

**The third is the one to act on**, and it belongs in the next revision under §10: turn §3.3 and §4
Step 1 from exhortation into an explicit, numbered question set. That improves the guide for its
current human audience *and* leaves it executable later — which is the definition of a free option.

### When to revisit

**After twin #3**, when this guide has been revised twice and the question set has stopped moving.
Building an interviewer against a questionnaire that is still changing means building it twice.

The option is worth most in exactly the case adoption depends on: **a sponsor who is remote,
time-poor, and cannot be sat down in a room.** That is the same constraint the self-serve posture
already assumes, which is why this is a natural extension rather than a new direction.

---

## See also

- [`../process/alternative-route-acquisition.md`](../process/alternative-route-acquisition.md) — the fuller method behind §4, written for the platform side
- [`../specs/evidence-relevance-tiers.md`](../specs/evidence-relevance-tiers.md) — how the platform grades evidence, and why trade press is quarantined from authoritative reference
- The Mode 1 and Mode 2 admin manuals — standing up the marketplace once the wiki exists. Not yet published; they will follow once corrected
- [`../reference/deployment-requirements.md`](../reference/deployment-requirements.md) — what a host needs
- [`HOW-TO-USE.md`](https://github.com/DeeperPoint/CommonContext/blob/main/HOW-TO-USE.md) in `DeeperPoint/CommonContext` — the tool reference this guide draws on
- [`recipe.md`](https://github.com/DeeperPoint/CommonContext/blob/main/recipe.md) in `DeeperPoint/CommonContext` — the earlier grain-specific draft this supersedes for sponsor-facing use
