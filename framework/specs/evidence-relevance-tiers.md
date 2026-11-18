---
title: Evidence Relevance Tiers
status: draft
category: specs
owner: Mustafa Uzumeri
updated: '2026-07-14'
summary: Three-tier grading of the signals that inform the reveal/deal decision, with
  a labeling discipline.
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# Evidence Relevance Tiers — How Signals Inform the Reveal/Deal Decision

> **Date:** June 26, 2026
> **Status:** Design direction — pending validation through prototype runs
> **Context:** The [deal framework taxonomy](deal-framework-taxonomy.md) describes how deals are *structured*. This document is its companion: it describes how the platform grades the *signals* that inform a participant's decision to reveal their position and proceed with a deal — or not. The two documents are deliberately separate. One is about deal **structure**; this one is about deal **intelligence**.
> **Related artifacts:** [`deal-framework-taxonomy.md`](deal-framework-taxonomy.md), demo Screen 4 "market signals" (specified in the prairie-grain vertical's implementation plan, which is not published)

---

## 1. The Problem

Thin markets are information-starved by definition. A trader in a liquid market has a price ticker, an order book, and a wire of confirmed news. The participants this platform serves — a Saskatchewan grain producer, a Hamilton machine shop with idle five-axis capacity — have none of that. The information vacuum *is* the thesis: the platform exists because the facts that would create a match are precisely the facts both sides have the strongest incentive to hide.

That same vacuum makes participants vulnerable to acting on too little, or being spooked by ambient rumor. The reveal/deal decision is the highest-stakes moment in the platform's flow (the "reveal" step in the demo walkthrough), and the quality of the evidence behind it matters enormously.

So the platform needs a disciplined way to **grade evidence by relevance and reliability** — and to surface each grade differently. This document defines three tiers.

---

## 2. The Three Tiers

### Tier A — Deal-Specific Facts

**What:** Verified attributes of *this* match or counterparty. The buyer's protein specification, the shop's machine certification, the corridor rate benchmark for this lane, the counterparty's verified trade history.

**Reliability:** High. These are facts the platform holds or has validated.

**Relevance:** Direct. They describe the actual deal on the table.

**Where it goes:** Into the **Deal Brief**. Tier A evidence is auditable and legible to any downstream actor (bank, lawyer, freight forwarder) and belongs in the provenance header described in the [deal framework taxonomy](deal-framework-taxonomy.md#45-deal-brief-provenance).

---

### Tier B — Confirmed Market Conditions

**What:** General but factual and current conditions bearing on the deal class. A published price index, a *confirmed* regulatory change (e.g., a gazetted tightening of hours-of-service limits), a current rate benchmark, a known port congestion advisory.

**Reliability:** High — these are verifiable, even if not specific to this deal.

**Relevance:** Indirect but material. They move reservation prices and timing without describing the counterparty.

**Where it goes:** Surfaced on the dashboard as **market conditions**, and may inform Deal Brief parameters (e.g., a price tied to a named index). Distinguished from Tier A by the fact that they describe the *environment*, not the *deal*.

---

### Tier C — Industry Signals (Speculative)

**What:** Trade-press chatter, "sources say," ambient conditions that *might* bear on the deal but are unverified and open to interpretation.

> *Example:* "Industry sources report it is getting difficult to schedule truckers willing to rig and transport heavy equipment."

**Reliability:** Low. Unconfirmed, single-sourced, or interpretive.

**Relevance:** Speculative. The signal above could mean haulers have exited the market, demand has spiked, or new regulations have tightened — three readings that imply *different actions*. It is a **prompt to inquire**, not a fact to act on. In the truckers case it doesn't tell the seller anything definite; it tells them to go ask: "Is my heavy-haul rigging locked, or should I price in a delay and secure a hauler before I reveal?"

That question has genuine value in a market with no ticker. But the value is fragile — it survives only if the signal is labeled and walled off correctly.

**Where it goes:** Dashboard **only**, as a clearly stamped "industry signal." **Never** into the Deal Brief as a parameter or rationale (at most, a logged "consideration raised" note).

---

## 3. The Unified Tier Table

| Tier | What | Reliability | Relevance | Surfaced as | In Deal Brief? |
|---|---|---|---|---|---|
| **A — Deal-specific facts** | Verified counterparty/match attributes | High | Direct | Match report, provenance header | **Yes** — auditable parameters |
| **B — Confirmed market conditions** | Published indices, confirmed regs, rate benchmarks | High | Indirect, material | Dashboard "market conditions" | Sometimes — e.g., named price index |
| **C — Industry signals** | Trade press, "sources say," ambient chatter | Low | Speculative | Dashboard "industry signal" (stamped) | **No** — at most a logged consideration |

---

## 4. The Labeling Discipline for Tier C

A Tier-C signal is never surfaced raw. Every Tier-C item must carry five things — if any is missing, it is not surfaced:

1. **Explicit tier stamp** — "Industry signal — not specific to your deal." Visually and structurally distinct from Tier A/B, so a participant can never mistake speculation for fact.
2. **Provenance** — named source plus date. "*Canadian Shipper*, June 2026" carries weight; "sources say" carries a warning, not a recommendation. **No date, no surface** — these decay fast, and a six-month-old rumor is noise.
3. **Competing interpretations, not a conclusion** — present "could mean X, Y, or Z," never the single reading. This is the line that separates a heads-up from a manipulation.
4. **Deal-dimension tag** — surface only if the signal plausibly touches a dimension in *this* deal's schema (logistics / lead-time, in the truckers case). An untagged signal is just a news ticker; the tag is what makes it relevant to *this* participant.
5. **Question framing** — cast as an inquiry, not a term: "Worth confirming before you commit: is your rigging/transport locked?" — not "Transport is scarce."

**The governing rule:** *Speculative signals inform questions, never terms.*

---

## 5. Why the Discipline Is Structural, Not Cosmetic

The risk in Tier C is not incidental — it is built into the nature of the evidence:

- **Multi-interpretation signals mislead if collapsed to one reading.** The truckers example has three incompatible readings implying different actions. Present it as a fact and you manufacture either false confidence or a false alarm.
- **Ambient FUD is weaponizable.** A signal feed is a lever someone — a counterparty, or a careless operator — could pull to nudge a reveal/no-reveal. Provenance and competing-interpretation framing are what blunt that lever.
- **Duty of care cuts both ways.** Under the AI advisor's duty-of-care posture (see [deal framework taxonomy §2, Scenario 2](deal-framework-taxonomy.md#scenario-2-dominant-party-terms)), surfacing a relevant, well-sourced heads-up is good stewardship; surfacing unvetted rumor that spooks a party is a liability. The five-item bar is the quality gate that keeps the feature on the right side of that line.

---

## 6. Architectural Placement

| Layer | Tier A | Tier B | Tier C |
|---|---|---|---|
| **Match report / Screen 4 dashboard** | Match facts | "Market conditions" line | "Industry signal" line (stamped) |
| **Deal Brief** | Provenance parameters | Sometimes (named index) | **No** — logged consideration at most |
| **CommonContext reference library** | N/A | Confirmed reference data | **Separate content class — never promotable** |

### CommonContext handling

If the platform ingests trade press, it must be a **distinct content class** with mandatory `source`, `date`, and `confidence` fields, and it must **never** be promotable into the authoritative reference library where GAFTA / INCOTERMS / regulatory text lives. Different shelf, clearly marked. The authoritative library is the foundation of the Deal Brief's legibility; ambient signal poisons that if the two are allowed to mix.

A suggested ingestion shape:

```yaml
industry_signal:
  tier: "C"
  source: "Canadian Shipper"          # named publication, or "unattributed" (lowers confidence)
  date: "2026-06-18"                   # required — no date, no surface
  confidence: "low"                    # low | speculative
  deal_dimension: "logistics"          # must map to a dimension in the active deal schema
  raw: "Sources report difficulty scheduling heavy-haul truckers willing to rig and transport big equipment."
  interpretations:                     # >= 2 required
    - "Haulers have exited the heavy-haul segment — capacity down."
    - "Demand for heavy-haul has spiked — capacity unchanged, competition up."
    - "Tighter hours-of-service limits have reduced effective hauler availability."
  prompt: "Worth confirming before you commit: is your rigging and transport locked?"
```

---

## 7. Source Types: Participant Profiles and Sponsored Content

The three tiers grade a *claim* by relevance × reliability. But some trade-press content arrives as a **bundle of mixed claims about a named entity** — most commonly the *participant profile*: a story (sometimes editorial, often paid) that profiles a specific company, shop, or executive. These do not form a fourth tier. They are a **source format**, and the right model is a second axis crossed with the tiers above.

### 7.1 Why a profile is not a tier

A profile story typically contains all three tiers at once:

- **Tier-A-like nuggets** — checkable facts: "installed a new five-axis cell," "achieved AS9100 certification," "opened a Thunder Bay terminal." Potentially directly deal-relevant.
- **Tier-C-like soft signals** — growth claims, market positioning, stated intent.
- **Pure puffery** — reputation laundering with no evidentiary value.

So the correct operation is **decompose, then route**: split the profile into atomic claims and send each to the tier it actually belongs in. The profile itself is a delivery vehicle, not an evidence grade.

### 7.2 The sponsorship flag (mandatory, conservative default)

Many participant profiles are paid — advertorial, "advertising feature," sponsored vendor profiles, award puff. By construction, a self-paid profile is the participant's *preferred self-image*. That bias must travel with every claim extracted from it.

- **Source provenance is a mandatory, non-strippable attribute:** `editorial | sponsored | self_published | unknown`.
- **`unknown` defaults to `sponsored`** — the same conservative spirit as the Tier-C "no date, no surface" gate. If earned editorial status can't be established, treat the content as promotional.

### 7.3 Verifiable nuggets are leads, not evidence

A checkable claim inside a profile ("new five-axis cell") may **graduate to Tier A or B only after independent confirmation** against the reference library or an external registry. Until confirmed, it sits at **Tier C** with an added `self_interested_source` flag. The profile tells you where to look; it is not itself the proof.

### 7.4 The unverified remainder is still useful: stated positioning

Even when nothing in a profile can be verified, the profile reveals **what the participant wants the market to believe** — intent and positioning data with real value, sometimes as a *contrarian tell* (a shop shouting loudest about a capability is often the one it is trying to fill). Log this as **"stated positioning — self-asserted,"** never as fact. This is the role that is otherwise hard to place: it is not market intelligence, it is **counterparty self-presentation**.

### 7.5 The confidentiality gate (unique to profiles)

Because a profile names a *participant*, and that participant may be the counterparty in an active, pre-reveal match, surfacing it in-platform brushes against the no-disclosure thesis. Showing Seller a glowing profile of Buyer before reveal leaks identity-adjacent information and biases the reveal decision.

- **General profiles** (non-counterparties) may appear on the dashboard, decomposed and routed as above.
- **Profile material about a matched-but-not-yet-revealed counterparty is withheld or abstracted until reveal.**

### 7.6 Summary: the source-type axis

| Attribute | Values | Rule |
|---|---|---|
| **Source provenance** | `editorial \| sponsored \| self_published \| unknown` | Mandatory, non-strippable; `unknown` → treat as `sponsored` |
| **Claim routing** | Each atomic claim → Tier A / B / C | Decompose the bundle; never ingest a profile as a single "fact" |
| **Verifiable nugget** | Tier C + `self_interested_source` until confirmed | Graduates to A/B only on independent confirmation |
| **Unverified remainder** | "Stated positioning — self-asserted" | Intent signal, sometimes contrarian; never recorded as fact |
| **Counterparty gate** | Withhold / abstract pre-reveal | Protects the confidentiality thesis |

A suggested ingestion shape for a profile-derived claim:

```yaml
profile_claim:
  source: "Modern Machine Shop"
  source_provenance: "sponsored"        # editorial | sponsored | self_published | unknown(->sponsored)
  date: "2026-05-30"
  subject: "Meridian Precision"         # the named entity
  is_counterparty: false                # true -> gate until reveal
  claim: "Installed a new Makino five-axis machining cell."
  routed_tier: "C"                      # until confirmed; then A/B
  flags: ["self_interested_source"]
  verification:
    status: "unconfirmed"               # unconfirmed | confirmed | refuted
    method: null                        # e.g., "reference_library", "registry", "site_visit"
  positioning: "Signalling investment in high-precision five-axis capacity."
```

The one rule this source type adds that the tiers alone do not carry: **self-interested provenance is never strippable, and counterparty self-presentation is confidentiality-sensitive.**

### 7.7 A different job: profiles as synthesis input

Everything above concerns the **live decision** — a real participant deciding whether to reveal and deal. Participant profiles have a *second*, unrelated use as input to **ClientSynth**, where they seed *edge-case test fixtures* for exercising the digital twin. That job inverts the bias logic (an outlier is a contaminant for a decision but the deliverable for test coverage), so it is handled separately in **ClientSynth's `EDGE_CASE_SYNTHESIS.md`**. The two documents are deliberately split: this one is deal *intelligence*; that one is population *synthesis*.

---

## 8. Verdict

Include Tier C — but quarantine it. It earns its place precisely because thin markets have no ticker, and a well-labeled heads-up is exactly the situational awareness the platform promises its participants. It stays safe only if every Tier-C item is sourced, dated, tagged to a deal dimension, presented with competing interpretations, and structurally walled off from the Deal Brief.

The one rule that governs all of it: **speculative signals inform questions, never terms.**

---

## 9. What This Does NOT Resolve

1. **The trade-press ingestion pipeline.** *How* signals are sourced, deduplicated, and aged out is a CommonContext implementation concern, not specified here.
2. **Confidence scoring.** This document specifies that Tier C carries a low/speculative confidence flag, but not how confidence is computed from source reputation, corroboration count, or recency.
3. **Per-vertical signal relevance.** Which trade-press sources are credible, and which deal dimensions are signal-sensitive, varies by vertical and belongs in each vertical's domain schema.
4. **Decay policy.** The principle ("rumor ages fast") is stated; the concrete time-to-live per signal class is left to implementation.
5. **Profile decomposition mechanics.** *How* a profile bundle is split into atomic claims, and how sponsorship status is detected (label parsing, publisher heuristics, disclosure scanning), is an implementation concern.
6. **Verification methods.** The path by which a profile-derived nugget graduates from Tier C to A/B (registry lookups, reference-library cross-check, participant confirmation) is left to implementation.
