// Copyright (c) 2026 Mustafa Uzumeri. Licensed under the MIT License; see LICENSE.
//
// Digital Twin demo UI — a real, live client of the Cosolvent API (not a pre-computed
// cache). It drives: role picker -> persona assignment (POST /api/auth/demo-persona) ->
// suggested matches -> confidential deal assembly (Story Progression System) -> mutual
// identity reveal -> Deal Brief. Every write it makes is a real API call against
// whatever marketplace.yaml the API is running — nothing here is vertical-specific.
//
// Requires the API to be running with DEMO_MODE != "off" (persona assignment and the
// "fast-forward the other party" action are both gated on that server-side).
//
// No build step, no framework: vanilla JS + fetch, matching this codebase's own
// convention for lightweight operator/demo UIs (see Cosolvent's setup panel).

(function () {
  "use strict";

  const API = window.COSOLVENT_API_URL;
  const ROLE_ICON = { supply: "\u{1F4E6}", demand: "\u{1F50D}", facilitator: "\u{1F91D}" };

  const state = {
    marketplace: null, // { name, description, participant_types }
    accessToken: null,
    persona: null, // { profile_id, participant_type, fields }
    matches: [], // SuggestedMatchResult[]
    activeMatch: null, // the match the visitor picked (adds .counterparty_user_id once resolved)
    deal: null, // current _deal_view
    brief: null, // { markdown, citations, generated_at }
    partyReputations: {}, // user_id -> ReputationSummary, for the active deal's parties
    screen: "landing",
    error: null,
    busy: false,
  };

  // ── API layer ────────────────────────────────────────────────────────────
  async function call(path, { method = "GET", body, auth = true } = {}) {
    const headers = { "Content-Type": "application/json" };
    if (auth && state.accessToken) headers["Authorization"] = "Bearer " + state.accessToken;
    let res;
    try {
      res = await fetch(API + path, {
        method,
        headers,
        body: body !== undefined ? JSON.stringify(body) : undefined,
      });
    } catch (e) {
      throw new Error(
        "Could not reach the API at " + API + ". Is the Cosolvent stack running? (" + e.message + ")"
      );
    }
    let data = null;
    try {
      data = await res.json();
    } catch (_) {
      /* empty body, e.g. some 204s */
    }
    if (!res.ok) {
      const detail = (data && (data.detail || data.message)) || res.statusText;
      throw new Error(typeof detail === "string" ? detail : JSON.stringify(detail));
    }
    return data;
  }

  // ── field rendering helpers ──────────────────────────────────────────────
  function titleCase(key) {
    return key.replace(/_/g, " ").replace(/\b\w/g, (c) => c.toUpperCase());
  }

  function fieldValue(v) {
    if (Array.isArray(v)) return v.join(", ");
    if (v === null || v === undefined || v === "") return "—";
    return String(v);
  }

  function personaHeadline(fields) {
    return (
      fields.company_name || fields.org_name || fields.farm_name || fields.name || "Your synthetic persona"
    );
  }

  function fieldGrid(fields) {
    const entries = Object.entries(fields || {}).filter(
      ([k, v]) => v !== null && v !== undefined && v !== "" && k !== "description"
    );
    const rows = entries
      .map(([k, v]) => `<dt>${titleCase(k)}</dt><dd>${escapeHtml(fieldValue(v))}</dd>`)
      .join("");
    return `<dl class="field-grid">${rows}</dl>`;
  }

  function escapeHtml(s) {
    return String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  }

  // ── generated avatars ────────────────────────────────────────────────────
  // Deterministic, code-generated (no image API, no stock art): same name always
  // gets the same color + initials, so a persona/match "looks like itself" across
  // screens without needing any external asset.
  const AVATAR_PALETTE = ["#5b8cff", "#ff9f43", "#3ddc97", "#ff6b6b", "#a78bfa", "#38bdf8", "#fb7185", "#facc15"];

  function hashString(s) {
    let h = 0;
    for (let i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) | 0;
    return Math.abs(h);
  }

  function initials(name) {
    const parts = String(name || "").trim().split(/\s+/).filter(Boolean);
    if (!parts.length) return "?";
    if (parts.length === 1) return parts[0].slice(0, 2).toUpperCase();
    return (parts[0][0] + parts[parts.length - 1][0]).toUpperCase();
  }

  function avatarSvg(name, size) {
    size = size || 40;
    const color = AVATAR_PALETTE[hashString(name || "?") % AVATAR_PALETTE.length];
    const label = escapeHtml(name || "Unknown");
    return `<svg class="avatar" width="${size}" height="${size}" viewBox="0 0 40 40"
        xmlns="http://www.w3.org/2000/svg" role="img" aria-label="${label}">
      <circle cx="20" cy="20" r="20" fill="${color}"/>
      <text x="20" y="26" text-anchor="middle" font-size="15" font-weight="700" fill="#06101f"
        font-family="system-ui,sans-serif">${escapeHtml(initials(name))}</text>
    </svg>`;
  }

  // ── animated counters ─────────────────────────────────────────────────────
  // Real numbers from /api/marketplace's `stats` block, counted up on landing —
  // no hardcoded/fake stats. Skips animation entirely for prefers-reduced-motion.
  function animateCount(el, target) {
    const reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduceMotion || !target) {
      el.textContent = String(target || 0);
      return;
    }
    const duration = 900;
    const start = performance.now();
    function tick(now) {
      const progress = Math.min(1, (now - start) / duration);
      const eased = 1 - Math.pow(1 - progress, 3); // ease-out cubic
      el.textContent = String(Math.round(target * eased));
      if (progress < 1) requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  }

  // ── rendering ─────────────────────────────────────────────────────────────
  const app = document.getElementById("app");
  const brandEl = document.getElementById("brand-name");
  const topbarActions = document.getElementById("topbar-actions");

  function renderTopbar() {
    brandEl.textContent = (state.marketplace && state.marketplace.name) || "Digital Twin";
    if (!state.persona) {
      topbarActions.innerHTML = "";
      return;
    }
    topbarActions.innerHTML = `
      <span class="persona-chip">${avatarSvg(personaHeadline(state.persona.fields), 22)}
        You are ${escapeHtml(personaHeadline(state.persona.fields))}</span>
      <button class="secondary small-link" id="btn-switch-role">Switch role</button>
    `;
    document.getElementById("btn-switch-role").onclick = resetToLanding;
  }

  function roleOf(slug) {
    const pt = (state.marketplace.participant_types || []).find((p) => p.slug === slug);
    return pt ? pt.role : "";
  }

  function render() {
    renderTopbar();
    if (state.error) {
      app.innerHTML = `<div class="error-box">${escapeHtml(state.error)}<div style="margin-top:14px">
        <button class="secondary" id="btn-dismiss-error">Dismiss</button></div></div>`;
      document.getElementById("btn-dismiss-error").onclick = () => {
        state.error = null;
        render();
      };
      return;
    }
    if (state.busy) {
      app.innerHTML = `<div class="loading">Working…</div>`;
      return;
    }
    if (state.screen === "landing") return renderLanding();
    if (state.screen === "dashboard") return renderDashboard();
    if (state.screen === "match") return renderMatch();
    if (state.screen === "deal") return renderDeal();
  }

  function renderLanding() {
    const m = state.marketplace;
    const cards = (m.participant_types || [])
      .map(
        (pt) => `
        <button class="role-card" data-slug="${pt.slug}">
          <div class="icon">${ROLE_ICON[pt.role] || "⭐"}</div>
          <div class="label">${escapeHtml(pt.name)}</div>
          <div class="role-tag">${escapeHtml(pt.role)}</div>
        </button>`
      )
      .join("");
    const stats = m.stats || {};
    app.innerHTML = `
      <div class="hero">
        <h1>${escapeHtml(m.name)}</h1>
        <p>${escapeHtml(m.description || "")}</p>
        <div class="stat-row">
          <div class="stat"><span class="stat-value" id="stat-participants">0</span><span class="stat-label">participants</span></div>
          <div class="stat"><span class="stat-value" id="stat-active-deals">0</span><span class="stat-label">deals in progress</span></div>
          <div class="stat"><span class="stat-value" id="stat-completed-deals">0</span><span class="stat-label">deals completed</span></div>
        </div>
        <p style="color:var(--text-dim)">Who are you in this market? Pick a role to experience the
        marketplace through the eyes of a synthetic participant.</p>
      </div>
      <div class="role-grid">${cards}</div>
      <p class="hero synthetic-note">Every persona here is synthetic (watermarked, never a real
      participant) and only exists because this instance is in demo mode. Stats above are live,
      pulled from this instance's real data — not placeholders.</p>
    `;
    animateCount(document.getElementById("stat-participants"), stats.participant_count || 0);
    animateCount(document.getElementById("stat-active-deals"), stats.active_deals || 0);
    animateCount(document.getElementById("stat-completed-deals"), stats.completed_deals || 0);
    document.querySelectorAll(".role-card").forEach((btn) => {
      btn.onclick = () => assignPersona(btn.dataset.slug);
    });
  }

  function renderDashboard() {
    const p = state.persona;
    let matchRows;
    if (state.matchesError) {
      matchRows = `<div class="meta">Matches aren't available yet: ${escapeHtml(state.matchesError)}</div>`;
    } else if (state.matches.length) {
      matchRows = state.matches
        .map(
          (m, i) => `
        <button class="match-row" data-idx="${i}">
          <span class="match-row-identity">${avatarSvg(personaHeadline(m.fields), 28)}
            ${escapeHtml(personaHeadline(m.fields))} <span class="meta">(${escapeHtml(m.participant_type)})</span></span>
          <span class="score">${Math.round(m.score * 100)}%</span>
        </button>`
        )
        .join("");
    } else {
      matchRows = `<div class="meta">No candidate matches yet for this persona.</div>`;
    }

    app.innerHTML = `
      <div class="card">
        <div class="card-identity">${avatarSvg(personaHeadline(p.fields), 48)}
          <div><h2>${escapeHtml(personaHeadline(p.fields))}</h2>
          <span class="badge">${escapeHtml(p.participant_type)}</span></div>
        </div>
        ${fieldGrid(p.fields)}
      </div>
      <div class="confidential-note">
        ⚠️ This profile and everything below it is confidential. Nobody sees it publicly
        until a match is made — and even then, only what you and the other party mutually
        opt in to reveal.
      </div>
      <div class="card">
        <h3>Candidate Matches (${state.matches.length})</h3>
        <div class="match-list">${matchRows}</div>
      </div>
    `;
    document.querySelectorAll(".match-row").forEach((btn) => {
      btn.onclick = () => openMatch(state.matches[Number(btn.dataset.idx)]);
    });
  }

  function comparisonTable(match) {
    const bd = match.score_breakdown || {};
    if (bd.slots) {
      const rows = Object.entries(bd.slots)
        .map(
          ([name, s]) => `<tr><td>${escapeHtml(titleCase(name))}</td>
            <td>${Math.round(s.score * 100)}%</td><td>weight ${s.weight}</td></tr>`
        )
        .join("");
      const gateRows = (bd.gates || [])
        .map(
          (g) => `<tr><td>${escapeHtml(titleCase(g.name))} (gate)</td>
            <td colspan="2"><span class="badge ${g.passed ? "good" : "bad"}">${g.passed ? "✅ passed" : "❌ " + escapeHtml(g.reason || "failed")}</span></td></tr>`
        )
        .join("");
      return `<table class="compare"><tr><th>Dimension</th><th>Match</th><th></th></tr>${rows}${gateRows}</table>`;
    }
    // Fallback: no scoring profile configured for this pairing — show fields side by side.
    const mine = state.persona.fields || {};
    const theirs = match.fields || {};
    const keys = Array.from(new Set([...Object.keys(mine), ...Object.keys(theirs)])).filter(
      (k) => k !== "description"
    );
    const rows = keys
      .map(
        (k) => `<tr><td>${escapeHtml(titleCase(k))}</td><td>${escapeHtml(fieldValue(mine[k]))}</td>
          <td>${escapeHtml(fieldValue(theirs[k]))}</td></tr>`
      )
      .join("");
    return `<table class="compare"><tr><th>Field</th><th>You</th><th>Them</th></tr>${rows}</table>`;
  }

  function renderMatch() {
    const m = state.activeMatch;
    app.innerHTML = `
      <button class="secondary" id="btn-back">← Back to matches</button>
      <div class="card" style="margin-top:14px">
        <div class="card-identity">${avatarSvg(personaHeadline(m.fields), 48)}
          <div><h2>Capability Match</h2>
          <span class="badge good">${Math.round(m.score * 100)}% match confidence</span></div>
        </div>
        ${comparisonTable(m)}
      </div>
      <div class="actions-row">
        <button class="primary" id="btn-start-deal">Start a Confidential Conversation →</button>
      </div>
    `;
    document.getElementById("btn-back").onclick = () => setScreen("dashboard");
    document.getElementById("btn-start-deal").onclick = startDeal;
  }

  function statusBadge(status) {
    const cls = { handoff: "good", brief_ready: "good", cancelled: "bad", closed: "bad" }[status] || "warn";
    return `<span class="badge ${cls}">${escapeHtml(status)}</span>`;
  }

  function renderDeal() {
    const d = state.deal;
    const cur = d.current_version;
    const iAmAcked = cur && (cur.acknowledged_by || []).some((uid) => uid === state.persona.user_id);
    const parties = (d.parties || []).filter((p) => p.status === "active");
    const disclosure = d.disclosure_level;

    const steps = ["anonymous", "named", "deal_context"];
    const stepper = steps
      .map((s) => {
        const idx = steps.indexOf(s);
        const curIdx = steps.indexOf(disclosure);
        const cls = idx < curIdx ? "done" : idx === curIdx ? "active" : "";
        return `<span class="step ${cls}">${escapeHtml(titleCase(s))}</span>`;
      })
      .join("");

    let actions = "";
    if (cur && !iAmAcked && cur.content_hash) {
      actions += `<button class="primary" id="btn-ack">Acknowledge this version</button>`;
    }
    if (d.status !== "closed" && d.status !== "cancelled") {
      actions += `<button class="secondary" id="btn-fastforward">Fast-forward other party (demo)</button>`;
    }
    if (disclosure === "anonymous" && d.current_milestone && d.status !== "closed" && d.status !== "cancelled") {
      actions += `<button class="secondary" id="btn-reveal">Opt In to Reveal Identity</button>`;
    }
    if (d.status === "brief_ready" || d.status === "handoff") {
      actions += `<button class="primary" id="btn-brief">View Deal Brief →</button>`;
    }

    const counterparts = parties.filter((p) => p.user_id !== state.persona.user_id);

    app.innerHTML = `
      <div class="stepper">${stepper}</div>
      <div class="card">
        <h2>Deal ${statusBadge(d.status)}</h2>
        <div class="badge">${parties.length} active part${parties.length === 1 ? "y" : "ies"}</div>
        ${reputationRow(counterparts)}
        ${cur ? `<div class="narrative" style="margin-top:14px">${escapeHtml(cur.narrative || "")}</div>` : "<p>No story version yet.</p>"}
        ${cur && cur.required_acknowledgers ? `<p class="meta" style="color:var(--text-dim);font-size:12px;margin-top:10px">
          Acknowledged by ${cur.acknowledged_by.length}/${cur.required_acknowledgers.length} required parties.
          ${cur.acknowledgment_wording ? escapeHtml(cur.acknowledgment_wording) : ""}</p>` : ""}
      </div>
      <div class="actions-row">${actions}</div>
      ${d.status === "handoff" ? ratingCard(counterparts) : ""}
      ${state.brief ? renderBrief() : ""}
    `;
    const ackBtn = document.getElementById("btn-ack");
    if (ackBtn) ackBtn.onclick = () => acknowledgeCurrent();
    const ffBtn = document.getElementById("btn-fastforward");
    if (ffBtn) ffBtn.onclick = () => demoAgree();
    const revealBtn = document.getElementById("btn-reveal");
    if (revealBtn) revealBtn.onclick = () => revealIdentity();
    const briefBtn = document.getElementById("btn-brief");
    if (briefBtn) briefBtn.onclick = () => loadBrief();
    document.querySelectorAll(".rate-btn").forEach((btn) => {
      btn.onclick = () => rateCounterpart(btn.dataset.uid, Number(btn.dataset.score));
    });
  }

  // Role-labeled, not name-labeled — reputation stays visible at every disclosure
  // level (including anonymous) without leaking identity through it (it follows
  // the same "capability, not identity" rule composer.py applies to the narrative).
  function reputationRow(counterparts) {
    if (!counterparts.length) return "";
    const items = counterparts
      .map((p) => {
        const rep = state.partyReputations[p.user_id];
        const label = titleCase(p.participant_type || p.role || "counterpart");
        const summary = rep && rep.rating_count
          ? `★ ${rep.average_score.toFixed(1)} (${rep.rating_count} rating${rep.rating_count === 1 ? "" : "s"})`
          : "No ratings yet";
        return `<span class="badge">${escapeHtml(label)}: ${escapeHtml(summary)}</span>`;
      })
      .join(" ");
    return `<div style="margin-top:10px">${items}</div>`;
  }

  function ratingCard(counterparts) {
    const rows = counterparts
      .map((p) => {
        const label = titleCase(p.participant_type || p.role || "counterpart");
        const stars = [1, 2, 3, 4, 5]
          .map((n) => `<button class="secondary rate-btn" data-uid="${p.user_id}" data-score="${n}">${n}★</button>`)
          .join(" ");
        return `<div style="margin-top:10px"><strong>${escapeHtml(label)}</strong><div class="actions-row">${stars}</div></div>`;
      })
      .join("");
    return `<div class="card"><h3>Rate this deal</h3>
      <p class="meta" style="color:var(--text-dim);font-size:13px">Available now that the deal has
      reached handoff (post-transaction evaluation).</p>${rows}</div>`;
  }

  async function rateCounterpart(ratee_user_id, score) {
    await withBusy(async () => {
      await call(`/api/deals/${encodeURIComponent(state.deal.id)}/rate`, {
        method: "POST",
        body: { ratee_user_id, score },
      });
      await loadPartyReputations(state.deal);
    });
  }

  function renderBrief() {
    return `<div class="card">
      <h3>Deal Brief</h3>
      <div class="brief-markdown">${escapeHtml(state.brief.markdown)}</div>
    </div>`;
  }

  // ── actions ───────────────────────────────────────────────────────────────
  function setScreen(s) {
    state.screen = s;
    render();
  }

  function resetToLanding() {
    Object.assign(state, {
      accessToken: null,
      persona: null,
      matches: [],
      matchesError: null,
      activeMatch: null,
      deal: null,
      brief: null,
      partyReputations: {},
      screen: "landing",
      error: null,
    });
    render();
  }

  async function withBusy(fn) {
    state.busy = true;
    render();
    try {
      await fn();
    } catch (e) {
      state.error = e.message;
    } finally {
      state.busy = false;
      render();
    }
  }

  async function loadMarketplace() {
    await withBusy(async () => {
      state.marketplace = await call("/api/marketplace", { auth: false });
    });
  }

  async function assignPersona(slug) {
    await withBusy(async () => {
      const res = await call("/api/auth/demo-persona", {
        method: "POST",
        auth: false,
        body: { participant_type: slug },
      });
      state.accessToken = res.access_token;
      state.persona = { ...res.persona, user_id: res.user_id };
      // Persona assignment succeeding is the important part; a match-fetch failure
      // (e.g. the profile hasn't finished background indexing yet) shouldn't strand
      // the visitor on the role picker — show the dashboard with a visible notice
      // instead of the full-page error screen.
      state.matchesError = null;
      try {
        const matches = await call(
          `/api/profiles/${encodeURIComponent(slug)}/${encodeURIComponent(res.persona.profile_id)}/suggested-matches?limit=10`
        );
        state.matches = matches.results || [];
      } catch (e) {
        state.matches = [];
        state.matchesError = e.message;
      }
      state.screen = "dashboard";
    });
  }

  function openMatch(match) {
    state.activeMatch = match;
    setScreen("match");
  }

  async function startDeal() {
    await withBusy(async () => {
      const m = state.activeMatch;
      const target = await call(`/api/profiles/${encodeURIComponent(m.participant_type)}/${encodeURIComponent(m.id)}`);
      const deal = await call("/api/deals", {
        method: "POST",
        body: { counterparty_user_id: target.user_id },
      });
      state.deal = deal;
      state.brief = null;
      state.screen = "deal";
      await loadPartyReputations(deal);
    });
  }

  async function loadPartyReputations(deal) {
    // Public lookup, no auth needed — and best-effort: a reputation-fetch failure
    // shouldn't block the deal screen from rendering.
    const uids = (deal.parties || []).map((p) => p.user_id);
    const entries = await Promise.all(
      uids.map(async (uid) => {
        try {
          return [uid, await call(`/api/reputation/${encodeURIComponent(uid)}`, { auth: false })];
        } catch (_) {
          return [uid, null];
        }
      })
    );
    state.partyReputations = Object.fromEntries(entries.filter(([, v]) => v));
  }

  async function acknowledgeCurrent() {
    await withBusy(async () => {
      const cur = state.deal.current_version;
      state.deal = await call(`/api/deals/${encodeURIComponent(state.deal.id)}/respond`, {
        method: "POST",
        body: { type: "acknowledge", content_hash: cur.content_hash },
      });
    });
  }

  async function demoAgree() {
    await withBusy(async () => {
      state.deal = await call(`/api/deals/${encodeURIComponent(state.deal.id)}/demo/agree`, { method: "POST" });
    });
  }

  async function revealIdentity() {
    await withBusy(async () => {
      state.deal = await call(`/api/deals/${encodeURIComponent(state.deal.id)}/consent`, {
        method: "POST",
        body: { scope: "disclosure_advance" },
      });
    });
  }

  async function loadBrief() {
    await withBusy(async () => {
      state.brief = await call(`/api/deals/${encodeURIComponent(state.deal.id)}/brief`);
    });
  }

  // ── boot ──────────────────────────────────────────────────────────────────
  loadMarketplace();
})();
