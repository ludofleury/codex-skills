# Notion Search Playbook

Use this reference when a request needs live Notion research for the COPS
campaign and especially for Groupe Epsilon, Warden, LAPD Blues, roll call
scenes, or scenario continuity.

## First stops

Start from these anchors:

- Hub page: `MJ`
  - page: `https://www.notion.so/73b22068bf0b4e5eb04977d9abb07790`
- Group page: `Groupe Epsilon`
  - page: `https://www.notion.so/9ebd80d80e2f4562a6390d623cd76a17`
- Character page: `Carol "Warden" Murphy`
  - page: `https://www.notion.so/208db7bcb27c4d62aff00c497e49361c`

Use `MJ` as the database map. Use `Groupe Epsilon` as the best high-signal page
for team identity, memberships, and current internal politics. Use Warden's page
mostly as an identity card and affiliation entry point, not as the main source
of her arc.

## Database map

These are the main collections to route through:

- `Scenario`
  - database: `https://www.notion.so/5c6dd84006514cb1856c95156fcba680`
  - data source: `collection://8792161f-8e2c-4f50-92ef-92d943cb4572`
  - best for: session pages, roll call scenes, LAPD Blues, current plot beats,
    scenario-specific mentions
  - title property: `Titre`

- `Backstories`
  - database: `https://www.notion.so/46088fb8a1be4323af88646e818f2359`
  - data source: `collection://9f7371f3-0db9-472c-9822-95c24e32d38a`
  - best for: retroactive lore, background pages, connective tissue around a
    scenario, scene seeds that matter beyond one session
  - title property: `Name`

- `Cast`
  - database: `https://www.notion.so/221333cad96d40618adcc5b76cdbdd3a`
  - data source: `collection://33bd73cc-a14d-4fe0-bce6-cb5ea57bfb0c`
  - best for: NPC identity, affiliation, occupation, aliases, related pages
  - title property: `Nom complet`

- `Groups`
  - database: `https://www.notion.so/82e2d87c93e340e4ace06bf47ac5b77d`
  - data source: `collection://e1137024-a8aa-497d-9eb8-3fd4a1a4a0d1`
  - best for: factions, police units, alliances, enemies, members, political
    posture
  - title property: `Nom`

- `Events`
  - database: `https://www.notion.so/5f517a3b39194a21bd6190cd07e1e6f2`
  - data source: `collection://204105fe-3801-433e-8727-d45604e4ee03`
  - best for: chronology, dates, which actors and factions are involved, when a
    development enters the timeline
  - title property: `Event`

- `Cases`
  - database: `https://www.notion.so/f17d1b5aef0b4d79a3ce56800d60c835`
  - data source: `collection://0b933a69-dac4-4d25-819d-a759c64ab4da`
  - best for: the case layer behind scenarios, evidence/report links, primary
    vs secondary case structure
  - title property: `Name`

Secondary collections to remember when needed:

- `Evidences`
  - data source: `collection://8516bfc3-d2f1-4f50-a99c-7f979a8d133a`
- `Reports`
  - data source: `collection://dea658a2-84b1-4d8c-ae73-53fe5d753f44`

## Routing rules

Choose the first stop based on the user's question:

- If the user asks about a scenario, scene, roll call, or what happened during a
  session:
  - start with `Scenario`
  - then open the matching page
  - then consult `Backstories` if the scenario references older material or
    consequences outside the session

- If the user asks about a character or NPC:
  - start with `Cast`
  - if the NPC belongs to a unit or faction, fetch the related `Groups` page
  - if the arc evolves over time, also inspect `Scenario` and `Events`

- If the user asks about a team, faction, institution, or political pressure:
  - start with `Groups`
  - then expand to `Scenario` for scenes and `Events` for dated shifts

- If the user asks about chronology, evolution, or "how this changed over time":
  - start with `Scenario`
  - then `Backstories`
  - then `Events`

- If the user asks about operational threads, evidence, or what case is behind a
  scenario:
  - start with `Cases`
  - then follow `Scenario`, `Reports`, and `Evidences`

## Search order

Default search order:

1. Run `search` on the most likely collection or the whole workspace with the
   exact proper noun first.
2. If the result is ambiguous, retry with one alias or one alternate spelling.
3. Fetch the winning page.
4. Only after reading the page, broaden into related collections.

Avoid starting broad unless the user asks an intentionally wide question.

## Search mode

Prefer `workspace_search` for fast, exact retrieval:

- proper nouns
- exact scenario titles
- NPC names
- faction names
- known labels like `LAPD Blues`

Use `ai_search` only when the user is asking for a fuzzy concept and the exact
page name is unclear, for example:

- `the scenario where Warden gets politically boxed in`
- `the port case`
- `the storyline where Epsilon is used as a gray-zone tool`

Once AI search returns a candidate, fetch the page and continue with normal,
source-based reading.

## Query style

Prefer narrow search terms before thematic ones.

Good first queries:

- `Groupe Epsilon`
- `Carol Murphy`
- `Warden`
- `LAPD Blues`
- `roll call`
- exact scenario titles such as `Ink and Art`

Good second-pass queries:

- `Murphy`
- `Epsilon`
- `Skripnick`
- `Hawkins`
- `Perez`
- `Bixler`

Use broad thematic queries only after exact names fail:

- `audit`
- `commission`
- `port`
- `promotion`
- `pression politique`

## Known aliases and pivots

Use these pivots when the first search misses:

- Warden:
  - `Carol Murphy`
  - `Murphy`
  - `Warden`

- Groupe Epsilon politics:
  - `Groupe Epsilon`
  - `Epsilon`
  - `Skripnick`
  - `Hawkins`
  - `Carrington`
  - `Perez`
  - `Bixler`

- Scene grammar:
  - `LAPD Blues`
  - `roll call`
  - `salle de reunion`
  - `briefing`

- Scenario evolution:
  - exact scenario title first
  - then one distinctive internal thread from that scenario

## High-value pages for the Epsilon arc

When the request is about the campaign arc and not a single isolated page,
prioritize these pages if search returns them:

- `Groupe Epsilon`
- `Des pains et des jeux`
- `Variation 1`
- `La terre des promesses oubliées`
- `Ink and Art`
- `Hollywood 500`
- `Blue Blues`
- `Le Grizzli, l’Ours, le Loup, l’épi, la Guêpe et le Dragon.`

## LAPD Blues and roll call workflow

For LAPD Blues or roll call analysis:

1. Search `Scenario` with the exact phrase `LAPD Blues` or `roll call`.
2. Fetch the scenario page.
3. Inspect the beginning of the scenario first. These scenes are often at the
   start of the day or near the opening setup.
4. If the phrase is absent from search highlights, still scan the intro blocks
   because some scenes are implicit briefings rather than explicitly labeled.
5. Cross-check with `scenario-timeline.md` and `lapd-blues-patterns.md` after
   reading the live page so chronology and scene function stay aligned.

## Roll call pattern calibration

If the goal is to understand roll call grammar or to tune a writing skill, do
not stop after one strong example.

Sample across the arc:

- early directness:
  - `Des pains et des jeux`
- compressed operational voice:
  - `Variation 1`
- budget and mandate pressure:
  - `La terre des promesses oubliées`
- irritation and audit pressure:
  - `Ink and Art`
- mature logistical command:
  - `Hollywood 500`
- mature panoramic command:
  - `Blue Blues`

When synthesizing:

- identify what stays stable across scenes
- identify what changes with campaign phase
- identify what belongs to the leader and what belongs to the city pressure

Do not infer the whole pattern of Warden or Epsilon from `Blue Blues` alone,
even if it is the strongest single mature public-command example.

## SQL use

Use `query_data_sources` only when search is noisy, when multiple results share
similar names, or when you need a database sweep.

Useful title filters:

- `Scenario`: filter on `Titre`
- `Backstories`: filter on `Name`
- `Cast`: filter on `Nom complet`, then `Alias`, then `Nom`
- `Groups`: filter on `Nom`
- `Cases`: filter on `Name`
- `Events`: filter on `Event`

Example patterns to adapt:

```sql
SELECT url, "Titre"
FROM "collection://8792161f-8e2c-4f50-92ef-92d943cb4572"
WHERE "Titre" LIKE '%Warden%'
   OR "Titre" LIKE '%Epsilon%'
LIMIT 20
```

```sql
SELECT url, "Nom complet", "Alias", "Occupation"
FROM "collection://33bd73cc-a14d-4fe0-bce6-cb5ea57bfb0c"
WHERE "Nom complet" LIKE '%Murphy%'
   OR "Alias" LIKE '%Warden%'
LIMIT 20
```

```sql
SELECT url, "Nom", "Qualification", "Attitude vs COPS"
FROM "collection://e1137024-a8aa-497d-9eb8-3fd4a1a4a0d1"
WHERE "Nom" LIKE '%Epsilon%'
LIMIT 20
```

## Continuity workflow

When the user wants an interpretation rather than a lookup:

1. Find the live pages in `Scenario`, `Groups`, `Cast`, and `Backstories`.
2. Read in chronological order when multiple scenarios are involved.
3. Distinguish clearly between:
   - what the page states directly
   - what is inferred from repeated patterns
   - what belongs to the local lore synthesis
4. If Notion materially changes the understanding, update the local lore pack.

## Fallback strategy

If the first search fails:

1. Retry with one alias.
2. Search the whole workspace instead of a specific collection.
3. Search the adjacent entity type:
   - character -> `Groups`
   - group -> `Cast`
   - scenario -> `Backstories`
4. Search for a linked power figure rather than the target:
   - for Warden/Epsilon: `Skripnick`, `Hawkins`, `Perez`, `Bixler`
5. If still empty, state that the workspace search did not surface the page and
   continue from the closest verified anchor rather than inventing a source.
