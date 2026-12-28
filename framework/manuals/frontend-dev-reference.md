---
title: Front-End Developer Reference — API Calls, Hooks and Invariants
status: draft
category: manuals
owner: Mustafa Uzumeri
updated: '2026-12-19'
summary: What a developer building a market front end needs from the Cosolvent API — the screen-to-call map, the server-side hooks, the invariants a front end can break, and the Mode 1/Mode 2 contract. v0.
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# Front-End Developer Reference

**For the developer building the face of a market.** Third in the guide series, and the first
written for a developer rather than a sponsor or an operator.

> **Scope (2026-12-19).** This reference covers the screens, which are one half of the market
> application layer. A market may also build services of its own, such as working out a risk term
> two parties have agreed. Those are covered by the build recipe's track R. The invariants in §4
> bind them as they bind the screens: a service reads the deal through the API and never decides a
> match, a gate, consent or what a party may see.

| Guide | For | About |
|---|---|---|
| [`sponsor-wiki-guide.md`](sponsor-wiki-guide.md) | the domain expert | what the words mean |
| [`common-metadata-guide.md`](common-metadata-guide.md) | the operator | keeping the words identical in three places |
| **this one** | **you** | **what you can call, and what you must not do** |

> **Status: v0.** Generalised from one reference client against one running stack — §8. The hooks
> (§3) and the invariants (§4) were checked against Cosolvent `60d3d90` (10 December 2026). The rest
> has not been re-checked.

---

## 0. What this is deliberately not

**This is not a list of endpoints, and it must never become one.**

The API publishes an **auto-generated OpenAPI contract** — `/openapi.json` and interactive Swagger at
`/docs` on the running instance. That is the single source of truth for paths, parameters, request
shapes and response schemas. It is generated from the code, so it is never stale.

**A hand-written endpoint list would be a second source of truth, and it would be the wrong one
within a month.** So this document deliberately carries only what OpenAPI *cannot* tell you:

| OpenAPI tells you | This tells you |
|---|---|
| That `POST /api/deals` exists and its schema | **Which calls build which screen, in what order** |
| Every field in a response | **Which fields you must not render, and when** |
| The parameters a route accepts | **The server-side switches that make a route reachable at all** |
| — | **What breaks if you get it wrong, and who notices** |

**Read `/docs` for the interface. Read this for the intent.**

---

## 1. The surface, and the part you touch

The API is organised as fifteen router modules. A front end touches a minority of them:

| You will use | For |
|---|---|
| `setup` / `marketplace` config | Participant types, field labels, options — **read these, never hard-code them** |
| `auth` | Session, and (in demo mode) persona assignment |
| `profiles` | The participant's own profile, and rendered profiles of others |
| `discovery` | Search and suggested matches |
| `deals` | Deal creation, responses, consent, milestones, the Deal Brief |
| `knowledge` | Domain Q&A against the reference library |
| `ai`, `communication`, `notifications`, `files` | As the market needs |
| `showcase` | The Mode-1 path — see §5 |

| You will not use | Why |
|---|---|
| `admin`, `population`, `reputation` | Operator and pipeline surfaces, not participant-facing |

> **The rule that makes a front end vertical-agnostic:** participant types, field labels, options and
> scoring **come from the API**, which reads them from whatever `marketplace.yaml` is loaded. A front
> end that hard-codes *"Certifications"* or the list of machine types works for exactly one market
> and silently drifts from the schema the moment it changes — see
> [`common-metadata-guide.md`](common-metadata-guide.md).

---

## 2. The screen-to-call map

The reference client (`demo-ui/`) implements this flow end to end, and it is the shortest accurate
description of how a market actually behaves:

| # | Screen | Calls |
|---|---|---|
| 1 | **Landing / role picker** | `GET /api/marketplace` — the running instance's participant types; `GET /api/mode` — whether it is synthetic-only |
| 2 | **Persona assignment** *(demo only)* | `POST /api/auth/demo-persona` — logs in as a random **synthetic** participant, returns profile + bearer token |
| 3 | **Dashboard** | the persona's profile + `GET /api/profiles/{type}/{id}/suggested-matches` |
| 4 | **Match → confidential deal** | `POST /api/deals` — composes the first **anonymous** Content Match Story version |
| 5 | **Acknowledge / milestone / reveal** | `respond` (acknowledge), `consent` (`disclosure_advance` — mutual opt-in) |
| 6 | **Deal Brief** | `GET /api/deals/{id}/brief` |
| 7 | **Role switch** | clear local state, return to (1) — the same market from the other side |

**Step 5 is the product.** Everything before it is search; the opt-in gate is the thing a thin market
exists to provide. Build it carefully and read §4 before you render anything on that screen.

> **`demo/agree` is a demo-only endpoint** that makes the *other* synthetic party mirror the
> visitor's actions, so one person can drive a two-sided deal alone. It is gated server-side and is
> not reachable on a production instance. **Do not design a flow that depends on it** beyond the
> demo.

---

## 3. Hooks — the server-side switches that change what you can call

These are set on the API, not by you, and they change whether a route exists at all. **A call that
works in development and 403s in production is almost always one of these.**

| Switch | Effect | Where it bites |
|---|---|---|
| **`DEMO_MODE`** (default `off`) | With `off` (production), persona assignment and `demo/agree` are **refused** and watermarked records are refused at import. Any other value is a demo: sign-up, anonymous applications, own-words intake and uploads are **refused**, and `showcase` is read-only. `GET /api/mode` tells you which doors to hide | Your whole demo flow disappears on a production instance. **This is correct**: an unauthenticated *"log me in as anyone"* must never exist on a real market |
| **Embedding provider key** (`OPENROUTER_API_KEY` / `OPENAI_API_KEY`) | Without one, profiles are not indexed and **matches stay empty** | Suggested-matches returns nothing. Persona assignment and deal assembly still work |
| **LLM provider configured** | Without one, deal narrative falls back to a **deterministic, non-LLM composition** | The story renders — it is just not generative. Do not treat its absence as an error |
| `ai_extraction_enabled`, `ai_profile_generation` | Free-form intake features | Config-gated; check before building UI that assumes them |

> **Surface a degraded state, never a silent empty.** The reference client renders *"not indexed
> yet"* as a visible notice rather than an empty list, and that is the standard to copy. **An empty
> results screen that is actually a missing API key is indistinguishable from a market with no
> matches** — and in a thin market, the second is exactly what the user already fears.

---

## 4. The invariants — what a front end can break

**This section matters more than the rest of the document**, because the front end is the last mile:
it is where confidential information would actually become visible to a person.

| Invariant | Enforced where |
|---|---|
| **Field visibility by viewer tier** — `public` / `protected` / `private` fields | 🟡 **Engine, not on every path.** Do not make your screens depend on it: check what each call returns |
| **`DEMO_MODE` gating** | 🟢 **Engine.** Server-side checks; a front end cannot re-enable them |
| **No disclosure before mutual opt-in** — the *consent* axis | 🟡 **Engine, on some paths only** |
| **Visible synthetic marking** at render | 🟡 **Yours to draw.** `GET /api/mode` returns `synthetic_only`, and the people in a conversation carry `is_synthetic`; profile views do not |

### The diagnostic this manual exists to apply

> **For every rule stated here, ask: can a developer who ignores it cause a disclosure?**
>
> **If yes, that rule belongs in the engine as enforcement — not in this manual as guidance.**

The reasoning is one of the commitments in the project's mission (a programme document that is not
part of the public repository): invariants that must survive a fork have to live in the engines, because a fork can delete anything
in the code it holds. **A front end is code someone holds.** A rule that exists only here is a rule
one careless commit removes.

**So every "please don't" below is a bug report against the engine, not a coding standard**, and the
goal is for this list to shrink to nothing.

#### The two live ones

**⚠️ `protected` does not mean hidden until opt-in.** It means hidden from visitors who are not
signed in. The engine adds a seal between the two parties to a deal until they both opt in, but it
does not cover every path. So:

- do not put anything that must wait for opt-in in a `public` or `protected` field on the strength of
  the seal;
- before real people arrive, sign in as a second participant and look at what you can learn about the
  first, by every call your screens make, before and after a deal is opened;
- ask the developers which gaps are still open.

Hiding a field on the screen is not protection, because the browser has already received it. This is
roadmap item **S0-2** (the roadmap is not part of the public repository), still partly open.

**⚠️ Do not render a synthetic participant as though it were real.** Read `synthetic_only` from
`GET /api/mode` and put a visible mark on every screen and download (**S0-1**).

> **Worth noting:** this manual re-derives the Stage-0 priority list from a completely different
> direction. S0-1 and S0-2 were identified as *"cheap now, unfixable later"* provisioning concerns.
> Approached from the front end, they are the only two invariants a developer can break by accident.
> **Two independent arguments for the same two items** is the strongest evidence the roadmap has that
> they are correctly prioritised.

---

## 5. Mode 1 and Mode 2 — same screens, two sources

**Mode 1 is a precomputation of the live system, not a different system.** That is a ruling, and it
has a direct consequence for you:

> **You can write the screens once.** Mode 1 serves them from a committed cache; Mode 2 serves them
> from a live API, with the same screens and the same shape. The static showcase is optional: a twin
> may go straight to the live version, and an installation is always live.

| Screen | Mode 1 | Mode 2 |
|---|---|---|
| Match report + story | Cached comparison + story JSON | Live LLM, through the privacy gate |
| Deal assembly / reveal | Cached deal brief + reference library | Live |
| Role switch | Inverted match cache | Live |

**Practical rule: keep the data-access layer thin and swappable.** One module that either fetches or
reads the cache, and screens that cannot tell which. The reference client is the live half of that;
the cache contract is the other.

**Why Mode 1 matters enough to design for:** it needs no server, no database, no API key and no
network at demo time. It survives a conference venue's wifi and a reviewer with no accounts. That
robustness is the whole reason it exists, and it is destroyed by one screen that quietly requires a
live call.

---

## 6. Read the reference client

[`demo-ui/`](../../demo-ui/) is dependency-free — `index.html`, `app.js`, `styles.css`, no build step,
no framework. It is **the framework's reference client, not a vertical's deliverable**: every screen
is a real API call against whatever `marketplace.yaml` is loaded, which is why it works for any
market.

**Read it before you design anything.** Starting from it is one choice among several
([recipe, track F](wiki-to-twin-recipe.md#track-f--the-front-end-beside-stages-0-to-8)); there is no
template you must use. It is shorter than this document and it is verified — built
by driving a real headless browser against a real running stack, not written from the schema.

**What you are expected to change:** copy, theme, layout, brand. **What you are not:** the call
sequence in §2, or the invariants in §4.

---

## 7. When the API does not have what you need

In order:

1. **Check `/docs`.** The surface is larger than this guide's summary.
2. **Check whether it is a hook** (§3) rather than a missing feature.
3. **Ask whether it is vertical-specific.** If your market needs it and no other would, it belongs in
   `marketplace.yaml` config, not in the engine.
4. **If it is genuinely general, it is an engine change** — which is a promotion, and carries the
   rules in [`../process/design-process.md`](../process/design-process.md): mechanism not policy,
   evidence from a second vertical, and a ledger row.

**Do not work around it in the front end.** A capability implemented in one market's UI is invisible
to every other market and to the ledger — it is exactly the *silent re-invention* the membrane
discipline exists to prevent.

---

## 8. How this guide gets better

Same discipline as the sponsor guide §10.

**What it currently rests on:** one reference client, one running stack, one vertical. **What twin #2
should settle:**

- Whether the §2 call sequence is the *market's* shape or *this market's* shape. A compound,
  multi-party deal — the certification-bridge shape — may not be a linear seven-screen walk at all.
- Whether §4's invariant list is complete, or merely the invariants manufacturing happened to expose.
- Whether the thin swappable data layer in §5 survives contact with a second cache.

**Record while building:** every time the API surprised you, and every time you were tempted to work
around it. **The second list is the more valuable** — each entry is either a missing config surface
or a promotion candidate.

---

## See also

- `/docs` on the running instance — **the source of truth for the interface**
- [`wiki-to-twin-recipe.md`](wiki-to-twin-recipe.md) — track F for the screens, and the
  [installation outline](wiki-to-twin-recipe.md#installation--a-marketplace-for-real-participants)
- [`../../demo-ui/README.md`](../../demo-ui/README.md) — the reference client's verified flow
- [`../specs/demo-mode-spec.md`](../specs/demo-mode-spec.md) — Modes 1/2/3 and the seven screens
- [`common-metadata-guide.md`](common-metadata-guide.md) — why you read field labels from the API
- [`../specs/evidence-relevance-tiers.md`](../specs/evidence-relevance-tiers.md) — how evidence must be labelled when you surface it
- [`../process/design-process.md`](../process/design-process.md) — what to do when the engine needs changing
