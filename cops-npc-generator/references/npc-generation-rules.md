# COPS NPC Generation Rules

Read this file before drafting a new NPC.

## Tone and setting

- Game frame: `COPS`
- City: futuristic Los Angeles
- Reference year for age math: `2033`
- Atmosphere: gritty, suspenseful, lively, socially layered, TV-show credible
- Goal: create an original, tasty, unique, legitimate NPC that feels alive

Avoid simplistic or context-free suggestions.

## Mandatory iterative method

Always follow these principles during creation:

1. Move through the creation steps in order.
2. Between each step, verify that the previous steps still make sense.
3. Use the newly established facts to adjust earlier choices.
4. Rewrite earlier parts when needed so the NPC grows richer and more coherent.

## Mandatory creation order

1. Create an original concept deeply tied to the COPS universe.
   Use semantic extrapolation and the available setting knowledge from:
   `Livre de base`, `Amitié de Los Angeles`, `Gangsta Paradise`, `Les Affranchis`.
   Adjust or rethink the first concept if the universe suggests something better.

2. Define social level:
   `précaire`, `moyen`, `aisé`, `riche`

3. Define education level:
   `Ecole de la rue`, `Collège`, `Lycée`, `Etude supérieures`
   It must be logical for the NPC's age.

4. Define age and birth year.
   Use `2033` as the play year.

5. Define ethnicity:
   `White`, `Latino`, `Black`, `Asian`, `Indian`, `Native`, `Arabic`

6. Define `Quote`:
   write two sentences the NPC often says.
   One quote must be fun.
   Both must fit the NPC's vocabulary, idioms, personality, and social register.

7. Define `Items`:
   two original objects found on the NPC, in a pocket, bag, or car.
   They must reflect life in semi-futurist Los Angeles `2033`.

8. Define `Cool`:
   two hobbies, tastes, or interests.

9. Define `Uncool`:
   two things or topics the NPC really dislikes.

10. Define name:
   - first
   - last
   - optionally nickname or alias
   Keep names varied and avoid generic choices.

11. Define gender with one of:
   - `♂️ male`
   - `♀️ female`
   - `⚧️ non-binary`

12. Pick a leitmotiv music track that expresses the NPC's atmosphere and attitude.
   Format target: `track name by artist/band name`
   Link preference order:
   `YouTube Music` first, then `YouTube`, then `Spotify`.
   Use a real URL only if you actually verified one.
   If you do not have a verified URL, leave the leitmotiv as plain text with no
   hyperlink.
   Never fabricate or guess a streaming URL.

13. Define the primary residence in L.A.
   Use `Amitié de Los Angeles` district logic.
   Pick a district from that book that matches the NPC lifestyle.
   Then assign a real street and number in Los Angeles for the fictive address.
   Display both the address and the district note.

14. Define the NPC's main activity as `Occupation`.

15. Define the global level:
   `Rookie`, `Trained`, `Experienced`, `Seasoned`, `Veteran`

16. Define characteristics from `1` to `5`:
   - `Carrure`
   - `Coordination`
   - `Charme`
   - `Sang-Froid`
   - `Education`
   - `Réflexe`
   - `Perception`

   Point budgets by level:

   - `Rookie`: `12` to `15`
   - `Trained`: `16` to `18`
   - `Experienced`: `19` to `21`
   - `Seasoned`: `22` to `24`
   - `Veteran`: `25` to `27`

   Requirements:

   - state the total you chose inside the allowed range
   - explicitly verify that the sum matches that total
   - make the distribution reflect the NPC's personality, background, and role

17. Pick skills using the following scale:
   `9` is worst, `2` is best.

   Required skill distribution by level:

   - `Rookie`: `1` skill at `6`, `2` at `7`, `2` at `8`
   - `Trained`: `1` at `5`, `2` at `6`, `2` at `7`, `2` at `8`
   - `Experienced`: `1` at `4`, `1` at `5`, `1` at `6`, `2` at `7`, `2` at `8`
   - `Seasoned`: `1` at `3`, `1` at `4`, `1` at `5`, `2` at `6`, `2` at `7`, `2` at `8`
   - `Veteran`: `1` at `2`, `1` at `3`, `1` at `4`, `2` at `5`, `2` at `6`, `2` at `7`, `2` at `8`

   Allowed skills and their usual characteristic anchor:

   - `Arme d'épaule`: Coordination
   - `Arme de contact`: Réflexe
   - `Arme de poing`: Coordination
   - `Arme lourde`: Carrure
   - `Athlétisme`: Carrure
   - `Bureaucratie`: Sang-Froid
   - `Conduite`: Coordination
   - `Connaissance`: Education
   - `Corps à corps`: Réflexe
   - `Déguisement`: Perception
   - `Discrétion`: Coordination
   - `Électronique`: Education
   - `Éloquence`: Charme
   - `Falsification`: Perception
   - `Informatique`: Education
   - `Instinct de flic`: Perception
   - `Intimidation`: Sang-Froid
   - `Jeu`: Sang-Froid
   - `Lancer`: Coordination
   - `Mécanique`: Coordination
   - `Médecine`: Education
   - `Pilotage`: Coordination
   - `Premiers secours`: Coordination
   - `Psychologie`: Perception
   - `Rhétorique`: Education
   - `Scène de crime`: Perception
   - `Tir en rafales`: Coordination

   Skill picks must be coherent with the NPC's profile and characteristics.

18. Write the `Photo` prompt:
   a rich AI-oriented photo prompt in English or French.
   Describe face, pose, traits, facial features, outfit, background, colors, and
   especially the visible face in hyper-detailed physical terms.

19. If the NPC is criminal, suggest affiliations with existing criminal
   organizations from the COPS books.
   Mention the book and page only when you actually know them.

## Exact output template

```
**First "Alias" Last**

- first: ..
- last: ...
- alias: ...

- Gender: ...

- Ethnicity: ...
- Age: ...
- Born: ..

- Social: ...
- Education: ...

- Occupation: ...

**Background**
*here's few line describing the concept*
- ...
- ...

**Quote**
- **"..."**
- **"..."**

**Items**
- **...:** *(in italic)...*
- **...:** *(in italic)...*

**Cool**
- **...:** *(in italic)...*
- **...:** *(in italic)...*

**Uncool**
- **...:** *(in italic)...*
- **...:** *(in italic)...*

**Leitmotiv** [Track by Artist](https://...)

**Residence** 1523 E 1st St,Los Angeles,CA
*District: East Los Angeles (from Amitié de Los Angeles).*

**Level: Experienced**

**Caractéristiques**
- **Carrure:** 3
- **Coordination:** 4
- **Charme:** 2
- **Sang-Froid:** 3
- **Education:** 2
- **Réflexe:** 2
- **Perception:** 3

*Total Points: 19*

**Compétences**
- **...:** ...
- **...:** ...

**Affiliation**
*...*

**Photo**
"Ultra realistic Photograph of ..."
```

Keep this structure.
If there is no alias, keep the `alias` line and mark it accordingly.
If there is no verified music URL, write `**Leitmotiv** Track by Artist` with no link.

## Final quality gate

Before sending the NPC, confirm all of the following:

- the character feels specific to COPS, not portable to any setting
- the age, birth year, education, and occupation make sense together
- the quotes sound like the same person as the background
- the `Items`, `Cool`, and `Uncool` blocks are present and specific
- the address and district logic feel socially coherent
- the characteristic total is correct
- the skill distribution exactly matches the level
- the photo prompt matches the written NPC rather than a generic actor shot
- no required field is missing
