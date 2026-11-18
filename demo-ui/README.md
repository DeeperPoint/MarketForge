<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# Digital Twin Demo UI

A small, dependency-free client of the Cosolvent API — no build step, no framework:
plain `index.html` + `app.js` + `styles.css`, served by nginx in Docker. **It is the framework's reference client, not a vertical's deliverable.**
Every screen is a real API call against whatever `marketplace.yaml` the API is
running, so it works for **any** vertical — which is why it lives here rather than
in a vertical repo (reclassified 2026-09-02; it originated as the demo-UI track of the
manufacturing capacity twin's implementation plan, which is not part of the public repository,
built as a **live client** rather than the pre-computed-cache "Mode 1" version that
plan originally specified).

## The flow

1. **Landing / role picker** — `GET /api/marketplace` lists the running instance's
   participant types; the visitor picks one.
2. **Persona assignment** — `POST /api/auth/demo-persona` logs the visitor in as a
   random *synthetic* participant of that type and returns a profile + bearer token.
3. **Dashboard** — the persona's profile, plus `GET /api/profiles/{type}/{id}/suggested-matches`.
4. **Match → confidential deal** — picking a match calls `POST /api/deals`, which
   composes the first anonymous Content Match Story version (Story Progression
   System).
5. **Acknowledge → milestone → reveal → Deal Brief** — `respond` (acknowledge),
   `consent` (disclosure_advance, mutual opt-in), and `demo/agree` (a demo-only
   endpoint that makes the *other* synthetic party mirror the visitor's actions, so
   one person can drive a two-sided deal solo) walk the deal to a `Deal Brief`
   (`GET /api/deals/{id}/brief`).
6. **Switch role** — clears local state and returns to the role picker, so a visitor
   can experience the same market from the other side.

Every write it makes is a real API call. There's no cache, no mock data layer, and
no vertical-specific copy — it reads participant types, field labels, and match
scoring straight from whatever config the API loaded.

## Requirements to actually see the full flow

- The API needs `DEMO_MODE` set to something other than `off` — persona assignment
  and `demo/agree` are both gated on that server-side (never reachable on a real
  production instance).
- Matches stay empty until profiles are indexed, which needs an embedding provider
  key (`OPENROUTER_API_KEY` / `OPENAI_API_KEY`) configured on the API. Persona
  assignment and deal assembly (once you have a counterparty) work without one — the
  UI surfaces "not indexed yet" as a visible notice rather than failing silently, and
  the deal narrative falls back to a deterministic (non-LLM) composition when no
  provider is configured (see `Cosolvent/backend/app/modules/deals/composer.py`).

## Verified, not just written

This was built by driving a real headless browser against a real running stack
(Cosolvent + seeded synthetic population), not just reading the API source and
assuming it would work — that caught two real bugs before they shipped:

- A match-fetch failure (e.g. "not indexed yet") used to strand the visitor on the
  role picker instead of landing on their dashboard — `assignPersona` now treats the
  match fetch as non-fatal.
- The original compose-file sketch for the twin stack pointed the browser-facing API URL
  at the in-network service name (`http://api:8000`), which only resolves *inside*
  the compose network — the browser runs on the host, so it needs the published port
  (`http://localhost:18000`).

## Running it standalone (without a compose file)

```bash
docker build -t demo-ui .
docker run --rm -p 3000:80 -e COSOLVENT_API_URL=http://localhost:18000 demo-ui
```

Or skip Docker entirely for pure static-file dev: open `index.html` directly in a
browser — it falls back to `http://localhost:18000` when the `${COSOLVENT_API_URL}`
template placeholder hasn't been substituted (that only happens in the Docker image,
via `docker-entrypoint.d/40-inject-api-url.sh`).

## What this doesn't do

- No pre-computation / caching layer (the "Mode 1" showcase spec in the implementation
  plan) — every screen is a live call. For a zero-marginal-cost public demo link,
  that pre-computation layer is still unbuilt.
- No generated avatars, industrial photography, or animated stat counters from the
  plan's screen mockups — the design is intentionally plain (dark theme, system
  fonts, emoji icons) so it stays generic across verticals rather than hand-styled
  for manufacturing capacity specifically.
- Screens 3 and 6 from the original 7-screen spec (a standalone "profile
  introduction" interstitial, and a standalone "identity revealed" interstitial) are
  folded into the dashboard and deal screens rather than being separate steps.
