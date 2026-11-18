---
title: Promotion Ledger — Demo Features → Shared Core
status: canonical
category: process
owner: Mustafa Uzumeri
updated: '2026-11-17'
summary: Live record of which demo features have graduated toward the shared core.
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# Promotion Ledger — Demo Features → Shared Core

The living record of which design features have graduated from vertical demos toward the shared core,
and which are still vertical-local. This is the **membrane made visible**; it lives in `framework/`
(not in any demo) so it survives demo forks. See [`design-process.md`](design-process.md) for the rules.

**Rungs:** `L0` explore (demo-local) · `L1` stage (cross-vertical candidate, proven in 1 vertical) ·
`L2` core (general, config-driven, landed in an integration-contract + engine).
**Gate:** L0→L1 = rule of **one** + mechanism-shaped · L1→L2 = rule of **two** + config-not-code + ask.
**Status:** `exploring` · `candidate` (staged at L1) · `promoted` (at L2) · `parked` (judged policy/rejected).

> Almost every mechanism below is at **L1 candidate** at most, because only **one** vertical
> (capacity-exchange) has demonstrated them. None promotes to L2 until a **second vertical**
> (job-matching) independently reaches for it. That is correct, not a backlog.
>
> **Two rows have landed engine-side ahead of that gate:** field visibility and scoring. Both are
> explained after the table.

## Ledger

| Feature | Mech / Policy | Rung | Evidence (verticals) | Core home (engine · contract) | Status |
|---|---|---|---|---|---|
| **Profile completeness** — controlled incompleteness, `base→full` | Mechanism | L1 | capacity-exchange | Cosolvent · profile completeness + the Loop-1 clarify path — **not an integration contract** | candidate |
| Reveal / opt-in gate — three-tier visibility, identity reveal | Mechanism | L1 | capacity-exchange | Cosolvent · `marketplace.yaml` (tiers already exist; gate semantics staging) | candidate |
| Two-tier Content Match Story — teaser (public-only) / full (identified) | Mechanism | L1 | capacity-exchange | Cosolvent · Content Match Story + reveal | candidate (strong) |
| Public-only projection — **field visibility by viewer tier** | Mechanism | **L2** | capacity-exchange | **Cosolvent · `engine/visibility_engine.py`, wired into `discovery/service.py` + `matching.py`, driven by `discovery.result_visibility`** | **landed engine-side 2026-09-02** — see note |
| Reveal gate — **no disclosure before mutual opt-in** (the *consent* axis) | Mechanism | L1 | capacity-exchange | Cosolvent · deal state; **not** `visibility_engine`, whose axis is auth not consent | candidate — **this is the half still open** |
| Ranked candidate lists — choice on both sides (full bipartite) | Mechanism | L1 | capacity-exchange | Cosolvent · discovery (return ranked, not single best) | candidate |
| Facilitator injection — trigger → linked sub-deal | Mechanism | L1 | capacity-exchange | Cosolvent · deal model / `marketplace.yaml` | candidate |
| Distance model — temporal/physical/cultural → facilitator depth | Mechanism | L0 | capacity-exchange (hook, disabled) | Cosolvent · matching | exploring |
| Media Tier-0 — content-hash refs + public/gated projection | Mechanism | L1 | capacity-exchange | CommonContext · asset model | candidate |
| Deterministic synthetic-placeholder *pattern* (SVG cards) | Mechanism | L1 | capacity-exchange | ClientSynth · synthetic media | candidate |
| Vision-extract bridge — image → text (Tier-1) | Mechanism | L1 | capacity-exchange | CommonContext · tagger | candidate |
| Canonical ⊕ raw dual-representation — gate on canonical, LLM on raw | Mechanism | L1 | capacity-exchange | ClientSynth + Cosolvent · field model | candidate |
| Synthetic watermark — L1 provenance + content-hash merkle | Mechanism | L1 | capacity-exchange | ClientSynth · provenance (L2/L3 signature deferred) | candidate |
| Mode-1 materialization — precompute on write, read cheap; two projections | Mechanism | L1 | capacity-exchange | `demo-mode-spec` (already framework) · Cosolvent materialization | candidate |
| Per-role weights · aerospace vocab · CGP / Ontario | Policy | L0 | capacity-exchange | — | parked (vertical-forever) |
| Facilitator *kinds* + triggers (inspection / logistics / …) | Policy | L0 | capacity-exchange | — (framework only when 2nd vertical confirms the *shape*) | parked |
| SVG card *layout* / aerospace card content | Policy | L0 | capacity-exchange | — | parked (vertical-forever) |
| In-process scoring stand-in — precompute owns weights | Crutch (demo) / Mechanism (engine) | L1, **landed engine-side** | capacity-exchange | **Cosolvent · `MatchProfile` in `core/marketplace_config.py`, consumed by `discovery/matching.py`** | held at L1 — see note |

### Field visibility landed; consent is still open

The projection mechanism is two rows because its halves are on different axes.

- **Field visibility is in the engine.** `engine/visibility_engine.py` resolves `public` /
  `protected` / `private` against `anonymous` / `authenticated` / `owner`, driven by
  `discovery.result_visibility`, and is called from the discovery service and the matcher.
- **Consent is not.** "Sealed until mutual opt-in" is not an authentication question. An
  authenticated counterparty is `authenticated` whether or not opt-in has occurred, so the tier
  model cannot express it.

**For a marketplace built on confidential matching, the open half is the load-bearing one.**

### Scoring landed ahead of the rule of two

A config-driven scoring model is in Cosolvent: `MatchProfile` (a vector weight, weighted slots with
comparators, hard gates, weights validated to sum to 1.0). It satisfies config-not-code and has
landed in the engine's config schema, which is two of the three conditions for L2.

It has not satisfied the rule of two: only one vertical has demonstrated it. So the row is held at
L1 with the landing recorded. It moves to L2 when a second vertical uses the model as it is, and is
parked or reshaped if the second vertical needs a shape the model cannot express.

The demo's stand-in stays either way. Mode 1 has no server, so the precompute step keeps owning the
weights for the static showcase. That is by design. See
[`../integration-contracts/IMPLEMENTATION-STATUS.md`](../integration-contracts/IMPLEMENTATION-STATUS.md).

## Build toolchain

The ledger above tracks market-design features. The build machinery is what actually gets copied
into each new vertical, so it is classified too. **These classifications are guesses, made on
purpose:** the second twin is built as an instrumented clone, recording per file whether each edit
was configuration (policy) or code (mechanism), and that record settles these rows.

| Tool | Mech / Policy (guessed) | Rung | Core home (candidate) | Status |
|---|---|---|---|---|
| Batch precompute — gate → score → facilitator → deal brief → story, both directions | **Mechanism** (the pipeline) wrapping **policy** (the weights) and a **crutch** (the scoring stand-in) | L0 | `demo-mode-spec` at L1; Cosolvent materialization at L2 | exploring — three separable concerns in one file; the split is the finding to look for |
| Curated-profile generator — a handful of hand-shaped profiles | **Crutch** — stands in for ClientSynth | L0 | ClientSynth | exploring — should shrink to nothing once the real engine is wired in |
| Population generator — the scale variant | **Crutch** — same | L0 | ClientSynth | exploring |
| Asset generator — deterministic SVG media | **Mixed**: the render-time stamp is mechanism; card layout and content are policy | L0 | ClientSynth · synthetic media | exploring — see the note |
| Vocabulary reconciler — wiki vocabulary against marketplace vocabulary, with a labelled acquisition backlog | **Mechanism**, and the most plausibly general of the set | L0 | CommonContext · wiki → derivation contract | exploring |
| Vision extract — image → text | Mechanism | L1 | CommonContext · tagger | candidate (carried above as "Vision-extract bridge") |
| Seven-screen front-end shell | **Shell = mechanism; copy and vocabulary = policy** | L0 | none — the shell is a clone target, not a package | exploring |

These tools live in the first twin's repository, which is not public.

> ### ⚠ The synthetic mark is stamped in one place, and must not travel in a toolkit
>
> Every generated image passes through one render function, and that function draws a `SYNTHETIC`
> badge. Every card therefore carries a visible mark **without any caller remembering to ask for
> one**: "structurally impossible to produce unmarked" holds because there is exactly one door.
>
> The same property is **missing from ClientSynth's PDF path**, where templates are rows in a
> database and can be created without a mark. The fix is the same shape: stamp at render time, in
> the one function every PDF passes through.
>
> **The core home for this is ClientSynth, not an extracted toolkit.** A packaged toolchain can be
> stripped by a fork in one commit; the engine's render path cannot. That is why any toolchain
> extraction excludes watermark and provenance stamping.

> ### The extraction gate for the toolchain
>
> Do not extract on these guesses. Extract **after** the second vertical, informed by its
> instrumentation, then validate: rebuild the first vertical from the extraction and compare with
> its committed output. **Byte-identical output proves the extraction is complete.**
>
> Land the result in an **existing** home: `framework/` at L1, then an engine at L2. Do not create a
> fourth shared layer between the engines and the verticals; it would need its own versioning,
> release cadence and support burden.

## How to use

- **Add a row** the moment a demo feature proves useful — tag it mechanism or policy, set rung `L1`
  (mechanism) or leave `L0`/`parked` (policy), and name its likely core home.
- **Promote a row** only when a **second** vertical needs it: write the proposal up with its generality evidence,
  land the config-shaped abstraction in the relevant [`integration-contract`](../integration-contracts),
  **ask before pushing** to the shared repo, then move the row to `L2 · promoted`.
- **Park a row** if two verticals want *different* behaviour — that proves it was policy, not mechanism.
  A park is a finding, not a failure.
