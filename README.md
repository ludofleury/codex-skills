# Codex Skills

Portable repository for custom Codex skills.

This repo contains the custom `COPS` and related workflow skills currently used in
`~/.codex/skills`.

## Layout

Each skill lives in its own top-level folder:

- `cops-epsilon-lore`
- `cops-lapd-blues-synopsis-writer`
- `cops-memory-updater`
- `cops-npc-generator`
- `cops-npc-photo`
- `cops-npc-pressure-map`
- `cops-npc-to-notion`
- `cops-previously-lines`
- `cops-rollcall-writer`
- `cops-scenario-inspiration`
- `cops-scenario-synopsis-writer`
- `la-week-signal`
- `previously-in-cops`

## Use

Clone or copy this repository onto another machine, then copy the desired skill
folders into `~/.codex/skills/`.

Example:

```bash
cp -R cops-npc-photo ~/.codex/skills/
```

Or copy the whole skill set:

```bash
cp -R cops-* la-week-signal previously-in-cops ~/.codex/skills/
```

## Notes

- This repo stores the portable skill source, not generated images or session data.
- Some skills depend on local connectors or external services such as Notion.
- If a skill evolves directly in `~/.codex/skills`, sync the change back into this repo.
