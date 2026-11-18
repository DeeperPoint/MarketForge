---
title: Deal Framework Taxonomy — How Deals Actually Start
status: draft
category: specs
owner: Mustafa Uzumeri
updated: '2026-07-14'
summary: Five-scenario taxonomy of how deals start (standard contracts, dominant-party,
  no-framework, regulatory, precedent).
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# Deal Framework Taxonomy — How Deals Actually Start

> **Date:** February 22, 2026
> **Status:** Design direction — pending validation through prototype runs
> **Context:** This document replaces the previous "deferred" framing of deal negotiation (Appendix A of the earlier Forge roadmap, `ForgeRoadMap.md`, which is not published). It proposes a taxonomy of deal-making scenarios that determines what the platform needs to build — and, equally important, what it does not.
> **Related artifacts:** `DealStateDiagram.mmd`, the earlier deal state machine (not published; what it contained is described in §1 and §4.6, and it is preserved for Scenario 3 reference)

---

## 1. The Reframing

The previous design effort (see `DealStateDiagram.mmd`) asked: **"How does the platform negotiate deals?"** This led to a sophisticated multi-level state machine with issue-level bilateral bargaining, deal-level aggregation, agent integration, and facilitator role slot management.

That state machine was deferred because three questions could not be answered:

1. What does "negotiation" mean on this platform?
2. How much deal structure should the platform impose?
3. What is the relationship between negotiation and the Deal Brief?

This document proposes a different starting question: **"What is the deal's starting point?"**

The answer varies by market vertical, by participant power dynamics, and by the maturity of the trading relationship. But it falls into a small number of recognizable scenarios — and each scenario implies a very different platform role.

---

## 2. The Five Scenarios

### Scenario 1: Industry-Standard Framework

**Description:** A credible third-party deal framework exists that both parties will accept as the starting point. The framework is published by a recognized trade body or industry association.

**Examples:**
- **GAFTA contracts** (Grain and Feed Trade Association) — Contract No. 100 (CIF terms), No. 64 (FOB terms), No. 78 (soybean meal)
- **INCOTERMS** (ICC) — standard trade terms defining responsibilities for shipping, insurance, and risk transfer
- **ISDA Master Agreement** (financial derivatives)
- **FIDIC contracts** (international construction)
- **NEC contracts** (engineering and construction, UK-originated)
- **Organic/Fair Trade certification contracts** — standardized terms required by certification bodies

**What both parties bring:** Familiarity with the framework, willingness to use it as a base, knowledge of which clauses are typically negotiated vs. accepted as-is.

**What the platform needs to do:**
1. **Identify** that this framework is the appropriate starting point (from the domain schema — configured during marketplace setup)
2. **Surface** the relevant contract template from the reference library (this is exactly what CommonContext ingests)
3. Help the parties **fill in the blanks** — the specific parameters of *this* deal against the standard template (quantity, price, delivery date, shipping terms, named ports)
4. **Record departures** — where the parties agree to deviate from the standard ("Clause 14 modified: payment terms changed from CAD to 60-day letter of credit")

**What the Deal Brief becomes:** "GAFTA Contract No. 100 as base framework. Parameters: [filled-in values]. Departures from standard: [list]. Additional terms agreed: [list]." This is compact, auditable, and immediately legible to any downstream actor (bank, lawyer, freight forwarder) who works in the grain trade.

**Negotiation intensity:** Low — most terms are preset by the framework. Negotiation focuses on the commercial parameters (price, volume, timing) and any departures from standard clauses.

---

### Scenario 2: Dominant-Party Terms

**Description:** One party — typically a large buyer — imposes their standard terms and conditions as the deal framework. The other party either accepts the framework or walks away. Negotiation, to the extent it occurs, is limited to commercial parameters (price, volume, delivery schedule) within the imposed legal structure.

**Examples:**
- Large European flour mills purchasing from developing-country cooperatives
- Supermarket procurement terms imposed on agricultural suppliers
- Large manufacturer's standard Purchase Order terms for raw materials
- Multinational's standard supplier agreements

**Power dynamics:** Asymmetric. The larger party has established terms, legal review processes, and institutional inertia. The smaller party has limited ability to negotiate the legal framework, even if the commercial terms are flexible.

**What the platform needs to do:**
1. **Receive** the dominant party's standard terms (as a document uploaded to the reference library)
2. **Help the smaller party understand what they're agreeing to** — AI-assisted explanation of PO terms in plain language, highlighting unusual or onerous clauses relative to industry norms
3. **Distinguish fixed vs. negotiable terms** — the Deal Brief records which terms were imposed and which were agreed bilaterally
4. **Exercise a duty of care** — the marketplace has an interest in deals that close successfully and in maintaining the trust of both participants. If terms are predatory or unusual, the AI advisor should flag this. This aligns with the whitepaper's trust-building function.

**What the Deal Brief becomes:** "[Buyer Name] Standard Purchase Order Terms, Revision [date], as base framework. Commercial parameters agreed: [list]. Terms flagged for attention: [list]. Smaller party acknowledged acceptance of standard terms on [date]."

**Negotiation intensity:** Low to Medium — the legal framework is fixed, but commercial terms (price, volume, timing) are typically negotiable.

---

### Scenario 3: No Existing Framework

**Description:** No industry body has standardized the deal structure. No party is large enough to impose their terms. The parties must build the deal framework from scratch.

**Examples:**
- Specialty foods where no trade association exists
- Cross-sector deals (a tech company buying raw materials from an artisanal cooperative)
- Emerging markets where formalization hasn't happened yet
- Novel product categories
- Service-oriented marketplaces (mental health coordination, educational partnerships, art transactions)

**What the platform needs to do:** The most — and this is where the previously designed state machine (`DealStateDiagram.mmd`) may eventually become relevant:

1. **Generate a draft deal framework** from analogous deals in the reference library — "No standard exists for this exact transaction, but here's a structure adapted from [similar vertical] with modifications for your circumstances"
2. **Guide the parties through what needs to be agreed** — a checklist of deal dimensions (price, quantity, quality, timing, payment, liability, dispute resolution, force majeure) derived from the domain schema
3. **Support issue-level discussion** — the parties need to work through each dimension. The issue-level state machine from `DealStateDiagram.mmd` (OFFER → COUNTER → ACCEPT/REJECT with WAIT cycles) is most applicable here
4. **Build the Deal Brief collaboratively** — in this scenario, the Deal Brief *is* the primary document, not a summary of an external framework

**What the Deal Brief becomes:** A document assembled from scratch, recording each agreed term, any supporting rationale, and the discussion that led to agreement. More verbose than Scenarios 1 and 2 because there is no external framework to reference.

**Negotiation intensity:** High — everything must be worked out. This is the most demanding scenario for both the participants and the platform.

**Design note:** Even in Scenario 3, the full state machine may be overkill. A lighter approach — AI-guided collaborative drafting with a checklist of dimensions to cover — may be sufficient for most deals. The state machine's value would emerge at scale, when deals are frequent enough that automation of the issue-level protocol saves meaningful time.

---

### Scenario 4: Regulatory/Institutional Mandate

**Description:** The deal structure is imposed by a regulator, government body, or institutional authority. The parties have no choice about the framework — they can only negotiate within it, and some parameters may also be fixed.

**Examples:**
- **Government procurement** — FAR (Federal Acquisition Regulation) in the US, EU public procurement directives, national procurement laws in developing countries
- **Pharmaceutical supply** — WHO prequalification programs dictate contract structures for essential medicine procurement
- **Commodity board mandates** — some national commodity boards (coffee in Ethiopia, cocoa in Côte d'Ivoire) mandate transaction structures and pricing for export
- **Land/property transactions** — jurisdiction-specific mandatory contract forms and registration requirements
- **Regulated financial products** — mandated documentation for trade finance instruments

**How this differs from Scenario 1:** In Scenario 1, both parties *agree* to use the framework — they could theoretically choose a different one. In Scenario 4, the framework is compulsory. Using a different framework is not an option; it would make the transaction illegal or unenforceable.

**What the platform needs to do:**
1. **Surface the mandatory framework** (from the reference library, flagged as regulatory)
2. **Validate compliance** — verify that the deal parameters satisfy regulatory requirements *before* the Deal Brief is finalized. This is a hard constraint, not advisory.
3. **Identify which parameters are fixed vs. negotiable** within the regulation — some regulatory frameworks fix price (commodity boards), while others fix process but leave commercial terms open (procurement frameworks)
4. **Document compliance** — the Deal Brief must include evidence that the regulatory framework was followed, for downstream audit purposes

**What the Deal Brief becomes:** "[Regulatory authority] mandated framework, [reference number]. Required fields completed: [list]. Compliance validated: [date]. Negotiable parameters agreed within framework: [list]."

**Negotiation intensity:** Low — constrained by regulation. The parties negotiate only those parameters the regulation leaves open.

---

### Scenario 5: Precedent-Based (Repeat Relationships)

**Description:** The parties have a prior deal history — either on the platform or historically — and subsequent deals use the previous deal as the starting point. The framework is their own prior agreement, not an external standard.

**Examples:**
- Seasonal commodity repurchase ("same as last year's contract, updated for new season's price")
- Recurring supply agreements with periodic renegotiation
- Long-term trading relationships where the first deal established terms and subsequent deals adjust incrementally
- Cooperative-to-buyer relationships with annual renewal cycles

**What the platform needs to do:**
1. **Surface the previous Deal Brief** as the starting point
2. **Highlight what has changed** since the last deal — price indices, regulatory updates, participant capacity changes, new facilitators available, changes in corridor conditions
3. **Let the parties confirm or modify** — "Same terms as Deal #247, with the following changes: [list]"
4. **Accumulate relationship intelligence** — over multiple deals, the platform learns the pattern of the relationship (what terms are always renegotiated, what terms are always carried forward, seasonal pricing patterns)

**What the Deal Brief becomes:** "Based on Deal Brief #[previous], dated [date]. Carried forward: [list of unchanged terms]. Modified: [list of changes with rationale]. New terms: [list]."

**Negotiation intensity:** Very low — the parties are updating a known baseline, not building something new.

**Compounding value:** This scenario creates the strongest lock-in and compounding value for the platform. Each successive deal is easier than the last. The platform's value grows with the relationship's history. This is distinct from the other four scenarios, which are all essentially first-deal scenarios.

---

## 3. The Unified Taxonomy

| Scenario                    | Framework source                               | Power dynamics                                     | Platform role                                                | Negotiation intensity |
| --------------------------- | ---------------------------------------------- | -------------------------------------------------- | ------------------------------------------------------------ | --------------------- |
| **1. Industry standard**    | Third-party trade body (GAFTA, INCOTERMS, ICC) | Symmetric — both parties accept the same authority | Surface template, record fill-ins and departures             | Low                   |
| **2. Dominant-party terms** | Large buyer/seller's standard PO/contract      | Asymmetric — one party dictates framework          | Help weaker party understand; flag predatory terms           | Low–Medium            |
| **3. No framework**         | None — parties build from scratch              | Variable                                           | AI-generated draft, guided checklist, collaborative assembly | High                  |
| **4. Regulatory mandate**   | Government / regulatory body                   | Symmetric (both constrained equally)               | Surface required framework, compliance validation            | Low                   |
| **5. Repeat/precedent**     | Parties' own prior deal on the platform        | Established — mature relationship                  | Surface previous Deal Brief, highlight changes               | Very low              |

---

## 4. Implications for Platform Design

### 4.1 The State Machine Question Is Resolved

The five-scenario taxonomy answers the three questions that caused the original deferral:

**Q1: What does "negotiation" mean on this platform?**
A: It depends on the scenario. In Scenarios 1, 2, 4, and 5, "negotiation" means filling in parameters and agreeing to departures within an existing framework. The platform records the outcome; it doesn't run a negotiation engine. In Scenario 3, negotiation is more substantive and may eventually benefit from the state machine approach — but even there, AI-guided collaborative drafting is a lighter and probably sufficient starting point.

**Q2: How much deal structure should the platform impose?**
A: None. The deal structure comes from the scenario — an industry standard, a dominant party, a regulator, a prior deal, or (in Scenario 3) the parties' own choices guided by AI. The platform *surfaces* the appropriate framework; it doesn't impose one.

**Q3: What is the relationship between negotiation and the Deal Brief?**
A: The Deal Brief records its own provenance — which framework was used as a starting point, what parameters were filled in, what departures were agreed, and what was carried forward from a prior deal.

### 4.2 What the Domain Schema Needs to Capture

During marketplace configuration (ForgeRoadMap Phase 3), the domain schema should identify:

1. **Which scenarios apply** to this vertical — most verticals will have a primary scenario and one or two secondary ones
2. **Which industry frameworks** exist (Scenario 1) — ingested into the reference library by CommonContext
3. **Which regulatory frameworks** apply (Scenario 4) — ingested and flagged as mandatory
4. **Whether dominant-party dynamics are expected** (Scenario 2) — informs the AI advisor's duty-of-care posture
5. **Whether repeat relationships are expected** (Scenario 5) — determines whether precedent-surfacing features are enabled

### 4.3 What the Reference Library Needs to Contain

For each vertical, the reference library (CommonContext output) should include:

| Scenario                    | Reference library content                                                                        |
| --------------------------- | ------------------------------------------------------------------------------------------------ |
| **1. Industry standard**    | Full text of standard contracts/templates, annotated with typical negotiation points             |
| **2. Dominant-party terms** | Examples of standard PO terms from major buyers in the vertical, with plain-language annotations |
| **3. No framework**         | Templates from analogous verticals; deal dimension checklists                                    |
| **4. Regulatory mandate**   | Full text of applicable regulations, compliance checklists, required forms                       |
| **5. Repeat/precedent**     | N/A — the reference is the platform's own deal history                                           |

### 4.4 AI Advisor Role by Scenario

The AI advisor's behavior differs significantly by scenario:

| Scenario                    | AI advisor primary function                                                                                                                                                                                         |
| --------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **1. Industry standard**    | "Here's the GAFTA template. Which clauses do you want to discuss? Here's what Clause 14 means in plain terms."                                                                                                      |
| **2. Dominant-party terms** | "The buyer's PO contains these terms. Here's what they mean. Clause 8 is unusually restrictive compared to industry norms — you may want to discuss this."                                                          |
| **3. No framework**         | "No standard framework exists for this type of transaction. Based on similar deals in [analogous vertical], here's a suggested structure. Let's walk through each dimension."                                       |
| **4. Regulatory mandate**   | "This transaction requires [regulatory form]. Here are the mandatory fields. These parameters are fixed by regulation; these are negotiable within the framework."                                                  |
| **5. Repeat/precedent**     | "Your last deal with this party used these terms. Since then: [price index has changed by X%, regulatory requirement Y was updated, this party updated their capacity to Z]. Same terms, or do you want to adjust?" |

### 4.5 Deal Brief Provenance

The Deal Brief should contain a **provenance header** that states:

```yaml
deal_brief:
  provenance:
    scenario: "industry_standard"        # or dominant_party, no_framework, regulatory, precedent
    framework:
      name: "GAFTA Contract No. 100"
      source: "reference_library"        # or participant_upload, regulatory_database, prior_deal
      version: "2024 revision"
    prior_deal: null                     # or deal_brief_id for Scenario 5
  parameters:                            # filled-in values
    - { field: "quantity", value: "50 MT", source: "bilateral_agreement" }
    - { field: "price", value: "USD 420/MT", source: "bilateral_agreement" }
    - { field: "delivery", value: "CIF Rotterdam", source: "framework_default" }
  departures:                            # deviations from the framework
    - { clause: "14", original: "Cash Against Documents", agreed: "60-day LC", rationale: "Buyer requested extended terms" }
  compliance:                            # for Scenario 4
    - { regulation: "EU Import Regulation 2024/XXX", validated: true, date: "2026-03-15" }
```

This provenance structure makes the Deal Brief self-documenting — any downstream actor can see not just *what* was agreed, but *how* the agreement was structured and *where* the framework came from.

### 4.6 What Happens to the State Machine

The `DealStateDiagram.mmd` is not discarded — it is **scoped to Scenario 3** and recognized as a potential future enhancement for high-volume Scenario 3 marketplaces where deal frequency justifies the investment in negotiation automation.

For Scenarios 1, 2, 4, and 5, the state machine is unnecessary. The deal lifecycle for these scenarios is simpler:

```
Framework Surfaced → Parameters Filled → Departures Agreed → Brief Assembled → Handoff
```

This is essentially the deal-level state machine from `DealStateDiagram.mmd` (Draft → Brief Ready → Handoff) without the issue-level negotiation layer.

---

## 5. Vertical Examples

### Agricultural Commodity Trade (East Africa → Europe)

**Primary scenario:** Scenario 1 (GAFTA contracts) for established trade routes
**Secondary scenarios:** Scenario 2 (large buyer PO terms) for supermarket procurement chains; Scenario 4 (regulatory mandate) for commodity board–controlled exports; Scenario 5 (precedent) for repeat seasonal purchases

**Domain schema would specify:**
- GAFTA Contract Nos. 100, 64, 78 as available frameworks
- Relevant INCOTERMS
- Kenyan, Ethiopian, and EU regulatory frameworks for agricultural exports
- Commodity board requirements for coffee, tea, and horticultural products

### Mental Health Care Coordination

**Primary scenario:** Scenario 3 (no framework) — there is no standard "deal contract" for coordinating mental health care across providers
**Secondary scenarios:** Scenario 4 (regulatory mandate) for insurance-mandated documentation; Scenario 5 (precedent) for ongoing care coordination relationships

**Domain schema would specify:**
- No industry-standard deal framework
- Insurance and healthcare regulation compliance requirements
- Care plan templates (analogous to deal frameworks but for service coordination)
- The Deal Brief is called a "Plan of Care" in this vertical

### Art and Collectibles

**Primary scenario:** Scenario 3 (no framework) — art deals are highly bespoke
**Secondary scenarios:** Scenario 2 (dominant-party terms) for gallery-imposed consignment terms; Scenario 1 (industry standard) for auction house standard terms

**Domain schema would specify:**
- Auction house standard terms (if applicable)
- Gallery consignment agreement templates
- Provenance documentation requirements
- The Deal Brief is called a "Transaction Package" in this vertical

---

## 6. Relationship to ForgeRoadMap Phases

| Phase                                 | Relevance                                                                                                                                                            |
| ------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Phase 3: Domain Schema**            | The schema must capture which scenarios apply and which frameworks to ingest                                                                                         |
| **Phase 4: Configuration Generation** | `marketplace.yaml` should include a `deal_scenarios` section listing applicable scenarios and framework references                                                   |
| **Phase 5: Population Synthesis**     | ClientSynth should generate participants with realistic deal-making patterns (some will be dominant buyers, some will be cooperatives, some will be repeat partners) |
| **Phase 6: Simulation**               | The simulation should test deal assembly under each applicable scenario                                                                                              |
| **Phase 7: Business Design Sandbox**  | Sponsors test with downstream service providers using Deal Briefs with realistic provenance headers                                                                  |

---

## 7. What This Does NOT Resolve

1. **The communication channel for deal discussion.** The taxonomy describes how deals are *structured*, not how parties *talk to each other* about the deal. The communication module (Track A1.4 in the Cosolvent roadmap) is a separate concern.

2. **The facilitator role slot lifecycle.** The facilitator search and confirmation process (the ROLES subgraph in `DealStateDiagram.mmd`) is independent of the deal framework scenario. All five scenarios may require facilitators. The role slot lifecycle should be designed separately.

3. **Agent integration.** Brokerage agents operating on behalf of principals (Module 4 in the Cosolvent roadmap) are most relevant to Scenarios 1 and 5, where the deal structure is predictable enough for an agent to operate within delegated authority. This remains future work.

4. **Pricing module interaction.** How the dynamic pricing capability interacts with framework-based deals (price is a parameter in all five scenarios, but pricing discovery and validation differ by scenario).
