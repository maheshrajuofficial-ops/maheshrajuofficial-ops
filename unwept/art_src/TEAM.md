# The UNWEPT art team

The illustrated book is produced by a small team of AI agents, each with one job
and a set of files it owns. The orchestrator (the main Claude session) writes the
briefs, reviews every render, integrates the work and commits it.

| Role | Owns | Job |
|---|---|---|
| Orchestrator / editor | `build.py`, `panels.py`, `comic.css`, `cast/__init__.py`, `cast/ART_DIRECTION.md`, `cast/briefs/` | Sets direction, reviews renders, integrates, builds and exports the book |
| Lead character artist | `cast/kit.py`, `cast/KIT.md`, `cast/wren.py` | The shared drawing kit and the protagonist (Wren / Jonah), which set the quality bar |
| Creature artist | `beasts.py` | The Hush, the Wracks and Crumb |
| Character artists (5) | one or two modules in `cast/` each | Draw the cast from the briefs in `cast/briefs/` using the kit |
| Art directors (4) | review, then fix, the modules of one group | Fresh-eyes critique against `ART_DIRECTION.md`, then fixes until each character scores 8/10 or better |
| Panel artists | `panels.py` (one at a time) | Re-compose the chapter panels around the new models |
| Proofreader | read-only, then small fixes | Final pass over the built book: art, lettering, consistency |

## How the pieces connect

* `cast/ART_DIRECTION.md` is the style bible and the code contract.
* `cast/briefs/*.md` holds one brief per character group: look, palette,
  personality, signature pose, chibi idea.
* `cast/preview.py` renders contact sheets, single panels and design sheets so
  every agent looks at its own work before changing anything else.
* A character module replaces the old art only once it sets `READY = True`, so
  the book always builds.

## Build

```bash
cd unwept/art_src
python3 build.py ../UNWEPT_Arc1_Ch1_Comic.html
```

## Workflows

The team runs as Claude Code workflows. The scripts are kept in `team/` so the
same team can be run again for later chapters or new characters.

| Script | What it runs |
|---|---|
| `team/cast_team.workflow.js` | For each group of characters: one artist per brief, then an art director who reviews and fixes. Pass the groups as `args.units`. |
