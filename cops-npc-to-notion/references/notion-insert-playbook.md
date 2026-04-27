# Notion NPC Insert Playbook

Use this playbook when sending a COPS NPC into Notion.

## 1. Validate the NPC before any write

Confirm that the markdown contains all of these blocks:

- display name header
- `first`
- `last`
- `alias`
- `Gender`
- `Ethnicity`
- `Age`
- `Born`
- `Social`
- `Education`
- `Occupation`
- `Background`
- `Quote`
- `Items`
- `Cool`
- `Uncool`
- `Leitmotiv`
- `Residence`
- `Level`
- `Caractéristiques`
- `Compétences`
- `Affiliation`
- `Photo`

Also confirm:

- characteristic total is explicit
- skill distribution matches level
- no field is obviously truncated
- if a portrait is part of the request, exactly one final image was explicitly approved

## 2. Locate the destination database

Default target:

- database URL: `https://www.notion.so/221333cad96d40618adcc5b76cdbdd3a`
- data source URL: `collection://33bd73cc-a14d-4fe0-bce6-cb5ea57bfb0c`
- title property: `Nom complet`

Preferred order:

1. use the exact `Cast` URL above
2. if that target no longer resolves, search Notion for `Cast`
3. if needed, try nearby variants such as `casting`
4. fetch the result and identify the correct `data_source_id`

If search results are ambiguous, ask for the URL.

## 3. Fetch schema before creating anything

Never guess the title property name or auxiliary properties.

Fetch the database or data source first and inspect:

- the title property name
- text/select/number/date fields that may receive NPC metadata
- whether templates exist
- whether the database has a single or multiple data sources

## 4. Explicit Cast mapping

Use this exact mapping against the current schema.

- `Nom complet` (`title`) <- markdown display name
- `Prénom` (`text`) <- `first`
- `Nom` (`text`) <- `last`
- `Alias` (`text`) <- `alias`
- `Genre` (`select`) <- `Gender`
- `Ethnie` (`multi_select`) <- `Ethnicity`
- `Age` (`number`) <- `Age`
- `Niveau de vie` (`select`) <- `Social`
- `Education` (`select`) <- `Education`
- `Occupation` (`text`) <- `Occupation`
- `Background` (`text`) <- background prose
- `Citation` (`text`) <- the two quotes joined with line breaks
- `Inventaire` (`text`) <- the two item entries joined with line breaks
- `Cool` (`text`) <- the two cool entries joined with line breaks
- `Uncool` (`text`) <- the two uncool entries joined with line breaks
- `Leitmotiv` (`text`) <- track label, optionally followed by URL in plain text
- `Résidence` (`text`) <- address plus district note
- `Caractéristiques` (`text`) <- the full characteristics list plus total points
- `Compétences` (`text`) <- the full skills list

### Normalization rules

- `Genre` must match exactly one of:
  `♀️ female`, `♂️ male`, `⚧️ non-binary`
- `Ethnie` must match existing options exactly:
  `White`, `Latino`, `Black`, `Asian`, `Indian`, `Native`, `Arabic`
- even though `Ethnie` is a `multi_select`, this connector currently expects a
  single string input such as `Arabic` rather than a JSON array
- `Niveau de vie` must match exactly:
  `riche`, `aisé`, `moyen`, `précaire`
- `Education` must match an existing select option; normalize all higher-ed
  variants from the generator to `Études supérieures`
- if `alias` is explicitly absent, write `null` to `Alias`
- there is no writable birth-year property; keep `Born` in the page body only
- there is no standalone district property; keep district in `Résidence`
- there is no writable level property; keep `Level` in the page body only
- if the leitmotiv link is unverified, omit the URL and store only `Track by Artist`
- never write placeholder URLs to `Leitmotiv`
- when several verified links exist, prefer `YouTube Music`, then `YouTube`, then `Spotify`

### Relations and files

- `Affiliation` is a relation to `collection://e1137024-a8aa-497d-9eb8-3fd4a1a4a0d1`
- resolve affiliation names only by exact unambiguous match in that data source
- if no exact relation match exists, leave `Affiliation` empty and keep the full
  affiliation prose out of the page
- `Photo` is a file property and should only be written when the user provides an
  actual file or image URL; never put the text photo prompt into the file field
- if the current tool path cannot really upload the approved image into `Photo`,
  stop and report that limitation instead of pretending the image was attached

### Never write derived or system fields

Do not write:

- `Année de naissance`
- `Sécurité Sociale`
- `Dossiers`
- `Implications`
- `Stories`
- `Né le`
- `Né à`
- `Mort le`

Do not force values into guessed properties or mismatched option names.

## 5. Duplicate handling

If a page with the same title already exists:

- update it only if the user asked for an update
- otherwise ask whether to update or create a duplicate

Do not overwrite silently.

## 6. Create or update

For new pages:

- use the correct `data_source_id`
- set the title property
- set the mapped properties above
- leave the page content empty by default
- attach the approved portrait only if the current tool path actually supports it

For updates:

- fetch the existing page first
- update the mapped properties conservatively
- do not overwrite free-form page notes unless the user explicitly asks
- do not replace an approved portrait with a new one unless the user asked for it

## 7. Completion report

After success, report:

- page URL
- create versus update
- properties written
- information left in page body only
