<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# Building a Twin — the consolidated guide set

> **Status:** canonical · **Owner:** Mustafa Uzumeri · **Established:** 2026-09-07
> **Audience:** a **sponsor** who owns a market, and a **developer** who will stand it up.

> **Being replaced (owner's ruling, 2026-11-17).** The build now starts with the domain wiki, and
> one procedure,
> [`framework/manuals/wiki-to-twin-recipe.md`](framework/manuals/wiki-to-twin-recipe.md), will
> replace this reading path. That recipe is a draft: its stages 0 to 6 (charter to the closed lint)
> and its optional Ask section are written, and its stages 7 to 9 are not. **Until they are, this page still governs phases 3
> to 6,** and its phase order (description, then knowledge) is superseded by the recipe's.

**This is the reading path.** The public repository carries **the guide**: the documents a stranger
building their own market would need. Programme planning, per-twin instances and archive material
are not part of it, and three manuals are held back until they are corrected (§4). This page names
the guide documents, puts them in the order the work happens, and says who reads each one.

> ### The rule that decides what is in this set
>
> **A document is in the guide if a stranger building their own market would need it.** A document
> about *our* three twins — which one is next, what the owner ruled — is programme, not guide, and
> is not part of the public repository. That is the same line the project's mission draws between
> *the engines* and *the recipe*, applied to the documents themselves.

---

## 0. The shape of the work

A twin is built in six phases. **Phases 1–6 produce Mode 1 and Mode 2**; Phases 7–8 are a sponsor's
business validation and market launch and are out of scope here.

```
1 market description  →  2 knowledge  →  3 config  →  4 population  →  5 assembly  →  6 demo
   sponsor               SPONSOR        sponsor+dev    operator        automated      both
                         ▲ the expensive one           ▲ one-way door: schema freezes here
```

**Two facts about that diagram decide most of your planning:**

1. **Phase 2 is the long pole and only the sponsor can do it.** The screens are inherited and
   configured; the domain knowledge is not, and nobody else has it. Sponsors routinely guess the
   opposite — see [`sponsor-wiki-guide.md`](framework/manuals/sponsor-wiki-guide.md) §0.
2. **Provisioning runs once.** Renaming a field or adding a vocabulary value is free before Phase 4
   and expensive after it, because a watermarked population cannot be edited in place. The narrow
   expensive band is vocabulary and schema —
   [`market-variables.md`](framework/reference/market-variables.md) § *Which changes are one-way doors*.

---

## 1. If you read only five

| # | Read | Why |
|---|---|---|
| 1 | [`docs/overview/index.html`](docs/overview/index.html) | What a thin market is, the three engines, the workflow. Written for someone who has never seen this |
| 2 | [`framework/specs/demo-mode-spec.md`](framework/specs/demo-mode-spec.md) | **What Mode 1 and Mode 2 actually are**, and the seven screens both serve |
| 3 | [`framework/specs/thin-market-demo-playbook.md`](framework/specs/thin-market-demo-playbook.md) | The build process end to end — the invariant core, the topic descriptor, the no-backtrack rules |
| 4 | [`framework/manuals/sponsor-wiki-guide.md`](framework/manuals/sponsor-wiki-guide.md) | **Sponsor:** the half of the work only you can do |
| 5 | [`framework/manuals/frontend-dev-reference.md`](framework/manuals/frontend-dev-reference.md) | **Developer:** what you can call, and what you must not do |

Everything below is the same path at working depth.

---

## 2. The path, phase by phase

### Phase 0–1 · Scope the market

| Read | Who | For |
|---|---|---|
| [`framework/specs/thin-market-demo-playbook.md`](framework/specs/thin-market-demo-playbook.md) §§1–3 | both | The four suppression mechanisms every screen must dramatize, and the twelve intake questions |
| [`verticals/_template/topic_descriptor.yaml`](verticals/_template/topic_descriptor.yaml) | sponsor | **The intake form.** Fill it in. Everything downstream derives from it — an afternoon, not a workshop |
| [`framework/reference/market-variables.md`](framework/reference/market-variables.md) | both | **What there is to decide, where each answer lives, and what breaks when it changes.** An index, never a copy |

The eight-phase lifecycle, the human tasks that cannot be automated, and the effort model by
complexity tier are set out in the project roadmap, which is not part of the public repository.

> **Write the anchor story first if you have not got one.** The proven order is
> story → prospectus → schema → alignment review, and the story is the demo's acceptance test: a
> twin that would reject its own flagship characters has failed before it ships.

### Phase 2 · Knowledge — the expensive one

| Read | Who | For |
|---|---|---|
| [`framework/manuals/sponsor-wiki-guide.md`](framework/manuals/sponsor-wiki-guide.md) | **sponsor** | What to gather, how to curate it, the tooling, the legal line on paywalled standards, and how to know when you are ready |
| [`framework/process/alternative-route-acquisition.md`](framework/process/alternative-route-acquisition.md) | sponsor + champion | **The part almost nobody thinks to gather.** Gate-driven acquisition of the approved short-cuts that turn a blocked match into a viable deal |
| [`framework/specs/evidence-relevance-tiers.md`](framework/specs/evidence-relevance-tiers.md) | both | How evidence is graded, and why trade press is quarantined from the authoritative library |

> **Why alternative routes get their own document.** A hard gate written as a proxy — *"NADCAP
> required"* when the need is *assured control of a critical process* — suppresses viable matches
> **silently**. A false positive annoys two people; a false negative produces no artifact, no log
> line and no complaint. In a thin market that is not one bug among many, it is the disease itself.
> The governing rule: **a hard gate must name its alternative routes, or it is not allowed to be
> hard.**

### Phase 3 · Marketplace configuration

| Read | Who | For |
|---|---|---|
| [`framework/manuals/common-metadata-guide.md`](framework/manuals/common-metadata-guide.md) | operator | **One vocabulary, three engines, and no error message when they disagree.** §5 is the one-way doors; §8 is the short version for sponsors |
| [`framework/specs/deal-framework-taxonomy.md`](framework/specs/deal-framework-taxonomy.md) | sponsor + dev | The five ways a deal starts, and how much negotiation machinery each needs — usually far less than expected |
| [`framework/integration-contracts/`](framework/integration-contracts/) | dev | The fixed structural interfaces between the three engines |

> ⚠️ **This phase has no guide, and it is the densest vertical-specific judgment in the build.**
> Weights, slots, hard gates and tiers in `marketplace.yaml` are group 6 of the variable map, and
> [`market-variables.md`](framework/reference/market-variables.md) marks it **🔴 guide not written**.
> It is the strongest remaining candidate in the series. Until it exists, work from the playbook's
> parameter table. (The worked `marketplace.yaml` these guides were written against belongs to the
> manufacturing reference twin, whose repository is not public.)

### Phase 4 · Population

| Read | Who | For |
|---|---|---|
| The Mode 1 admin manual, §§5–6 *(not yet published; it will follow once corrected)* | operator | Generation spec, controlled incompleteness, and the **non-negotiable** watermark step |
| [`framework/integration-contracts/clientsynth-to-cosolvent.md`](framework/integration-contracts/clientsynth-to-cosolvent.md) | dev | The population ingest contract — open by design, so any generator may satisfy it |

> ⚠️ **Also has no guide** (group 7 of the variable map). And the plausibility check here is the one
> a domain expert must perform: a population that is statistically correct and culturally implausible
> is the failure nobody on the build side can see.

### Phase 5–6 · Assembly, and the two modes

**Mode 1 first, always — and for a twin built before a sponsor exists, Mode 1 is correctly the
whole of the first release.** You write the front end against the Mode-1 cache contract so that
the same screens later point at a live engine without a rewrite. That is the no-backtrack path: it
keeps hosting, auth and abuse surface off your critical path until a sponsor exists, and it means
the choice of whether to ever build Mode 2 stays free — a data-source switch either way, never a
rewrite.

| Read | Who | For |
|---|---|---|
| The Mode 1 admin manual *(not yet published; it will follow once corrected)* | operator | The full static build — descriptor → knowledge pack → schema → population → watermark → precompute → seven screens → release gate. **§10, the eight no-backtrack rules, is the section that decides whether Mode 2 is a checklist or a rebuild** |
| [`framework/manuals/frontend-dev-reference.md`](framework/manuals/frontend-dev-reference.md) | **developer** | The screen-to-call map, the server-side hooks that decide whether a route exists at all, and **§4 — the two invariants a front end can break by accident** |
| [`demo-ui/`](demo-ui/) | developer | **Start here, not from the schema.** The framework's reference client: dependency-free, verified by driving a real browser against a real stack, vertical-agnostic by construction |
| [`framework/reference/deployment-requirements.md`](framework/reference/deployment-requirements.md) | operator | What a host actually needs. **Mode 1 needs nothing**; Mode 2 needs ~5–6 GB with a hosted LLM API and **no GPU** |
| The Mode 2 admin manual *(not yet published; it will follow once corrected)* | operator | Standing up the live stack, flow by flow, with every unsupported operation marked inline |
| The Mode 2 gap worklist *(not yet published; it is being resurveyed against the running engine — see §3)* | dev | **What the engine cannot yet do.** Tier A blocks a Mode-2 market; Tier B makes the stories true; Tier C is consciously deferred |
| [`framework/specs/story-progression-system.md`](framework/specs/story-progression-system.md) | dev | The deal-assembly design: a deal is a chain of story versions the parties jointly witness, and the first template-complete milestone **is** the Deal Brief |

### When the engine does not have what you need

| Read | For |
|---|---|
| [`framework/process/design-process.md`](framework/process/design-process.md) | The membrane discipline — mechanism vs. policy, rule of two, the three-rung ladder. **Read before proposing an engine change** |
| [`framework/process/promotion-ledger.md`](framework/process/promotion-ledger.md) | The live record of what has graduated and what has not |

**The order of resort:** check `/docs` on the running instance → check whether it is a
[hook](framework/manuals/frontend-dev-reference.md) rather than a missing feature → ask whether it is
vertical-specific, in which case it is config → only then is it an engine change. **Do not work
around it in the front end.** A capability implemented in one market's UI is invisible to every other
market and to the ledger.

---

## 3. The honest state — read this before you promise anything

The guide set is written against the engines as they are, and it marks its own gaps inline. Three
things are worth knowing before you plan:

| | |
|---|---|
| **Mode 1 is real and complete.** | A folder of static files over `file://`. No server, no database, no API key, no network at demo time. It survives a venue's wifi and a reviewer with no accounts |
| **Mode 2 is partial, and the manual says where.** | Every ⛔ block in the Mode 2 admin manual points at a numbered gap in the Mode 2 gap worklist. Neither is published yet; both will follow once corrected. A Mode-2 instance with open exceptions can run **private, expectations-set demos**. It must not be promoted as a working confidential marketplace |
| **Two invariants are not enforced by the engine.** | The **consent axis** (`visibility_engine.py` gates on authentication, not on mutual opt-in) and the **visible synthetic mark** at render time. Both are open engine work items, **S0-2** and **S0-1** in the project roadmap (which is not part of the public repository). Until they land, a front end must respect them by convention — which is exactly the arrangement one careless commit removes |

> **The Mode 2 gap list is being resurveyed against the running engine and is not yet published.**
> The existing list predates engine work on the deal and knowledge modules, so parts of it may
> describe as missing what the engine now does. Until the survey is run, **trust the running engine
> for what works**: check `/docs` on your instance. The same kind of survey produced
> [`IMPLEMENTATION-STATUS.md`](framework/integration-contracts/IMPLEMENTATION-STATUS.md) for the
> integration contracts.

---

## 4. What is deliberately not in this set

Not everything the project has written is guide material. The public repository leaves the
following out, and knowing that is half of a limited set.

| | Why it is not here |
|---|---|
| **The programme** — mission, project plan, roadmap, development process, onboarding | Why *our* three twins exist and in what order. It is ours, not a builder's. One part of the mission does constrain a builder, the **sharing boundary**: what is shared is the engines and this recipe; the domain wikis, the synthetic populations and each twin's market layer are not. An adopter brings their own |
| **Per-twin planning** — implementation plans, prospectus, alignment reviews, competitive analysis | Instances, not method. The manufacturing capacity twin is the worked example the guides teach against. [`verticals/_template/`](verticals/_template/) is the empty form for a new market |
| **Live investigations** | Dated working papers whose findings no canon document has absorbed yet. Open agenda, not instruction |
| **Superseded material** | Archived documents. Nothing in them is current |
| **Three manuals held back for correction** — the Mode 1 admin manual, the Mode 2 admin manual and the Mode 2 gap worklist | Not yet published. They will follow once corrected (§3) |

One document that is in the repository is not guide material either:
[`framework/manuals/framework-docs-guide.md`](framework/manuals/framework-docs-guide.md) covers how
to add a document. It is maintenance of the collection, not of a market.

**Business-model, pricing and licensing-strategy material is not in this repository at all,**
because this is a repository an adopter reads.

---

## 5. Keeping this set honest

Two rules, both inherited rather than invented here:

1. **A guide is the operator-facing layer over a spec, never a replacement for it.** The metadata
   guide sits over the integration contracts; the wiki guide over the acquisition process. When a
   guide and a spec disagree, **the spec says what the interface is** and the guide gets corrected.
2. **A guide that has gone stale is worse than one never written, because it is believed.** The set
   is revised after each twin, not continuously, and each revision should be able to state plainly
   what the previous version got wrong — see
   [`sponsor-wiki-guide.md`](framework/manuals/sponsor-wiki-guide.md) §10, whose passing grade is the
   one that governs the whole series:

> **The guide passes when someone builds a working market from it without asking a question we did
> not anticipate.**

---

## See also

- [`README.md`](README.md) — the repository map
- [`framework/README.md`](framework/README.md) — the auto-generated index of every framework document, with status and owner
