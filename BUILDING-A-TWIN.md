<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# Building a Twin — the suite, from idea to twin

> **Status:** draft, work in progress · **Owner:** Mustafa Uzumeri · **Established:** 2026-09-07 ·
> **Revised:** 2026-11-30
>
> **Audience:** a **sponsor** who owns a market, and a **developer** who will stand it up.

> **Work in progress.** The suite is published while it is still being written. Its documents are
> being tried on real builds and will be updated as the details are settled, so expect them to
> change. Each stage and each document below says how far it has got. Where a document failed you,
> say so in an issue on this repository.

**This page is the index.** The procedure is the
[build recipe](framework/manuals/wiki-to-twin-recipe.md), from the idea to the running twin. This
page names every document in the suite, puts each beside the stage of the recipe it serves, says who
reads it, and gives its state. It restates none of them. That completes the owner's ruling of
2026-11-17 that the recipe replaces the old reading path: what is left of the reading path is this
index.

> **The rule that decides what is in this set.** A document is in the guide if a stranger building
> their own market would need it. A document about *our* twins — which one is next, what the owner
> ruled — is programme, not guide, and is not part of the public repository. That is the same line
> the project's mission draws between *the engines* and *the recipe*, applied to the documents
> themselves.

---

## 0. The shape of the work

1. **Stage I · Idea.** The sponsor.
2. **Stages 0 to 6 · The wikis.** The sponsor and a developer. **The expensive one.**
3. **Track F · The front end, beside stages 0 to 8.** The sponsor and a developer. Starts from the
   anchor story; joins the twin at stage 9.
4. **Stage 7 · Pin the export.** The developer.
5. **Stage 8 · Hand to the twin.** The sponsor and the developer. **A one-way door:** the schema
   freezes here.
6. **Stage 9 · Assemble and deploy.** An operator and a developer.
7. **Stage E · Experiment and refine.** The sponsor and a developer. Repeated until the sponsor
   decides to go ahead, change the design or stop.

**Three facts decide most of your planning.**

1. **The knowledge is the long pole, and only the sponsor can supply it.** The screens start from
   an earlier twin's and are made the market's own beside the wiki work; the domain knowledge has
   no such starting point, and nobody else has it. Sponsors routinely
   guess the opposite (the
   [sponsor wiki guide](framework/manuals/sponsor-wiki-guide.md),
   §0).
2. **Knowledge lives in more than one place:** a general wiki for the field, a market wiki inside
   the twin, the participants' profiles and requests in the marketplace, and the vocabulary that ties
   them together. The [knowledge organization manual](framework/manuals/knowledge-organization-manual.md)
   says what goes where. Deciding it at stage I saves moving pages later.
3. **Provisioning runs once.** Renaming a field or adding a vocabulary value is free before the
   population is generated and expensive after it, because a watermarked population cannot be edited
   in place. The narrow expensive band is vocabulary and schema (the
   [market variables map](framework/reference/market-variables.md),
   *Which changes are one-way doors*).

**How long will it take?** The [estimating guide](framework/reference/twin-build-estimate.md) turns a
new market's answers into an estimate of scope, skills, hours, the order of the tasks and a schedule.

---

## 1. If you read only five

1. **[The README](README.md).** The map of the journey from an idea to a running twin: what each
   stage is for, how it is done and what is missing. Written for someone who has never seen this.
2. **[The build recipe](framework/manuals/wiki-to-twin-recipe.md).** The procedure, stage by stage,
   each stage with its state.
3. **[The knowledge organization manual](framework/manuals/knowledge-organization-manual.md).** Where
   each kind of knowledge lives, and what may flow between the places.
4. **[The sponsor wiki guide](framework/manuals/sponsor-wiki-guide.md).**
   For the sponsor: the half of the work only you can do.
5. **[The demo mode spec](framework/specs/demo-mode-spec.md).**
   What Mode 1 and Mode 2 actually are, and the seven screens both serve.

A developer adds the
[front-end developer reference](framework/manuals/frontend-dev-reference.md)
for track F. Everything below is the same path at working depth.

---

## 2. The suite, stage by stage

Each stage's state is the recipe's: proven in two wikis, proven once, built not yet measured, done by
hand, or not written. Each document's state is its own status.

### Stage I · Idea

**Stage state: done by hand.**

- **[The thin-market demo playbook](framework/specs/thin-market-demo-playbook.md), §§1–3.**
  Both · canonical.
  The four suppression mechanisms every screen must dramatize, and the twelve intake questions.
- **[The topic descriptor template](framework/reference/topic_descriptor.yaml).**
  Sponsor · template.
  **The intake form.** Started here, finished from the wiki.
- **[The knowledge organization manual](framework/manuals/knowledge-organization-manual.md), §3.**
  Both · draft.
  Which places the market's knowledge will live in, and whether a general wiki is built or drawn
  on.
- **[The market variables map](framework/reference/market-variables.md).**
  Both · draft.
  **What there is to decide, where each answer lives, and what breaks when it changes.** An index,
  never a copy.
- **The marketmap teardown (`/generate-marketmap`) and the Opportunity Catalog
  (`/add-catalog-entry`).** Sponsor · not public.
  Testing the idea (optional); recording it beside the others.

> **Write the anchor story first if you have not got one.** The proven order is story, then
> prospectus, then schema, then alignment review, and the story is the demo's acceptance test: a
> twin that would reject its own flagship characters has failed before it ships.

### Stages 0 to 6 · The wikis

**Stage state: see the recipe, stage by stage. This is the expensive one.**

- **[The build recipe](framework/manuals/wiki-to-twin-recipe.md), stages 0 to 6.**
  Developer.
  The procedure: charter, stand up, govern, seed, research, publish, close the lint.
- **[`/deeperpoint-wiki:charter`](plugins/deeperpoint-wiki/skills/charter/SKILL.md),** with its
  [template](plugins/deeperpoint-wiki/skills/charter/charter-template.md) and
  [question bank](plugins/deeperpoint-wiki/skills/charter/question-bank.md).
  Developer, with the sponsor · draft, revision 2; run on one wiki.
  Stage 0: the sponsor interview, the charter and the rulings log.
- **[`/deeperpoint-wiki:scan`](plugins/deeperpoint-wiki/skills/scan/SKILL.md).**
  Developer · draft, revision 2; nine scans on one wiki.
  Stage 4: a research scan into an intake note, and a second agent's quotation check.
- **[The wiki engine](plugins/deeperpoint-wiki/).**
  Developer.
  The plugin that carries the two skills above, and ingest, lint, query and the validator.
- **[The story form](framework/manuals/story-form.md).**
  Developer and sponsor · first version.
  How a story page is labelled: whether it happened, its evidence, who is named.
- **[The sponsor wiki guide](framework/manuals/sponsor-wiki-guide.md).**
  **Sponsor** · draft.
  What to gather, how to curate it, the tooling, the legal line on paywalled standards, and how to
  know when you are ready.
- **[Alternative route acquisition](framework/process/alternative-route-acquisition.md).**
  Sponsor and champion · draft.
  **The part almost nobody thinks to gather.** Gate-driven acquisition of the approved short-cuts
  that turn a blocked match into a viable deal.
- **The route register trail.** Developer · draft; not yet published.
  Running that acquisition for one twin as a documented trail, one version per gate.
- **[Evidence relevance tiers](framework/specs/evidence-relevance-tiers.md).**
  Both · draft.
  How evidence is graded, and why trade press is quarantined from the authoritative library.

> **Why alternative routes get their own document.** A hard gate written as a proxy (*"NADCAP
> required"* when the need is *assured control of a critical process*) suppresses viable matches
> **silently**. A false positive annoys two people; a false negative produces no artifact, no log
> line and no complaint. In a thin market that is not one bug among many, it is the disease itself.
> The governing rule: **a hard gate must name its alternative routes, or it is not allowed to be
> hard.**

### Stage 7 · Pin the export, and the market wiki

**Stage state: built once, not yet in use; the market wiki is not written.**

- **[The build recipe](framework/manuals/wiki-to-twin-recipe.md), stage 7.**
  Developer · built once.
  The twin reads a named commit of the export, advances it only at a milestone, and rebuilds at the pin.
- **[The knowledge organization manual](framework/manuals/knowledge-organization-manual.md), places
  1 to 3.** Both · draft.
  What belongs in the general wiki and what in the market wiki.

### Stage 8 · Hand to the twin

**Stage state: not written. Neither configuration nor population has a guide yet.**

**Configuration.**

- **[The common metadata guide](framework/manuals/common-metadata-guide.md).**
  Operator · draft.
  **One vocabulary, three engines, and no error message when they disagree.** §5 is the one-way
  doors; §8 is the short version for sponsors.
- **[The deal framework taxonomy](framework/specs/deal-framework-taxonomy.md).**
  Sponsor and developer · draft.
  The five ways a deal starts, and how much negotiation machinery each needs — usually far less than
  expected.
- **[The integration contracts](framework/integration-contracts/).**
  Developer · canonical.
  The fixed structural interfaces between the three engines.
- **[The knowledge organization manual](framework/manuals/knowledge-organization-manual.md), place 6.**
  Both · draft.
  The vocabulary, the descriptor and the gates, and where each comes from.

> ⚠️ **Configuration has no guide, and it is the densest vertical-specific judgment in the build.**
> Weights, slots, hard gates and tiers in `marketplace.yaml` are group 6 of the variable map, which
> marks it **🔴 guide not written**. Until it exists, work from the playbook's parameter table.

**Population.**

- **The Mode 1 admin manual, §§5–6.**
  Operator · draft; held back for correction, not yet published.
  Generation spec, controlled incompleteness, and the **non-negotiable** watermark step.
- **[The population ingest contract](framework/integration-contracts/clientsynth-to-cosolvent.md).**
  Developer · canonical.
  Open by design, so any generator may satisfy it.
- **[The knowledge organization manual](framework/manuals/knowledge-organization-manual.md), places 4
  and 5.** Both · draft.
  What a profile holds, and what belongs to a request or a deal instead.

> ⚠️ **Population also has no guide** (group 7 of the variable map). And the plausibility check here
> is the one a domain expert must perform: a population that is statistically correct and culturally
> implausible is the failure nobody on the build side can see.

### Beside stages 0 to 8 · Track F, the front end

**Track state: done by hand, in two twins. No standard starting point is set** (owner's ruling,
2026-11-29).

- **[The build recipe](framework/manuals/wiki-to-twin-recipe.md), track F.**
  Developer and sponsor · draft.
  The method in nine steps: the walk from the anchor story, the framing and words, the look, the
  starting point and its log, the knowledge on screen, the invariants, a seat for the audience, the
  walk on the twin's data, and a browser test with three readings.
- **[The demo mode spec](framework/specs/demo-mode-spec.md).**
  Developer · canonical.
  The seven screens every market has, and how Mode 1 and Mode 2 serve them.
- **[The front-end developer reference](framework/manuals/frontend-dev-reference.md).**
  **Developer** · draft.
  The screen-to-call map, the server-side hooks that decide whether a route exists at all, and **§4,
  the two invariants a front end can break by accident.** Updated 2026-12-18 for the engine; not
  checked against what the second twin's front end learned.
- **[The reference client, `demo-ui/`](demo-ui/).**
  Developer.
  One of three starting points. Dependency-free, verified by driving a real browser against a real
  stack, vertical-agnostic by construction.
- **The two twins' front ends.** Developer · private repositories.
  The other two starting points, and the worked examples the track is drawn from: the
  capacity-exchange twin's static seven screens, and the trades job-matching twin's live
  application, with its instrumentation log and the review of its feature inventory.

> ⚠️ **There is no front-end template, and none is planned** (owner's ruling, 2026-11-30). A twin is
> assembled by an AI coding agent from the recipe and an example, then checked; the checks are not
> written. The template the Mode 1 manual describes (its gap M1-GAP-7) will not be built. Each twin
> so far has forked an earlier front end.

### Beside stages 0 to 8 · Track R, risk handling

**Track state: outline; its protection pages tried once** (owner's rulings, 2026-12-19). For markets where something
outside a deal, such as an exchange rate or a tariff, can stop two parties who have agreed.

- **[The build recipe](framework/manuals/wiki-to-twin-recipe.md), track R.**
  Sponsor and developer · outline.
  Seven steps: name the risks that bind, write a protection page for each, write the page on
  regulated services, decide how far the marketplace goes (four levels), give an agreed term its
  eight fields, build any services to the rules, and show it in the twin.
- **[The protection page form](framework/manuals/protection-page-form.md).**
  Developer and sponsor · second version, revised after its first three pages.
  The fields and fixed headings of the page that records how a trade carries one outside risk.

> ⚠️ **Only the first level can be done with the tools as they are, and only in part.** A wiki can
> hold the pages and a deal can be made to record a risk term. The marketplace engine does not yet
> raise the question from the page. Levels 2 to 4 are built for each market, and none has been.

### Stage 9 · Assemble and deploy

**Stage state: not written; the admin manuals govern it. The suite's rule has been Mode 1 first;
whether it still holds is open.**

For a twin built before a sponsor exists, the suite has made Mode 1 the whole of the first release:
the front end is written against the Mode-1 cache contract so that the same screens later point at a
live engine without a rewrite. That keeps hosting, auth and abuse surface off the critical path until
a sponsor exists, and it keeps the choice of whether to ever build Mode 2 free. The second twin did
not keep to it: within its first week its screens moved to the live application, and its cache has
had no display since (the recipe, track F, step 4).

- **The Mode 1 admin manual.**
  Operator · draft; held back for correction, not yet published.
  The full static build: descriptor, knowledge pack, schema, population, watermark, precompute,
  seven screens, release gate. **§10, the eight no-backtrack rules, decides whether Mode 2 is a
  checklist or a rebuild.**
- **[Deployment requirements](framework/reference/deployment-requirements.md).**
  Operator · draft.
  What a host actually needs. **Mode 1 needs nothing**; Mode 2 needs about 5–6 GB with a hosted LLM
  API and **no GPU**.
- **The Mode 2 admin manual.**
  Operator · draft; held back for correction, not yet published.
  Standing up the live stack, flow by flow, with every unsupported operation marked inline.
- **The Mode 2 gap worklist.**
  Developer · held back for correction, not yet published.
  **What the engine cannot yet do.** Tier A blocks a Mode-2 market; Tier B makes the stories true;
  Tier C is consciously deferred.
- **[The story progression system](framework/specs/story-progression-system.md).**
  Developer · canonical.
  The deal-assembly design: a deal is a chain of story versions the parties jointly witness, and the
  first template-complete milestone **is** the Deal Brief.

### Stage E · Experiment and refine

**Stage state: outline, not tried.**

- **[The build recipe](framework/manuals/wiki-to-twin-recipe.md), stage E.**
  Sponsor and developer · outline.
  Changing the wiki, the invented participants, the rules and the screens, and comparing the results,
  before a real participant depends on them.

### Beside the path · Ask

- **[The build recipe](framework/manuals/wiki-to-twin-recipe.md), Ask.**
  Developer and sponsor · built, not yet measured.
  A question page over the wiki, and a list of what it could not answer; a check, or a standing
  service.

### When the engine does not have what you need

- **[The design process](framework/process/design-process.md).**
  The membrane discipline: mechanism versus policy, the rule of two, the three-rung ladder. **Read
  before proposing an engine change.**
- **[The promotion ledger](framework/process/promotion-ledger.md).**
  The live record of what has graduated and what has not.

**The order of resort:**

1. Check `/docs` on the running instance.
2. Check whether it is a
   [hook](framework/manuals/frontend-dev-reference.md)
   rather than a missing feature.
3. Ask whether it is vertical-specific, in which case it is configuration.
4. Only then is it an engine change.

**Do not work around it in the front end.** A capability implemented in one market's UI is invisible
to every other market and to the ledger.

---

## 3. The honest state — read this before you promise anything

The suite is written against the engines as they are, and it marks its own gaps inline.

- **Mode 1 is real and complete.** A folder of static files over `file://`. No server, no database,
  no API key, no network at demo time. It survives a venue's wifi and a reviewer with no accounts.
- **Mode 2 is partial, and the manual says where.** Every ⛔ block in the Mode 2 admin manual points
  at a numbered gap in the Mode 2 gap worklist. A Mode-2 instance with open exceptions can run
  **private, expectations-set demos**. It must not be promoted as a working confidential
  marketplace.
- **Two invariants are not fully enforced by the engine.** **Consent:** a deal counterparty is now
  held sealed until both opt in, but discovery search does not use that rule, and not every path is
  covered (**S0-2** in the project roadmap, a programme
  document that is not public). **The visible synthetic
  mark** is not applied at render time (**S0-1**). A front end must respect both by convention,
  which is exactly the arrangement one careless commit removes.
- **The matching engine reads no wiki.** It matches on profiles and requests. Wiki knowledge reaches
  a user through Ask and through the match story's market context (the knowledge organization
  manual, section 5).
- **The front end has a method and, by ruling, no template.** Track F is written from two twins
  that built their screens differently, one static and one live; the checks that would hold its
  rules are not written, and neither is how demonstration screens become production screens.

> **Trust the running engine for what works.** The gap worklist was last revised on 2026-11-20;
> whether it has been resurveyed against the running engine since the deal and knowledge modules
> changed is not checked here. Check `/docs` on your instance. The same kind of survey produced
> [the implementation status](framework/integration-contracts/IMPLEMENTATION-STATUS.md)
> for the integration contracts.

---

## 4. What is deliberately not in this set

- **The programme:** mission, project plan, roadmap, development process, onboarding. Why *our*
  twins exist and in what order; it is ours, not a builder's. One part of the mission does constrain
  a builder, the **sharing boundary**: what is shared is the engines and this recipe; the domain
  wikis, the synthetic populations and each twin's market layer are not. An adopter brings their own.
- **Per-twin planning:** implementation plans, prospectus, alignment reviews, competitive analysis.
  Instances, not method. They belong in the market's own repositories: one for its wiki and one for
  its twin, or, for a simple market, the twin's alone, with the wiki inside it.
- **Live investigations.** Dated working papers whose findings no canon document has absorbed yet.
  Open agenda, not instruction.
- **Superseded material.** Archived documents. Nothing in them is current.
- **Three manuals held back for correction:** the Mode 1 admin manual, the Mode 2 admin manual and
  the Mode 2 gap worklist. Named above where they apply; published once corrected.

**Published while still under trial:** this index, the recipe's stage I and its track F, the
knowledge organization manual, the estimating guide, the wiki engine's `charter` and `scan` skills,
and the story form. They are here so that they can be read and corrected, and they will change as
the details are settled.

[The framework docs guide](framework/manuals/framework-docs-guide.md)
covers how to add a document. It is maintenance of the collection, not of a market.

**Business-model, pricing and licensing-strategy material is not in this set at all,** because this
is a set an adopter reads.

---

## 5. Keeping this set honest

1. **A guide is the operator-facing layer over a spec, never a replacement for it.** The metadata
   guide sits over the integration contracts; the wiki guide over the acquisition process. When a
   guide and a spec disagree, **the spec says what the interface is** and the guide gets corrected.
2. **A guide that has gone stale is worse than one never written, because it is believed.** The set
   is revised after each twin, not continuously, and each revision states plainly what the previous
   version got wrong.
3. **Every change to a document in the suite is recorded,** with the critique or ruling that caused
   it in its own words, in a revision log the maintainers keep; the commit that makes the change
   says what moved.

> **The suite passes when someone builds a working market from it without asking a question we did
> not anticipate.**

---

## See also

- [The README](README.md): the map of the whole journey, and the place to start.
- [Developer notices](notices/README.md): gaps found in the engines.
- [The framework index](framework/README.md): every framework document, with its status and owner,
  generated automatically.
- [The wiki engine](plugins/deeperpoint-wiki/README.md): its skills, and how to install it.
