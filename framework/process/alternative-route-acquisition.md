---
title: Alternative Route Acquisition
status: draft
category: process
owner: Mustafa Uzumeri
updated: '2026-11-17'
summary: How to find and structure the approved alternative routes that turn a blocked match into a viable deal — gate-driven acquisition, the ten places routes hide, the admissibility bar, and the record CommonContext holds.
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# Alternative Route Acquisition

**How to identify and assemble the approved short-cuts inside standards and regulations — the
knowledge that turns a blocked match into a completable deal.**

> **Ruling, 2026-09-06.** *Canonical standards and regulations matter, but the list of
> **escape hatches that make more deals possible** matters more. The first manufacturing wiki had the
> former and none of the latter. Acquiring that list is a key starting point for digital twin
> development.*

A **thin market's participants are blocked as often by a misread requirement as by a real one.** A
gate is written as a proxy — *"NADCAP required"*, *"5-axis VMC"*, *"Canada-based only"* — when the
real requirement is narrower and admits routes the proxy hides. Incumbents know the routes.
Newcomers do not. **That asymmetry is itself a thinning mechanism**, and it is the one the platform
is best placed to remove.

The governing rule this process serves:

> **In a thin market, a hard gate must name its alternative routes, or it is not allowed to be hard.**

The argument for that rule, in brief: a gate stated as a proxy rejects counterparties who could
have met the underlying requirement by an approved route, and that false negative is silent.

---

## 1. The inversion: acquisition is gate-driven, not topic-driven

The instinct is to acquire by subject — *"read up on NADCAP."* That produces volume without
closure, because a subject has no end. **Acquire from the gates instead.**

```
the market's hard gates  →  the underlying requirement each one proxies  →  provisions that
                            satisfy that requirement differently  →  the route record
```

This makes the work **bounded, ordered and auditable.** You know when you are done: every hard gate
carries at least one admissible route, or an explicit *"none found"* with the search recorded. That
is a completeness metric of the same kind as a vocabulary reconciler's *49 of 69 wiki-backed* — and it
should be reported the same way.

**It also produces the right thing first.** Gate-driven acquisition finds the highest-value knowledge
immediately, because a gate is by definition where deals die.

### Step 1 — enumerate the gates and write down what each one is actually for

For every hard gate, fill three fields before searching for anything:

| Field | Example |
|---|---|
| **The gate as written** | `supplier_constraints: NADCAP required` |
| **The underlying requirement** — what a reasonable buyer actually needs | Assured control over a critical process |
| **Why the proxy is broader than the need** | NADCAP is *per subscope*; the buyer needs it for heat treat, not for the milling |

**The third row is where the routes come from.** If the proxy and the need are identical, there is no
route and the gate is honestly hard. Most are not identical.

---

## 2. Step 2 — the ten places routes hide

Routes are not scattered. They live in a small number of predictable genres, and most are
mechanically searchable. Work the list in order; it is roughly ordered by authority.

| # | Where | What to search for |
|---|---|---|
| **1** | **The standard's own conditional clauses** | The document hedges against itself: *"unless", "except where", "or equivalent", "alternative methods may be used", "at the discretion of", "reduced … where", "in lieu of"*. **Highest yield and purely mechanical** — grep the text you already hold |
| **2** | **Interpretation and guidance issued by the body itself** | The genre names are stable: *guidance document, advisory circular, technical bulletin, acceptable means of compliance, interpretation, clarification, supplement, errata, FAQ*. This is where *The Certification Bridge*'s UL 9540A Ed. 4 provision lives |
| **3** | **Exemption and general-permit regimes** | Where there is a permit there is almost always a class exemption: *general permit, class exemption, de minimis, threshold, exempt category, small-quantity* |
| **4** | **Equivalence and mutual recognition** | *"or equivalent"*, MRAs between accreditation bodies (ILAC, IAF), reciprocal recognition, harmonised-standard equivalence tables |
| **5** | **Delegation and subcontracting provisions** | Nearly every quality standard lets a special process be subcontracted to an approved supplier. **The gate becomes a facilitator requirement** — this is the single most common route shape |
| **6** | **Customer- or prime-directed approval** | A prime approving a source directly, in place of third-party accreditation. Common in aerospace, almost never known to newcomers |
| **7** | **Transition, grandfathering and legacy acceptance** | New editions carry transition windows and legacy-certificate acceptance |
| **8** | **Committee and working-group material** | Minutes, ballot comments, position papers, liaison reports. Highest insight, worst access — see §4 on the paywall problem |
| **9** | **Practitioner precedent** | Trade press, conference talks, consultant write-ups, practitioner forums. **A lead, never an authority** — see §3.2 |
| **10** | **Regulator discretion** | Published enforcement policy, no-action positions, compliance-promotion material |

> **Sources 1–7 can confer a route. Sources 8–10 can only point at one.** That distinction is the
> whole safety model, and §3 makes it operational.

### 2.1 The non-regulatory half — capability equivalence

**Half the routes in a manufacturing market are not compliance questions at all.** A buyer writes
`5-axis milling` as shorthand for *"this geometry, ideally in one setup."* A mill-turn, or 3+2
positional work, or 4-axis with a rotary, may do the job. A tolerance the shop cannot hold may be
reachable with a grinding facilitator.

These routes are found by a different method — **ask a practitioner, then cite a builder or
machinist reference** — but they carry the same record and the same admissibility bar. Do not let
the regulatory framing crowd them out; they are cheaper to find and often more common.

---

## 3. Step 3 — the admissibility bar

**The discipline here is stricter than for formal reference text, not looser.** The reason is
structural and it is worth stating on every page that touches this process:

> **The reader cannot check it. That is why they need it.**
>
> A newcomer relies on a route *because* they did not know it existed, so the usual defence — the
> reader's own expertise catches the error — is absent by construction. A wrong route costs a
> participant their compliance position, and the cost lands on them, not on us. This is the same
> failure shape as a plausible synthetic population: correct-looking, and nobody in the room can
> tell.

### 3.1 A route is admissible only if it carries all six

| Field | Rule |
|---|---|
| **`granting_authority`** | Body + document + clause + edition. **A route the platform inferred is not a route.** No citation, no surface |
| **`citation`** | Retrievable — URL or document identifier |
| **`confers`** | `equivalent` · `partial` · `conditional`. Say what it does *not* cover |
| **`still_requires`** | What the participant must still do or obtain — facilitator kind, evidence, time, cost |
| **`evidence_status`** | `confirmed` · `unconfirmed` · `refuted`, with the confirming method |
| **`edition` + review trigger** | **Routes age by edition, not by calendar.** The trigger is the standard's revision, not a date |

### 3.2 Precedent is a lead, not a route

A trade story about how a firm cleared a gate tells you **where to look**. It does not confer
anything. It enters as `evidence_status: unconfirmed` and **graduates only on confirmation against
sources 1–7**.

This is not a new rule — it is
[`evidence-relevance-tiers.md`](../specs/evidence-relevance-tiers.md) §7.3 applied to a second source
type: *verifiable nuggets are leads, not evidence; the profile tells you where to look, it is not
itself the proof.* Reusing that rule rather than inventing one keeps the two documents consistent.

### 3.4 The demo tier — how to be imprecise safely

**Ruling, 2026-09-06.** *Twin #1 is a pure demo. The owner vets its routes himself — 40 years
of manufacturing research, teaching and training — and **accepts some imprecision in a proof of
concept.***

That ruling is compatible with §3.1 rather than an exception to it, and the existing T1 licence is
why: [`thin-market-demo-playbook.md`](../specs/thin-market-demo-playbook.md) §1.3 says *"a demo does
not need a full wiki, it needs **honest provenance**"* — the capacity-exchange demo shipped at 22%
wiki-backed **because the tags made the gap visible instead of hidden.** Apply the same move to
routes:

| Field | Demo tier (T1) | Live tier (T2) |
|---|---|---|
| `granting_authority` | `practitioner_knowledge: <champion>` — **still mandatory, differently filled** | Body + document + clause + edition |
| `citation` | may be empty | Retrievable |
| `evidence_status` | **`unconfirmed`** | `confirmed`, with method |
| `confers`, `still_requires`, `edition` | as known | complete |

**So the switch is `evidence_status`, and the upgrade path is filling fields in — never
restructuring.** That is the playbook's own T1→T2 rule (*"upgrading to T2 is filling in `I`→`W`, not
restructuring"*) applied to a second artifact type.

> ### The one distinction that decides what may be sloppy
>
> **Content is contained. Shape propagates.**
>
> A route's *content* is policy — vertical-forever, and it travels nowhere. Twin #2 will never
> inherit twin #1's NADCAP reasoning. So an imprecise route in a demo costs, at worst, one
> correction from a viewer who knows better.
>
> A route's *record structure* is cloned by every twin after it, because twin #1 is the reference
> implementation the playbook teaches against. **A missing `evidence_status` is not sloppiness, it is
> a schema defect**, and it propagates silently — the same failure class as
> [`design-process.md`](design-process.md)'s premature promotion.
>
> **Be as approximate as the demo warrants about what a route says. Be strict about the fields it
> carries** — and note that filling `evidence_status: unconfirmed` is not more work than omitting it.

**Where the imprecision actually costs something**, so it can be spent deliberately: the route
feature's whole premise is *"we surface what insiders know and newcomers do not."* Its audience — a
manufacturing sponsor's CTO — is the audience **most qualified to judge it**, and the only feature
where being wrong reads as *not having the knowledge you claim* rather than as a data error. That is
an argument for the champion's own pass, which this ruling supplies, not for a second reviewer.

### 3.3 The two rules that keep this on the right side of the line

1. **The record holds the *existence* of a route, never *eligibility* for it.** Whether *this*
   participant qualifies is deal-specific — Tier A, settled at the deal layer with the facilitator.
   The knowledge layer says the door exists. It never says you may walk through it.
2. **Routes inform options, never advice.** The parallel to the Tier-C rule *"speculative signals
   inform questions, never terms."* The line between *"this provision exists"* and *"you should do
   this"* is the line between a knowledge platform and an unlicensed compliance consultancy.

---

## 4. Step 4 — the record, which has two halves

**A route is not a document. It is a relation between a requirement and a provision**, and the
document is only its citation. This is why it needs a new content class rather than new enum values
on the existing one: `reference_metadata_schema.yaml` tags *documents* (`doc_type`, `standard`,
`topic`, `jurisdiction`), and no combination of tags expresses *"this clause satisfies that gate
differently."*

The record therefore splits along the mechanism/policy razor, and the split decides who reviews what:

| Half | Holds | Lives in | Reviewed by |
|---|---|---|---|
| **Knowledge** — the provision exists and says this | `granting_authority`, `citation`, `confers`, `evidence_status`, `edition` | **CommonContext**, as a distinct content class, exported to the reference library | The **domain champion** |
| **Policy** — this market honours it as a bypass for that gate | gate id, accepted routes, required facilitator kind, conditional-match copy | **`marketplace.yaml`** | The **owner** |

**Neither half is useful alone**, and keeping them apart is what lets a second vertical reuse the
knowledge while making its own ruling. It is also the ordinary mechanism/policy split the ecosystem
already runs on — engine holds mechanism, `marketplace.yaml` holds policy.

**And the knowledge half itself pools across markets.** A provision is a fact about the world — *"AS9100
permits X under clause Y, edition N"* — so it is researched **once** and serves every market in the
domain that meets the same requirement. Only the binding is per-market. That is why the route work is
cheaper than it looks after the first vertical: the NADCAP subcontract provision is the same fact
whether it unblocks a capacity match or a testing booking.

Sketch of the knowledge half:

```yaml
alternative_route:
  id: nadcap_via_subcontract
  satisfies_gate: nadcap_subscope            # the gate id in marketplace.yaml
  underlying_requirement: "assured control of a critical process"
  kind: compliance_route                     # compliance_route | capability_equivalence
  granting_authority: "<body> <document> <clause>, ed. <n>"
  citation: "<url or doc id>"
  confers: equivalent
  still_requires:
    facilitator_kind: accredited_process_house
    evidence: "flow-down of the accredited scope onto the purchase order"
  evidence_status: unconfirmed
  edition: "<n>"
  review_trigger: "revision of <document>"
  found_via: 5                               # which of the ten places — tracks method yield
```

`found_via` costs nothing and tells you, after two verticals, **which of the ten places actually
pay** — so the guideline can be tightened on evidence rather than on taste.

### 4.1 What this asks of CommonContext

Three things, and the first two already have counterparts:

| Ask | Existing counterpart |
|---|---|
| A **distinct content class** that is not promotable into the authoritative document library | `evidence-relevance-tiers.md` §6 already requires exactly this for trade press |
| **Export conforming to the Cosolvent ingestion contract**, so Mode 2 is `load-references`, not a rework | The C0 file-export decision; `export_references.py` |
| **Gate-coverage gap signalling** — which gates have no route | `gap_signal.py` exists and is the natural home |

**The third is the new one**, and it is what makes the completeness metric automatic rather than a
manual tally.

---

## 5. Where this sits in the build sequence

**Before the schema, not after it** — which is the owner's *"key starting point"* and is consistent
with the existing keystone rule (*knowledge → schema → both config and population*).

But note the ordering subtlety, because it looks circular and is not:

> Gates come from the market description and the topic descriptor, **not** from the finished schema.
> You enumerate the *requirements a buyer will state* long before you have a `marketplace.yaml`.
> Route acquisition then runs against that list, and its findings **feed back into the schema** —
> because a discovered route usually adds a facilitator kind, a vocabulary value, or a field.

| Phase | This process |
|---|---|
| 1 — market description | Enumerate candidate gates from the anchor story and the descriptor |
| 2 — knowledge curation | **Run this process.** Acquire formal text *and* routes together, gate by gate |
| 3 — `marketplace.yaml` | Encode the policy half; a gate with no route is either softened or explicitly accepted as hard |
| 4 — population | Facilitator roster must include every `still_requires.facilitator_kind` discovered |
| Release | Routes appear on-screen — playbook Step 7 and alignment-review **G-4**, both currently unmet |

---

## 6. Worked example — the four capacity-exchange gates, seeded

Twin #1's buyer form states its gates literally, in
`supplier_constraints: [Canada-based only, CGP registration required, AS9100D required, NADCAP required]`.
**All four are proxies, and the twin already carries a `service_provider` role holding the very
accreditations that would bridge two of them — `ISO/IEC 17025`, `NADCAP`, `AS9102`. Both ends of
every bridge exist; nothing connects them.** That is the work.

| Gate | Underlying requirement | Candidate routes | Look in |
|---|---|---|---|
| **NADCAP required** | Assured control of a *critical process* | Subcontract the process to an accredited house (**the roster already has it**); prime-directed source approval; **the gate is usually over-broad — NADCAP is per-subscope** | 5, 6, 2 |
| **AS9100D required** | Aerospace QMS assurance | ISO 9001 + customer supplement where the prime accepts it; the prime's actual flow-down, which is often narrower than "be certified"; transition/legacy acceptance | 2, 6, 7 |
| **CGP registration required** | Lawful handling of controlled goods | CGP exemption categories; export-broker facilitator (**already named in the schema comment**); general permits under EIPA | 3, 5 |
| **Canada-based only** | Usually CGP simplicity or logistics — **rarely the stated thing** | Canadian affiliate; broker facilitator; if the driver is CGP, a registered non-CA entity may qualify. **The clearest proxy of the four** | 1, 3, 5 |
| **`required_processes: 5-axis milling`** | The geometry, ideally in one setup | Mill-turn; 3+2 positional; 4-axis + rotary | 2.1 |
| **`tolerance_required`** | Final feature tolerance | Machine looser + grinding facilitator | 2.1, 5 |

**Half of this is already sitting unchecked in the acquisition backlog.** The manufacturing wiki's
acquisition shopping list says of the Export Control List guide: *"adds
depth + **ESCAPE HATCHES** … the 'alternative compliance route' material the playbook wants behind
every hard/soft gate."* It has never been ticked. Its entries for PRI/Nadcap public audit criteria
and the machine-type taxonomy are the other two, likewise unticked.

**Measured starting point, 2026-09-06:** of 48 wiki pages, **one** touches alternative routes;
the wiki's stories folder is empty; and no frontmatter field exists for route,
gate, equivalence or granting authority. **Coverage is 0 of 6 gates.**

---

## 7. What this process must never do

- **Invent a route.** No granting authority, no route. The platform is a finder, never a source.
- **State eligibility.** Existence is knowledge; eligibility is a deal fact.
- **Promote precedent to authority** because it is well-written or often repeated.
- **Let a route outlive its edition** silently. A lapsed route is worse than a missing one.
- **Redistribute paywalled text.** Where a standard is licensed — AS9100D, ISO/IEC 17025, GAFTA 27 —
  cite the clause and ingest the body's public explanation of it. This is already the shopping list's
  practice; here it is a rule. **Source 8 (committee material) is where this bites hardest**, and an
  unquotable route is still worth recording as a *pointer* with `evidence_status: unconfirmed`.

---

## 8. Open

1. ~~**Who vets a route for a vertical with no domain champion?**~~ **Answered 2026-09-06 for twin
   #1** — the owner, at the demo tier (§3.4). It remains open for **twin #2** (the job-matching twin), where the corpus is
   not the owner's to speak for. **A credential-equivalence route
   vetted by anyone other than the authority that confers the standing is the failure this process
   exists to prevent**, and no demo-tier relaxation reaches it.
2. **How is currency maintained?** Editions revise on their own schedule — lint rule, review cadence,
   or feed? **At the demo tier the answer is simply to date the snapshot** and not pretend to
   currency; the question is live for Mode 2.
3. **Is `pass-with-route` visible pre-reveal?** *"No direct match, but one exists via a route"* is
   close to disclosure and may need the treatment §7.5 of the evidence tiers gives counterparty
   profiles.
4. **Promotion.** The gate/route mechanism is config-shaped and tempting, but **one vertical has
   reached for it**. Hold at L1 with a ledger row; twin #2 — where the pattern is credential
   equivalence for standing conferred by an external authority, and *"granting authority is external and never
   inferred"* becomes load-bearing rather than prudent — is the test.

## See also

- [`../specs/evidence-relevance-tiers.md`](../specs/evidence-relevance-tiers.md) — §7.3 lead-vs-evidence, §6 the content-class rule this reuses
- [`../specs/thin-market-demo-playbook.md`](../specs/thin-market-demo-playbook.md) §4 — the escape-hatch pattern as a T1 target, which §1 here promotes to a gate-validity condition
- [`design-process.md`](design-process.md) — the mechanism/policy razor §4 splits the record along
- [`promotion-ledger.md`](promotion-ledger.md) — where the gate/route row belongs
