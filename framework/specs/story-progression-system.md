---
title: 'The Story Progression System'
status: canonical
category: specs
owner: Mustafa Uzumeri
updated: '2026-07-10'
summary: 'Deal-assembly design — building the Deal Brief through witnessed milestones (the Mode-2 deal machinery).'
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# The Story Progression System — Building the Deal Brief by Witnessed Milestones

> **Date:** 2026-07-10
> **Status:** Adopted design direction for the Cosolvent deal-assembly layer
> **Audience:** the engineering team implementing the Mode-2 deal machinery. This document is
> self-contained: it defines every term it uses and assumes no prior conversation.
> **Companion documents:**
> the Mode 2 gap worklist (not yet published) — the engineering worklist (r2, adopted) that
> maps this design onto the existing GAP numbers;
> a manual-impact note (not published) — the changes this
> design requires in the Mode-1 and Mode-2 admin manuals (both not yet published);
> the Content Match Story concept document (`ContentMatchStory.md`, not published) — the
> concept this design extends.

---

## 1. The one-paragraph summary

Between "the platform found a match" and "the parties walk away with a Deal Brief," Cosolvent
currently has no mechanism — a match leads to a free-form conversation, and the Deal Brief was
planned as a document generated at the end. The Story Progression System replaces that missing
middle. The deal is represented as a **chain of story versions** — successive drafts of the
Content Match Story, each describing where the parties currently stand. Parties respond to each
version with one simple act: *"I have read this and I have nothing to add or correct at this
time."* A version that every required party has read and acknowledged, with no corrections,
becomes a **milestone**. Milestones accumulate detail until one of them is complete enough to
satisfy the deal-instrument template — that milestone, acknowledged by everyone, **is** the
final Deal Brief. There is no separate negotiation protocol, no offer/accept mechanism, and no
signing ceremony: one primitive (acknowledge a story version), applied repeatedly, carries the
deal from first anonymous match to finished handoff document.

The design motto, from which everything else follows:

> **A milestone is not a version the platform published; it is a version the parties have
> jointly witnessed.**

---

## 2. Why not a negotiation protocol?

An earlier design sketch modeled deal assembly as a contract-style negotiation state machine:
OFFER → COUNTER → ACCEPT/REJECT, with WAIT and timeout states. We rejected it for four reasons.
Understanding *why* will keep the implementation honest:

1. **"Accept" is a commitment act; we need an epistemic act.** In contract negotiation,
   *accept* means "I am now bound." The platform's entire legal posture is that the Deal Brief
   is a **non-contract** handoff document (whitepaper Ch. 33). A formalized offer-and-acceptance
   protocol with dual sign-off starts to look like contract formation, which in some
   jurisdictions could create binding obligations the platform explicitly disclaims. Our act
   means something different: *"this account of where we stand is accurate."* That is an
   assertion about a document, not a commitment to a deal.

2. **The contract axiom is too strong here.** Contract negotiation runs on "nothing is agreed
   until everything is agreed" — the axiom protects parties from partial *commitment*. Because
   acknowledgment does not commit anyone, we only need a weakened form: milestones settle the
   *shared account* progressively, and any settled point can be reopened later. Acknowledging
   milestone 3 never stops a party from revisiting the same matter at milestone 5.

3. **Turn-taking is the wrong shape.** Real deal conversations are not alternating offers;
   questions, answers, and partial concessions interleave. Cosolvent already has a working
   conversations module for the free-form exchange. The state machine should not model
   communication — only the ratchet of shared understanding.

4. **A bilateral OFFER/COUNTER machine cannot admit a third party mid-deal.** Facilitators
   (inspectors, logistics, QMS providers) join deals midway in every story. A version/
   acknowledgment model handles this naturally: joining a deal and progressing a deal are the
   *same operation* — read the current milestone and respond to it.

What we **kept** from the negotiation sketch: the recognition that the process needs explicit
states, that delay/dormancy is a real state (not a failure), and — the most important carryover
— that **story versions must be versioned in alignment with participant engagement**, not with
editorial edits. A new version exists whenever the platform composes one; a new *milestone*
exists if and only if the parties have engaged with it.

This design also **supersedes two properties of the original Content Match Story concept**
(`ContentMatchStory.md`). First, the story is no longer *delivered optionally*: the story chain
is the deal record itself, and responding to versions is how a deal progresses, so there is no
"proceed without it" path — a party who never engages with the story never reaches a milestone.
Second, the story is no longer addressed to a *match pair*: party sets are n-ary, and
facilitators join mid-deal (§7). The concept doc's three-stage delivery model carries over
intact as the disclosure levels (§6), and its travel requirements carry over as composition
requirements (§8).

---

## 3. Core concepts and definitions

Read these definitions carefully; the rest of the document uses them exactly.

| Term | Definition |
|---|---|
| **Deal** | The collaborative record connecting a set of parties who are exploring or assembling a transaction (the GAP-4 entity). One deal owns one story chain. |
| **Party** | A participant attached to a deal, in a role: `principal` (the transacting sides) or `facilitator` (inspector, broker, QMS provider…). Parties can join and exit while the deal is open. |
| **Story version** | One composed draft of the Content Match Story for this deal: a narrative plus a structured snapshot of the deal parameters as currently understood. Versions form an ordered chain; each is immutable once published and identified by a content hash. |
| **Required-acknowledger set** | An explicit field on every story version: the list of parties whose acknowledgment this version needs. Not a convention — a stored field. |
| **Response** | A party's reaction to a published version. Exactly three kinds exist: `acknowledge`, `annotate`, `correct` (§5). |
| **Acknowledgment** | The response meaning *"I have read this and I have nothing to add or correct at this time."* It is version-pinned (it references one specific content hash) and explicitly non-binding. |
| **Milestone** | A story version that every party in its required-acknowledger set has acknowledged, with no unresolved corrections, within the acknowledgment window. Milestones are the only versions that leave the platform. |
| **Acknowledgment window** | A per-vertical configured duration. A version not fully acknowledged within it goes `stale` (dormant), it does not die. |
| **Consent** | The *other* primitive: an authorization act. Consent governs what a story may reveal and who may read it (disclosure level advances, Loop-3 attribute consent, audience expansion when a party joins). Acknowledgment answers "is this accurate?"; consent answers "may this be shown?" Never conflate them. |
| **Disclosure level** | A property of each version: `anonymous` (Stage 1 of the Content Match Story), `named` (Stage 2), `deal_context` (Stage 3). Advancing the level requires consent from every principal. |
| **Deal Brief** | The final deliverable: the first milestone whose structured snapshot validates as complete against the vertical's `deal_brief_template.yaml` for the chosen deal instrument, acknowledged by all parties. It is a rendering of that milestone, not a separately assembled document. |
| **Reopen** | A first-class act by which any party flags a previously-settled matter for revision. Produces a new version; never rewrites an old one. |

---

## 4. The two primitives

Everything a participant can do to the story chain reduces to two acts:

**ACKNOWLEDGE (epistemic — "is this account accurate?")**
The participant asserts they have read a specific version and have nothing to add or correct
at this time. Properties the implementation must preserve:

- **Version-pinned.** The acknowledgment stores the content hash of the version read. A party
  can never "acknowledge" a moving target; if the version changes, prior acknowledgments do not
  carry over.
- **Cheap.** One click plus the standard wording. If acknowledging is expensive, the system
  inherits the deliberation-stall pathology it is designed to cure (§8).
- **Non-binding, and it says so.** The acknowledgment screen carries the wording and an
  explicit disclaimer every time — not only in the document footer. Suggested UI copy:
  *"I have read this summary and I have nothing to add or correct at this time. This is not an
  agreement to any terms and does not create any obligation."*
- **An assertion, not a verified fact.** The platform can verify a page was opened, not that it
  was understood. Record and display exactly what is true: *"Acknowledged by [party] on
  [date]."* Never claim "verified read."

**CONSENT (authorization — "may this be shown, and to whom?")**
The participant authorizes a disclosure. Three occasions:

1. **Disclosure-level advance** — mutual opt-in to move from `anonymous` to `named` versions
   (this *is* the GAP-6 identity-reveal protocol, expressed in this system's terms).
2. **Attribute consent (Loop-3)** — before any non-shareable attribute (a pricing floor, a
   utilization figure) appears in a version's content, its owner consents. Because every
   version has a defined audience, Loop-3 runs **per version**, not once per deal.
3. **Audience expansion** — when a party joins a deal (§7), the existing milestone's content
   acquires a new reader. Every existing party whose protected content appears in that
   milestone must re-consent to the expanded audience before the joiner sees it.

Structural acts (publish a version, join, exit, reopen, revive) exist too, but they are either
platform-driven or administrative; the *participant-facing* surface is just these two.

---

## 5. Responding to a version: acknowledge / annotate / correct

"Nothing to add or correct" bundles two different situations, and only one of them should stop
progress. The response model separates them:

| Response | Meaning | Effect on milestone status | Effect on next version |
|---|---|---|---|
| `acknowledge` | "Accurate as far as it goes." | Counts toward the milestone. | None. |
| `annotate` | "Accurate — **and** here is more information / a proposal for the next round." | **Counts toward the milestone.** | Annotation content is queued as input to the next version. |
| `correct` | "This misstates something." | **Blocks** the milestone. | The correction (plus any resulting profile/deal-data updates) feeds composition of a replacement version. |

Design rationale: if additions blocked milestones, parties in a live deal — who always have
more to say — would make milestones vanishingly rare. Only *inaccuracy* blocks. This is the
mechanism that keeps the ratchet moving while preserving the rule "a milestone is uncorrected."

**Corrections reuse the Loop-1 machinery.** A `correct` response is structurally identical to
the Loop-1 clarify loop (GAP-12): new information arrives from a participant → structured data
updates → dependent artifacts recompose. Implement the correction pathway as a caller of the
same update-and-recompose path, not as a parallel mechanism.

What negotiation looks like in this model: a party who wants different terms does not send a
COUNTER-offer; they `annotate` the current version ("we would need the rental to include an
operator") or discuss it in the attached conversation. The platform composes the next version
incorporating the annotations, and the cycle repeats. The *conversation* (already-built module)
carries the talk; the *story chain* carries only the settled account.

---

## 6. The version lifecycle

Each version moves through a small state machine:

```mermaid
flowchart LR
    D[draft] --> P[published<br/>awaiting responses]
    P -->|all required parties acknowledged,<br/>no corrections, within window| M((milestone))
    P -->|correction received| B[blocked]
    P -->|window expires<br/>without full acknowledgment| S[stale / dormant]
    S -->|revive| P
    B --> N[next version composed]
    M -->|annotations, reopen,<br/>or new information| N
    N --> D
    style M fill:#C8E6C9
```

Notes:

- **`stale` is dormancy, not death.** In a thin market, counterparties are rare — the entire
  platform premise. Hard-killing a viable deal because an approver sat on a version for three
  weeks would destroy exactly the asset the platform exists to conserve. A stale version can be
  revived (re-published, or simply re-notified) at any time while the deal is open. There is no
  timeout-to-quit transition anywhere in this system.
- **A blocked version is never edited; it is superseded.** Versions are immutable. The
  correction produces a *new* version; the blocked one stays in the chain as working history.
- **A party exiting can unblock a stalled version.** Exit removes the party from
  required-acknowledger sets going forward. If they were the only missing acknowledger, the
  version may complete its milestone with the remaining set (the platform should recompute and,
  if the content referenced the departed party materially, compose a fresh version instead).
- **Milestones supersede.** The current milestone is the deal's authoritative shared account.
  Older milestones remain stored (they are the provenance trail, §9) but are never the artifact
  anyone reads or forwards.

At the **deal** level, disclosure advances monotonically through the Content Match Story's
three stages, driven by consent:

```mermaid
flowchart LR
    MA[match proposed] --> A1[anonymous versions<br/>Stage 1]
    A1 -->|first anonymous milestone +<br/>mutual reveal consent| NM[named versions<br/>Stage 2]
    NM -->|parties engage on terms| DC[deal-context versions<br/>Stage 3]
    DC -->|milestone passes<br/>template completeness| FB((final Deal Brief))
    FB --> HO[handoff]
    style FB fill:#C8E6C9
```

Dormancy applies as an overlay at every stage; `closed` (all principals exited) is the only
terminal deal state besides handoff.

---

## 7. Parties joining and leaving

This is where the version/acknowledgment model earns its keep over any bilateral protocol.

**Joining** (e.g., a facilitator slot fires — GAP-7 — and a CWB-certified inspector accepts):

1. The joiner is added to the deal's party set, and to the required-acknowledger set of all
   *future* versions.
2. **Consent re-run:** the current milestone was composed for a smaller audience. Before the
   joiner reads it, every existing party whose Loop-3-protected content appears in it must
   consent to the expanded audience. If any party declines, the platform composes a fresh
   version with that content removed — **for everyone**. There is exactly one canonical content
   per version; we deliberately do not fork per-reader variants (per-reader forks make
   "milestone" ambiguous and multiply the privacy surface).
3. The joiner reads the current milestone and responds like any other party: `acknowledge`
   brings them fully aboard; `correct` or `annotate` feeds the next version. **Onboarding a
   late joiner is not a special flow — it is the standard response flow.**

Late joiners read **only the current milestone**, never the chain history. Two reasons: the
current milestone is by definition the complete settled account (that is what a fold is for),
and the *trajectory* between milestones reveals concession patterns ("they came down 20%
between versions 2 and 4") that no party consented to expose.

**Exiting:** removal from the party set and from future acknowledger sets. Existing
acknowledgments by the departed party remain on record (history is immutable). If all
principals exit, the deal closes; a facilitator exiting merely reopens their slot.

---

## 8. The invisible audience, and why milestones exist at all

`ContentMatchStory.md` §"The Story Must Travel" establishes that the person a story most needs
to convince is usually someone the platform never sees: the approver, budget-holder, or risk
officer behind the visible counterparty. Group deliberation is the largest source of deal
stall, because *withholding assent is cheaper than granting it*.

Milestones are this system's answer, in two directions:

- **The milestone is the forwardable artifact.** It is self-contained, consent-cleared for its
  audience, and describes the current settled state — exactly the document a champion carries
  into a room the platform never enters. Interim versions, annotations, corrections, and diffs
  are working material and **never leave the platform**. Export, print, and share functions
  exist only on milestones.
- **The stall between versions is the distribution window, not dead time.** When a version sits
  `published` awaiting acknowledgments, that is typically *because* someone is circulating the
  previous milestone internally. Design the notification cadence with this in mind: gentle
  reminders, and (per-vertical config) visibility of pending status to the other parties
  ("waiting on 1 of 3 parties since Tuesday"). Pending-visibility is a social-pressure lever —
  effective, but it can feel coercive, so it ships **off by default** and is a deliberate
  per-vertical choice.

And note the reflexive risk: by requiring universal acknowledgment, milestones inherit the same
withholding-is-cheap pathology they mitigate. The countermeasures are already in the design —
acknowledgment is one click, explicitly non-binding, revisitable ("at this time"), additions
never block, windows lead to dormancy rather than death, and the milestone story itself gives
the champion the material to win the internal argument quickly.

**Composition requirements (the travel test).** Because milestones are forwardable, every
version the composer produces must satisfy the four travel properties defined in
`ContentMatchStory.md` §"The Story Must Travel":

- **Self-contained** — legible cold, by a reader with no prior context and no relationship to
  either party; assume the most important reader was never briefed.
- **Skeptic-addressed** — the version surfaces and answers the most likely objection rather
  than only making the affirmative case.
- **Evidence-weighted** — key claims rest on the highest grade of corroborated evidence
  available, graded per [`evidence-relevance-tiers.md`](evidence-relevance-tiers.md): Tier A
  (deal-specific facts) anchors the case and flows into the Deal Brief's provenance; Tier B
  (confirmed market conditions) may inform parameters; **Tier C (speculative signals) never
  appears in a version's content** — it is dashboard material, consistent with that document's
  rule that it never enters the Deal Brief. Graded evidence is therefore a **composition
  input** alongside profiles and the knowledge pack, not a stylistic afterthought — a party's
  self-asserted qualities carry little weight with a resistant approver.
- **Forwarding-safe** — accurate and non-damaging when read out of context, revealing nothing
  beyond the version's disclosure level and consent state.

Of the four, only forwarding-safety is enforced mechanically (by the consent engine, GAP-13);
the other three are obligations on the composer and its prompts, tested against the concept
doc's failure-mode list (the generic story, the insider story, the unverifiable-claim story…).
The practical test carries over verbatim: would this version still make its case if the person
it most needs to convince never spoke to anyone involved?

---

## 9. The final Deal Brief

"Both parties sign off on the final and sufficient deal brief" gets a fully mechanical
definition:

- **Sufficient** = the version's structured snapshot validates against the vertical's
  `deal_brief_template.yaml`: every field the chosen deal instrument requires (instrument type,
  parties and roles, scope, dates, rates or rate structure, facilitator confirmations,
  escape-hatch references…) is present. The template is thus a *guard*: the platform only
  offers the "final acknowledgment" action on a template-complete version. Until then, the UI
  shows what is missing — which is itself useful ("the brief still needs a delivery window").
- **Final** = that template-complete version reaches milestone status: all parties acknowledge
  it, under the standard non-binding wording plus a final-milestone variant, e.g. *"I have read
  this Deal Brief and it accurately captures our shared intent. It is a summary for our own
  use, not a contract."*

The Deal Brief document (GAP-5) is then a **rendering** of that milestone — narrative +
structured parameters + the value-drivers section surfacing knowledge-pack content (rate
benchmarks, disclosure templates, escape hatches). Its **provenance header comes free**: the
milestone chain *is* the provenance — which scenario/framework the deal started from, which
milestones settled which parameters, who acknowledged what and when.

---

## 10. Worked example (capacity-exchange vertical, Canada-scoped)

*All names and firms below are illustrative synthetic personas.*

**Cast:** NorthBay Aerostructures (Waterloo, ON) — buyer needing Ti-6Al-4V 5-axis capacity.
Lakemount Precision (Hamilton, ON) — supplier with an idle night shift. Later: an independent
CWB-certified inspector (facilitator).

1. **v1, `anonymous`.** The matcher pairs them. The platform composes the Stage-1 story: "A
   Waterloo-area buyer needs recurring 5-axis titanium work… a Hamilton facility with
   documented Ti-6Al-4V experience has unused evening capacity…" Required acknowledgers: both
   principals (presented anonymously to each other). Both `acknowledge` → **Milestone M1.**
2. **Reveal.** Both principals give reveal consent (a *consent* act, not an acknowledgment).
   Disclosure level advances to `named`.
3. **v2, `named`.** The story is recomposed with identities, specific capabilities, and a
   sketch of a capacity-rental arrangement. Lakemount responds `correct`: the story overstates
   their working envelope (their machine takes 800 mm parts, not 1200 mm). v2 is **blocked**.
4. **v3.** Composed from the correction (which also updated Lakemount's profile via the
   Loop-1 path). NorthBay `annotate`s: acknowledges accuracy, adds that they would need the
   rental to include Lakemount's operator. Both effective acknowledgments in place, no
   corrections → **Milestone M2.** NorthBay's champion exports M2 and forwards it to their VP
   Operations — the invisible audience. Four days pass; v-next sits waiting. This is the
   distribution window, not a failure.
5. **Facilitator joins.** The deal type's facilitator slot fires (first-article inspection
   required) and a CWB-certified inspector is injected: added to the party set and to the
   required-acknowledger set of every *future* version. **Consent re-run before the inspector
   reads anything:** Lakemount's shift-utilization figure appears in M2's content; Lakemount
   consents to the expanded audience. The inspector then reads current milestone M2 — only the
   milestone, never the chain history.
6. **v4, `deal_context`.** Composed with the operator-included `capacity_rental` instrument
   and a draft schedule; required acknowledgers: all three parties. Both principals
   `acknowledge`; the inspector responds `annotate` (accurate — and adds the first-article
   inspection lead time). Annotations count toward the milestone (§5): three effective
   acknowledgments, no corrections → **Milestone M3.** The inspection lead time queues as
   input to the next version.
7. **v5.** Composed from the annotation; the snapshot now validates against
   `deal_brief_template.yaml` for `capacity_rental`, so the final-acknowledgment action
   unlocks. All three parties acknowledge under the final-milestone wording → **Milestone M4,
   the Deal Brief.** Rendered with the value-drivers section ("comparable Ti-6Al-4V work in
   Ontario runs $185–$280/hr…") and the provenance header derived from the full milestone
   chain M1→M4. The parties take it to their own lawyers and paper the actual contract
   off-platform — the platform's job is done.

Total participant-facing mechanics used: acknowledge, annotate, correct, two consents. Nothing
else.

---

## 11. Engineering sketch

This section is orientation, not a spec; the module-level detail belongs in the GAP work
(see the Mode 2 gap worklist, not yet published).

**Data model (indicative):**

- `deal` — id, vertical/config ref, instrument, deal-level state, framework provenance.
- `deal_party` — deal id, participant id, role (`principal`/`facilitator`), joined/exited
  markers (which version-seq they joined/left at), status.
- `story_version` — deal id, sequence number, disclosure level, immutable content (narrative +
  structured parameter snapshot), content hash, required-acknowledger set, composed-from inputs
  (previous version, annotations, corrections, profile/knowledge updates, graded evidence
  references — Tier A/B only, per §8), state
  (`draft`/`published`/`milestone`/`blocked`/`stale`/`superseded`), template-completeness
  result (pass/fail + missing fields).
- `version_response` — version id, party id, type (`acknowledge`/`annotate`/`correct`),
  payload, timestamp. Acknowledge rows store the content hash they were shown.
- `consent_record` — party id, deal id, scope (attribute / disclosure level / audience
  expansion), what it authorizes, timestamp.

Event-sourced in spirit: the response and consent records are the source of truth; version and
deal states are computed (and cached) from them. Never store "is milestone" as a mutable flag
detached from the responses that justify it.

**Config surface** (per vertical, in `marketplace.yaml`, compiled like everything else):

```yaml
story_progression:
  acknowledgment_window: 14d        # published → stale
  pending_visibility: off           # show "waiting on party X" to others (off by default)
  reminder_cadence: [3d, 7d]
  disclosure_levels: [anonymous, named, deal_context]
  final_wording_key: brief_signoff  # copy-file key for the non-binding final text
```

**Hard rules for the implementation (the integrity list):**

1. Versions are immutable; correction supersedes, never edits.
2. Acknowledgments are version-hash-pinned.
3. Milestone status is derivable from responses; no free-standing flag.
4. Only milestones are exportable; no API path returns interim versions, diffs, annotations, or
   corrections to anyone but the deal's current parties.
5. Every version's content passes consent checks **for its audience** before publication;
   audience expansion re-runs consent before the new reader sees anything.
6. One canonical content per version — no per-reader forks.
7. Non-binding wording appears on the acknowledgment surface itself, every time.
8. No timeout ever closes a deal; staleness is always revivable while the deal is open.

**Mode note (important for planning):** the acknowledgment lifecycle spans days and real
parties — it is inherently **stateful**. Mode 2 as defined is stateless (sessions discarded),
so a Mode-2 demo can only *dramatize* the progression within a session (scripted synthetic
counterparty responses, or a cached milestone sequence in Mode 1 — the same way Loop-1 is
dramatized with before/after state pairs). The full asynchronous behavior becomes live in
Mode 3 (`DEMO_MODE=full`). Build the engine features once; stage them per mode.

---

## 12. Glossary (quick reference)

- **Acknowledge** — "I have read this and have nothing to add or correct at this time."
  Non-binding, version-pinned, counts toward milestone.
- **Annotate** — acknowledge + contribute input for the next version. Counts toward milestone.
- **Correct** — "this misstates something." Blocks the milestone; triggers a superseding
  version via the Loop-1 update path.
- **Consent** — authorization to disclose: reveal identities, include a protected attribute,
  or expand the audience. Distinct from acknowledgment.
- **Milestone** — a version acknowledged by its full required-acknowledger set, uncorrected,
  within the window. The only exportable artifact. Supersedes prior milestones.
- **Deal Brief** — the rendering of the first template-complete milestone acknowledged by all
  parties under the final non-binding wording.
- **Reopen** — flag a settled matter for revision; produces a new version.
- **Stale/dormant** — awaiting acknowledgments past the window; revivable, never fatal.
