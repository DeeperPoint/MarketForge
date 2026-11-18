---
title: 'Deployment Requirements — What a Host Needs'
status: draft
category: reference
owner: Mustafa Uzumeri
updated: '2026-11-17'
summary: What Mode 1, Mode 2 and provisioning actually need from a machine — memory, storage, GPU, and the one arm64 image to check.
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# Deployment Requirements — What a Host Needs

> **Why this exists.** The mode manuals (not yet published) tell you how to stand a twin up; neither says what to stand
> it up *on*. The numbers below were generalised on **2026-09-02** from one operator's measured
> capacity plan. **Treat them as sizing guidance, not guarantees** — they are one machine's
> measurements, and only the Mode-1 line has been proven across several.

## The headline: Mode 1 needs nothing

| | Server | Database | GPU | Network at demo time |
|---|---|---|---|---|
| **Mode 1 — Showcase** | **none** | **none** | **none** | **none** |
| **Mode 2 — Live** | yes | Postgres + pgvector | only if self-hosting inference | yes |
| **Provisioning** (population build) | build host, once | — | strongly preferred | yes (LLM API) |

**A Mode-1 demo is a folder of static files** — `index.html` plus a precomputed cache, opened over
`file://`. No Docker, no Node, no API key, no connection to anything. This is the single most
important deployment fact in the project: **it is why a demo survives the build host being down, a
conference venue's wifi, and a reviewer with no accounts.** Build Mode 1 for every vertical before
Mode 2 for any.

---

## Mode 2 — a live instance

### Memory

Split the question in two, because the answer differs by an order of magnitude:

| Configuration | Working set | Notes |
|---|---|---|
| **App plane only** — Postgres/pgvector, Redis, MinIO, the engines | **~5–6 GB** | This is Mode 2 with a **hosted** LLM API (OpenRouter or equivalent) |
| **Plus self-hosted inference** | **~30 GB** (small reasoner) to **~110 GB** (large reasoner + KV cache) | Only if you are running the model yourself |

> **The distinction that saves adopters money:** Mode 2 does **not** require a GPU. A hosted
> inference API removes the large number entirely, and the app plane fits comfortably on an ordinary
> cloud VM. Self-hosting is an optimisation for operators who already own the hardware, not a
> requirement of the architecture.

### Storage

| Consumer | Estimate |
|---|---|
| Derived artifacts — extracted text, embeddings, pgvector indexes | **20–60 GB** |
| Generated synthetic corpora (ClientSynth output) | **~1–5 GB** |
| Local model weights, **only if self-hosting inference** | 400–500 GB for a full roster |

For a hosted-inference Mode 2, **budget well under 100 GB**. The large figure is models, and models
are optional.

### Services

Postgres with **pgvector**, Redis, and an S3-compatible object store (MinIO in development). All are
brought up together by a Compose file for the twin stack (not included in this repository), which
expects `Cosolvent/` and `CommonContext/` cloned as siblings. Requires **Docker Compose v2.20+** for the `include:` key.

---

## ⚠ The one architecture check: `pgvector/pgvector:pg16` on arm64

Every other base image in the stack is official multi-arch — `python:3.11-slim`, `node:20-alpine`,
`postgres:15`, `redis:7`, `minio/minio`. **`pgvector/pgvector:pg16` is the one to verify**, and as of
2026-09-02 it is **still unverified on arm64** by anyone in this project.

This matters more than it looks:

- **Mode 2 on ARM depends on it.** Apple Silicon, Ampere, Graviton, Jetson-class boxes.
- **Mode 1 does not** — no database is involved at all.
- If it fails, the fallbacks are building the extension from source against `postgres:16`, using a
  managed Postgres with pgvector enabled, or running x86 emulation and accepting the penalty.

**Check it before promising an ARM deployment date**, and record the result here.

---

## Provisioning — a different shape entirely

Population synthesis is **one-time, exclusive, and long** — plan for it to occupy the machine rather
than share it, and expect a weekend rather than an afternoon for a full run. It is also the phase
that benefits most from local acceleration if you have it.

**It is not part of steady-state cost.** A corpus generated once and then used forever is *state*,
not a workload — which is why the app-plane numbers above do not include it, and why the population
belongs in your backups rather than your capacity plan.

The one-time LLM cost of pre-computing a Mode-1 cache is small: roughly **$5–$50** for a population
of ~100 participants with ~10 curated prompts each, depending on model choice. After that every
visitor interaction is a cache lookup.

## See also

- [`../specs/demo-mode-spec.md`](../specs/demo-mode-spec.md) — the canonical Mode 1/2/3 definitions
- Mode 2 admin manual — standing up a live instance (not yet published)
- [`../integration-contracts/IMPLEMENTATION-STATUS.md`](../integration-contracts/IMPLEMENTATION-STATUS.md) — which seams are built
