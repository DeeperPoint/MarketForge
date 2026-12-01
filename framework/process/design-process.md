---
title: Design Process — Demo to Shared Core
status: canonical
category: process
owner: Mustafa Uzumeri
updated: '2026-11-17'
summary: 'The membrane discipline: rule of two, mechanism-vs-policy razor, three-rung
  promotion ladder.'
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# Design Process — How Features Move from Demo to Shared Core

This is the **membrane discipline** for MarketForge: how a design feature explored in a vertical
demo (fast, specific, throwaway) becomes part of the shared core (general, stable, config-driven)
— **if and only if it is general enough**. It governs the whole ecosystem; individual demos and
verticals reference it rather than re-deciding it.

> **The shared core** means the engines every market runs on: Cosolvent and CommonContext (MIT) and
> ClientSynth (Apache 2.0 with one condition). What matters here is that they are shared, so a change
> to them is paid for by every market.

> The demo is a divergent **exploration**; the core is a convergent **commitment**. They have opposite
> change-velocities and opposite optimization targets. This document is the valve between them.

## The two failure modes it prevents

- **Premature promotion** — a vertical-specific idea is pushed into the shared core because it *looked*
  general after one demo. The core then carries aerospace/CGP/Ontario assumptions every other adopter
  pays for, and it cannot be taken back (downstream depends on it). This is how shared cores rot.
- **Silent re-invention** — the same mechanism is rebuilt in demo after demo because nothing pulled
  it upward. Wasted work, divergent implementations.

The process sits between these: **explore freely downstream, promote conservatively upstream.**

## Headline principle — let repetition pull features up, don't generalize on sight

A feature earns promotion when a **second, independent vertical reaches for it** — not when it first
looks clever.

- **Rule of one → stage.** Proven useful in one vertical → it is a *candidate*, parked in `framework/`
  (L1), not the core.
- **Rule of two → core.** A second vertical (e.g. job-matching) independently needs the same
  mechanism → you now have evidence it is general → promote to L2.

Consequence: **exploration pays no generalization tax.** Build it specific and fast in the demo. Pay
the abstraction cost only when the second instance demands it. Abstraction from a single example is a
guess; the second vertical is the test.

## The decision rule — mechanism vs. policy (config, not code)

When a feature *does* want to climb, the razor for "general enough" is:

> **Promote the mechanism; keep the policy. Test: can vertical #2 get this feature by changing
> *config*, not *code*?**

| | Definition | Destination | Examples |
|---|---|---|---|
| **Mechanism** (the *how*) | behaviour any market expresses | **core** | profile completeness, reveal/opt-in gate, facilitator *injection*, two-tier story, public-only projection, media-by-content-hash |
| **Policy** (the *what*) | values a market fills in | **vertical, forever** | per-role weights, the aerospace vocab, CGP/Ontario, specific facilitator *kinds*, SVG card *layout* |

Cosolvent already embodies this split (`marketplace.yaml` = policy; engine = mechanism). The schema
**provenance tags** pre-classify it: `src: W` (mechanical/general) vs `src: I` (interpretive/vertical)
vs the facilitator "cross-vertical" note. The classifier already exists — this process acts on it.

## The promotion ladder

Three rungs, mapped onto repos that already exist — which also keeps the boundary between your own repositories and the shared ones on the
correct side of the "don't push to shared repos without asking" rule.

| Rung | Where | Holds | Gate to enter |
|---|---|---|---|
| **L0 — explore** | the market's own repositories, its twin's and its wiki's (+ forks/clones) | everything, specific, throwaway | just build it |
| **L1 — stage** | `MarketForge/framework/` (this dir) | cross-vertical *candidates*, proven in **1** vertical | rule of **one** + mechanism-shaped |
| **L2 — core (shared engines)** | `integration-contracts/` + CommonContext / ClientSynth / Cosolvent | general mechanisms only, config-driven | rule of **two** + config-not-code + **ask** (shared repos) |

L0 and L1 are your own repos — friction-free. **L2 is reached only when a feature lands in an
[`integration-contract`](../integration-contracts) *and* the engine's config schema** — not when it
merely works in demo code. The `framework/` staging layer is the antechamber that keeps half-baked
generalizations out of the shared core.

### The same ladder applies to method — added 2026-09-06

> **Ruling, 2026-09-06.** *Anything important learned from twins #2 and #3 gets baked back into
> the generic design.*

The programme now produces **method** as well as mechanism — how to acquire alternative routes, how a
broad domain wiki relates to a narrower vertical one, how a sponsor builds a corpus at all. None of
that is code, so none of it can land in an engine, and the ledger's *core home* column — which is
always an engine plus a contract — has nowhere to put it.

**Method has the same three rungs, and every artifact already exists:**

| Rung | Code | Method |
|---|---|---|
| **L0 — explore** | the twin repo | what we did on *this* twin — its own docs and working papers |
| **L1 — stage** | `framework/` | `framework/process/`, `framework/specs/` |
| **L2 — core** | the engines + integration contracts | **the sponsor guide and the recipe** — what an adopter receives |

**The mapping is not an analogy — it is the same boundary.** The engines are shared code; the recipe
is shared method. The project already draws its sharing line in exactly
this place, and this simply names the rung.

**The gate is unchanged: rule of two.**

- A step **one** twin needed → L1, staged in `framework/`.
- A step **two** twins independently needed → L2, into the sponsor guide.
- A step two twins did **differently** → that market's policy wearing method's clothes. It stays
  vertical-local, and *the rejection is recorded* — a finding, not a failure, exactly as for code.

**The razor, restated for method:** *is this something any market performs, or is it what this market
happened to need?*

> **The trap specific to method, and it bites harder than it does for code.** The most tempting
> learnings are the ones that felt hardest — and **difficulty is not generality.** A week lost on
> twin #2 because the domain was unfamiliar is evidence about the domain, not about the method.
>
> With code you can test the claim: does one config cover both verticals? With prose there is no such
> test, the evidence is softer, and the temptation is stronger. **Hold the two-vertical bar harder
> here, not more loosely.**

## The durable artifact — the promotion ledger

Demos are disposable; **forks diverge the code, so the record of "did this graduate?" must live
outside any one demo.** That record is [`promotion-ledger.md`](promotion-ledger.md) in this directory
— one row per design feature (mechanism/policy · current rung · which verticals need it · core home ·
status). It is the membrane made visible, and it survives demo forks because it lives in the
framework, not the demo.

A promotion *proposal* (the L1→L2 step) is just a ledger row promoted to a short write-up — its natural
home is the framework's ideas collection (not part of this repository), with the generality evidence attached, landing as
an edit to an [`integration-contract`](../integration-contracts).

## Forks vs. branches

- **Feature branch** in the demo for small explorations — cheap, easy to fold back.
- **Full fork/clone** only for a *divergent design hypothesis* that would structurally conflict
  (e.g. a stateful Mode-3 experiment). Forks are great for divergence but expensive to reconcile.
- Rule: **forks explore; the ledger graduates.** Promotion is demo → core, never fork → fork. Don't
  reconcile forks against each other; let each feed evidence into the one ledger.

## The procedure (per feature)

1. **Tag at birth.** In the demo, mark it mechanism vs. policy (reuse the `src: W/D/I` provenance tags).
2. **Explore** specific and fast. No generality tax.
3. **Stage (rule of one).** If it proves useful, add a ledger row at rung **L1 — candidate**, naming
   its likely core home (which engine + contract).
4. **Wait for the second vertical.** Do not abstract yet.
5. **Promote (rule of two).** When vertical #2 independently needs it: write the proposal
   (mechanism, the config-shape that covers both verticals, the evidence), land it in the relevant
   `integration-contract` + engine config schema, **ask before pushing** to the shared repo, and move
   the ledger row to **L2 — promoted**.
6. **Or reject.** If two verticals want *different* behaviour, it was policy, not mechanism → mark
   **rejected/parked**, keep it vertical-local. A rejection is a finding, not a failure.

See also: [`promotion-ledger.md`](promotion-ledger.md) (the live record),
[`demo-mode-spec.md`](../specs/demo-mode-spec.md) (Modes 1/2/3),
[`integration-contracts/`](../integration-contracts) (the formal L2 surface).
