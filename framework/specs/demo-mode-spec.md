---
title: MarketForge Demo Mode — Canonical Specification
status: canonical
category: specs
owner: Mustafa Uzumeri
updated: '2026-07-14'
summary: Canonical spec for Modes 1, 2, and 3 (Showcase / Live / Full orchestrated).
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# MarketForge Demo Mode — Canonical Specification

> **Applies to:** All verticals  
> **Date:** April 2026  
> **Source:** Consolidated from the implementation plans of the capacity-exchange and prairie-grain verticals (Track 2B in both); those plans are not published

---

## Overview

Every MarketForge digital twin supports three operational modes. Modes 1 and 2 are the true digital twin — they run against the synthetic population and serve as the primary demonstration vehicle. Mode 3 is an orchestrated presentation layer for very high-value targets.

```
┌─────────────────────────────────────────────────────────────────────┐
│                     MODE 1: SHOWCASE (Static)                        │
│   Pre-computed matches, cached deal briefs, read-only.               │
│   Zero token cost. Public-facing. "Looks real, costs nothing."       │
├─────────────────────────────────────────────────────────────────────┤
│                     MODE 2: LIVE (Stateless)                         │
│   Real-time AI matching. Every visit is unique.                      │
│   Visitor assumes multiple profiles (serially).                      │
│   Actions NOT recorded. Site is (almost) stateless.                  │
│   Costs tokens. Private, or BYOK via Docker.                         │
├─────────────────────────────────────────────────────────────────────┤
│                     MODE 3: FULL (Orchestrated)                      │
│   All functions operational. Engagement histories retained.          │
│   Demonstrates learning, growth, and relationship formation.         │
│   Orchestrated demo for very high-value prospects only.              │
└─────────────────────────────────────────────────────────────────────┘
```

---

## Mode 1: Showcase (Static Cache)

**Purpose:** Make it look real with minimum cost. Public-facing.

**How it works:**
1. Pre-compute matches across the full synthetic population (one-time LLM cost)
2. Pre-generate deal briefs, capability/quality comparisons, dashboard views
3. Cache everything as static JSON in `cache/`
4. Visitor picks a role → assigned a profile → sees cached results
5. Zero marginal cost per visitor. No live AI calls.

**Visitor experience (all verticals):**
- ✅ Browse assigned profile (pre-populated)
- ✅ See match notifications (pre-computed)
- ✅ Read deal briefs / capability match reports (pre-generated)
- ✅ Explore the reference library (CommonContext)
- ✅ Switch roles and see the same match from the other side
- ❌ Cannot modify profile data
- ❌ Cannot trigger new matches
- ❌ Matches are the same every time (deterministic)

**Pre-computation cost estimate:** ~75 participants × ~5 top matches × ~$0.03/brief ≈ $11 total (one-time).

**Deployment:** Static site or Docker. No Cosolvent backend required. Deployable on Vercel/Netlify for free.

---

## Mode 2: Live (Stateless, Token-Consuming)

**Purpose:** Every demo experience is unique. Visitor explores freely.

**How it works:**
1. Cosolvent backend is live with the full synthetic population loaded
2. Visitor picks a role → assigned a profile from the pool
3. AI matching runs in real time against the synthetic population
4. Deal briefs are generated live by the LLM
5. Visitor can switch profiles (serially) — each switch triggers fresh matching
6. **Nothing is recorded.** Session data is discarded after session ends.

**Two deployment options:**

| Option | Who pays for tokens | Use case |
|---|---|---|
| **Hosted (private)** | You provide the API key. Access is gated by GitHub auth (invitee must be granted access to the deployment/repo). | Private demos for potential founders, sponsors, domain contacts |
| **Docker (BYOK)** | The demo recipient inserts their own API keys in `.env` | Self-service demo at recipient's cost |

No separate app-level password: GitHub auth is the single access gate. A second password would be redundant admin overhead (another secret to generate, distribute, and reset) without stopping anyone the GitHub gate wouldn't already stop.

**Cost estimate per session:** ~$0.10–0.17

---

## Mode 3: Full Orchestrated (Stateful)

**Purpose:** Demonstrate learning and growth dynamics to very high-value prospects.

**How it works:**
1. All Cosolvent functions are fully operational — write endpoints enabled
2. Engagement histories are retained across sessions
3. The system demonstrates how repeated interactions build reciprocity signals, trust accumulation, and market intelligence
4. **This is a guided, orchestrated presentation** — not self-service

**When to use:** Only for orchestrated demos with very high-value targets who have already seen Mode 1 or Mode 2 and want to understand the learning dynamics.

---

## Mode Comparison

| Feature | Mode 1: Showcase | Mode 2: Live | Mode 3: Full |
|---|---|---|---|
| **AI token cost** | Zero (pre-computed) | ~$0.10–0.17/session | ~$0.50–1.00/session |
| **Audience** | Public, casual visitors | Invited prospects, BYOK users | High-value targets only |
| **Matching** | Cached (deterministic) | Live (unique each time) | Live + learning |
| **State** | Fully static | Stateless (session-scoped) | Stateful (histories retained) |
| **Backend required** | No | Yes (full Cosolvent stack) | Yes (full stack + analytics) |
| **Switch roles** | Yes (pre-cached both sides) | Yes (live re-matching) | Yes (with history) |
| **Digital twin?** | ✅ Yes | ✅ Yes | ❌ Orchestrated demo only |
| **Build order** | **First** | **Second** | **Third** |

---

## BYOK Progression: Mode 2 → Mode 3

Mode 2 → Mode 3 is a **configuration change, not a rebuild**: switch `DEMO_MODE=live` to `DEMO_MODE=full` in the Docker `.env` file.

When the interested party provides their own API keys (BYOK):
- Token cost is no longer your constraint — they bear the cost of their own exploration
- You can be much more flexible about access, session length, and depth of exploration
- Someone running Mode 3 on their own keys is doing a private feasibility study — the natural on-ramp for a Path B founder

---

## The Generative Match Story

The Generative Match Story is the third part of the DeeperPoint three-part design (alongside Semantic Matching and CommonContext). It is a short, AI-composed narrative describing how a deal between two specific matched parties could unfold. It is not a template — it is specific to these two parties, this commodity/capability, and this moment.

**Three inputs:**
1. Matched participant profiles (post-Loop 1 completion)
2. CommonContext domain knowledge (post-Loop 2 curation)
3. Semantic alignment analysis — the match engine's reasoning about *why* these profiles converge

**Mode behavior:**

| Mode | Story generation |
|---|---|
| **Mode 1 (Showcase)** | Pre-computed and cached. Written once, served to all visitors. No privacy gate needed (synthetic participants). |
| **Mode 2 (Live)** | Generated live by the LLM from matched profiles + CommonContext. Passes through Loop 3 before delivery. Costs tokens. |
| **Mode 3 (Full)** | Live generation + Loop 3 + the story is stored and refined by participant feedback over subsequent interactions. |

**Privacy gate (Loop 3):** Before delivering the Generative Match Story in Modes 2 or 3, the system checks for non-shareable attributes (e.g., pricing floors, utilization rates) and prompts each participant for explicit consent before including that attribute in the narrative.

---

## Human Feedback Loops

The matching pipeline has three defined intervention points where the system surfaces gaps to a human actor:

| Loop | Trigger | Who is prompted | What happens |
|---|---|---|---|
| **Loop 1** | Participant profile is missing a match-critical attribute | The participant | Prompted via configured channel (in-platform, WhatsApp, email, SMS) to supply the missing data |
| **Loop 2** | Matching engine requires a domain variable not in CommonContext | The CommonContext curator | Prompted to supply or verify the missing context; answer applies to all future matches in that corridor |
| **Loop 3** | Generative Match Story references a non-shareable attribute | The participant whose data would be revealed | Prompted for explicit consent before the story is delivered |

These loops are load-bearing for match quality. They are a core DeeperPoint differentiator — the mechanism by which the system improves through use.

---

## 7-Screen Demo UI (Standard Structure)

Every vertical's bespoke demo UI follows the same seven-screen structure, with vertical-specific content populated at each screen:

| Screen | Title (generic) | Data source |
|---|---|---|
| 1 | Landing / Value Proposition | Static |
| 2 | Role Picker | Static — triggers profile assignment |
| 3 | Profile Introduction | Cached participant profile JSON |
| 4 | Confidential Dashboard | Cached match results + dashboard JSON |
| 5 | Match Report + Generative Match Story | Cached comparison + story JSON (Mode 1) / Live LLM + Loop 3 (Modes 2–3) |
| 6 | Deal Assembly / Identity Reveal | Cached deal brief + reference library |
| 7 | Role Switch | Inverted match cache |

**UI technology stack (standard):**
- Framework: Vite + React or Next.js static export
- Styling: CSS Modules or vanilla CSS with design tokens
- Data: Static JSON files in `cache/`
- Hosting: Vercel (free tier) or Netlify
- Typography: Inter or DM Sans (Google Fonts)
