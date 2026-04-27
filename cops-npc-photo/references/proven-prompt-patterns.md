# Proven Prompt Patterns

Use this file when writing a new COPS NPC portrait prompt after reading
`raw-photo-rules.md`.

These patterns come from three prompts that produced good results in this workflow:

- Noe "Nono" Ibarra
- Troy "Mallet" Kincaid
- Lt. Imani "Torque" Ortega

## What worked across all three

### 1. Lead with realism and device feel

Start early with:

- `Ultra-realistic documentary photo`
- `believable as a real iPhone photo`
- `4:3 framing`

This frames the image as a captured moment instead of a character illustration.

### 2. Lock the world before the person

The strongest prompts placed the viewer in:

- a specific district of Los Angeles
- a believable time of day
- a social micro-location
- concrete background evidence

Good examples of background evidence:

- faded stucco
- chain-link fence
- cracked asphalt
- youth program flyers
- vending machine
- unmarked vehicle
- practical street lighting

This is better than abstract atmosphere words like `gritty` or `dark`.

### 3. Define class and function through the environment

The prompt should reveal who the NPC is by where they plausibly stand:

- Noe works because the community center proves youth, poverty, care work, and practical intelligence
- Troy works because the motel-side apartment block proves low-rent violence and unstable off-book work
- Ortega works because the narcotics surveillance perimeter proves pressure, authority, and field professionalism

Environment is not decoration. It is evidence.

### 4. Describe the face as credible, not iconic

Best-performing cues:

- real skin texture
- visible fatigue
- slightly uneven features
- broken nose or old facial damage when fitting
- stress lines or scars
- tired or observant eyes

Avoid mythologizing language. The face should read as a real person first.

### 5. Keep clothing functional and socially legible

The best prompts did not merely say `wearing tactical gear` or `streetwear`.
They tied clothes to:

- budget
- job
- district
- professional use
- wear and tear

Examples:

- cheap practical hoodie and old sneakers
- dark security-style jacket and worn cargo pants
- black sportswear tactical jumpsuit with believable field gear

### 6. Use pose as narrative, not portraiture

Best results came from poses like:

- caught between tasks
- waiting for someone
- posted on surveillance
- standing near an entrance or vehicle

Avoid:

- squaring up to camera
- heroic stance
- deliberate portrait posture

### 7. Finish with a hard anti-style block

End prompts with explicit constraints like:

- not a model
- not fashion photography
- not glamour
- not stylized
- not saturated
- not cyberpunk neon
- not plastic skin
- not AI beauty bias

This consistently helps suppress poster-art drift.

## What each prompt taught us

## Noe pattern

Use for:

- teenagers
- civilians
- community-linked NPCs
- soft but real field tone

Why it worked:

- youth is grounded by tools, clothes, and neighborhood context
- kindness is visible without making the face pretty
- the setting carries as much identity as the body

Key lesson:

For younger NPCs, underplay style and overplay ordinary life.

## Troy pattern

Use for:

- enforcers
- ex-bouncers
- low-rent muscle
- unstable off-book operators

Why it worked:

- physical intimidation is framed as weight and wear, not spectacle
- the motel-side environment prevents action-movie drift
- cheap clothes keep the danger believable

Key lesson:

For violent NPCs, remove heroism and replace it with heaviness, damage, and routine.

## Ortega pattern

Use for:

- trained police
- narcotics
- surveillance
- tactical competence without superhero framing

Why it worked:

- operational context makes the tactical gear credible
- strong body cues are balanced by fatigue and ugly available light
- the image feels like working police, not branded operator fantasy

Key lesson:

For law-enforcement NPCs, realism comes from mission context and restraint, not from gear density.

## Reusable prompt skeleton

Use this base structure and customize each block.

```text
Ultra-realistic documentary photo, believable as a real iPhone photo, 4:3 framing, raw and credible, no cinematic stylization, no glamour.

Los Angeles, 2033. [district and exact micro-location]. [Concrete social and physical details]. [Believable near-future edge, but nothing flashy or sci-fi].

Subject: [name / role / age / ethnicity / gender expression when relevant]. [Body plausibility]. [Face realism cues]. [Behavioral impression]. [Why this person looks real in this role].

Clothing and gear: [practical clothing logic]. [Budget / profession / wear]. [Only the gear that the role truly justifies].

Pose and scene: [caught in action, between tasks, waiting, observing, posted]. [Natural posture]. [No posing]. [Background must feel specific to the NPC's life].

Lighting and camera feel: [available light / practical light / phone-camera realism / restrained color / slight imperfections].

Important constraints: not a model, not fashion photography, not glamour, not stylized, not saturated, not cinematic teal-orange, not plastic skin, not AI beauty bias.
```

## Fast correction rules

If the output is too pretty:

- add more fatigue
- add skin texture
- add asymmetry
- remove flattering light words

If the output is too generic:

- sharpen the district and micro-location
- add 3 to 5 concrete objects in the background
- make the clothes more budget-true

If the output is too cinematic:

- reinforce iPhone realism
- mention ugly practical lighting
- forbid poster framing and shallow depth-of-field

If the output is too tactical-fantasy:

- reduce gear count
- tie every piece of equipment to actual job function
- add boredom, waiting, or operational stillness
