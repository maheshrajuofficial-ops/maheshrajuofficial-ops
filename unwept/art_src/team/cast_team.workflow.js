export const meta = {
  name: 'unwept-cast-team',
  description: 'Character artists draw each UNWEPT cast group from its brief, then an art director reviews and fixes each group',
  phases: [
    { title: 'Draw', detail: 'one character artist per group, working from the brief and the shared kit' },
    { title: 'Art direction', detail: 'fresh-eyes critique, then fixes until every character scores 8/10 or better' },
  ],
}

const ROOT = '/home/user/maheshrajuofficial-ops/unwept/art_src'

const COMMON = `
## Project
UNWEPT is an original dark-fantasy manhwa (vertical webtoon). There is no image generator: every picture is hand-authored SVG generated from Python. The user rejected the first art pass as sloppy and asked for character designs that are "much much better" and "more likeable". A lead artist then built a shared drawing kit and redrew the protagonist (Wren / Jonah) to the new standard. The user approved that direction; it is the quality bar.

## Where things are
- Work in ${ROOT}. Always run Python from that directory.
- cast/ART_DIRECTION.md: style rules, code contract, appeal rules (section 5), hard size budget (section 6).
- cast/KIT.md: the shared kit API and an 8-step "how to build a character" walkthrough.
- cast/wren.py: the reference character. Copy its structure and its level of care.
- The quality bar as images (Read them): cast/ref/bar_bust.png, cast/ref/bar_full.png, cast/ref/bar_chibi.png, cast/ref/bar_expr.png, cast/ref/bar_zoom.png.
- Story reference: cast/ref/bible.md (section 5 is the main cast).

## Looking at your work (do this constantly)
- python3 cast/preview.py <module>   writes cast/_preview/<module>_full.png, _bust.png, _lights.png, _expr.png, _zoom.png, _scale.png. Read them with the Read tool.
- Chibi: python3 cast/preview.py --snippet "cast.<module>.chibi()" --vb "-100 -215 200 230" --px 600 --out cast/_preview/<module>_chibi.png
- Any snippet: python3 cast/preview.py --snippet "<python expr returning svg>" --vb "x y w h" --px 900 --out cast/_preview/<yourprefix>_x.png
- On the real design sheet: python3 cast/preview.py --sheets --out cast/_preview/<yourprefix>_sheets   then Read <yourprefix>_sheets_NN.png for your sheet number.
- Several artists work in this directory at the same time. Always pass your own --out prefix for --snippet/--sheets/--panels, never delete files you did not create, and delete your own temporary files when done.

## Rules
- Edit only the files named as yours. Never edit cast/kit.py, cast/wren.py, cast/preview.py, cast/__init__.py, beasts.py, build.py, panels.py or another group's modules. If the kit lacks a helper, write it locally in your module.
- No git commands that change state (no add, commit, checkout, stash, reset).
- Output must be deterministic (seeded random.Random only), with ids from uid(), no <text> elements and no images.
- Respect the size budget in ART_DIRECTION.md section 6. Measure with len() before you finish.
`

function artistPrompt(g) {
  return `You are a CHARACTER ARTIST on the UNWEPT art team. Your assignment: ${g.who}.
${COMMON}
## Your assignment
- Your brief: cast/briefs/${g.brief}. Read it carefully; it gives each character's look, palette, personality, signature pose, endearing detail, sheet expressions and chibi idea.
- Files you own (create them): ${g.modules.map(m => 'cast/' + m + '.py').join(', ')}.
- Your characters appear on design sheet(s) number ${g.sheets}.
- Your --out prefix: ${g.key}.

## Deliverable per module
- READY = True (set it only once the module clearly beats the old art; check with python3 cast/preview.py <module> --legacy where a legacy version exists)
- VARIANTS = [None]
- head(variant=None, expr=None, lit=None, body=True, part="all") -> str, in the head frame
- figure(variant=None, expr=None, lit=None, rim="#9a7bff") -> (svg, scale), in the figure frame, unless the brief says the figure is optional
- chibi(variant=None, mood="default") -> str, in the chibi frame, built with the kit's chibi builder
- Every expr key and lit key in ART_DIRECTION.md section 3 must render without error (the _expr.png sheet shows errors as red cards) and read clearly. When the caller passes no eyes/mouth/brow, draw the character's signature default expression from the brief.

## Order of work
1. Read ART_DIRECTION.md, KIT.md, wren.py, your brief, and the five bar images.
2. For each character: face and hair first (head with body=False), then bust clothing, then all expressions, then the full figure, then the chibi.
3. Render, look, critique, fix. Do at least 8 rounds per character. Judge yourself as a strict art director would.

## What "good" means here
- LIKEABLE first: a reader should like this person at one glance and know who they are. Signature pose, prop, expression and one endearing detail must all be visible.
- A distinct face: different face shape, eye shape, brows and hair silhouette from Wren and from your other character. Never a recolored Wren.
- Hair built from big varied clumps with volume, not stripes. It must sit on the skull.
- Real anatomy and fabric in the figure: shoulders, elbows, wrists, knees, folds at joints, layered clothing with seams and trims. No tubes, boxes or mitten hands on the main figure.
- Clean line and shading: no stray lines, no gaps at neck/collar or wrist/sleeve, nothing poking outside a silhouette, shadows placed by form, rim light only on the rim side.
- It must look right under all five lighting presets and at both tiny (12%) and huge (5x) scale.

Finish by returning the structured result: for each module its name, whether READY is True, the len() in KB of head(), figure()[0] and chibi(), a one-paragraph summary of the design, and an honest list of remaining weaknesses.`
}

function directorPrompt(unit, draws) {
  const mods = unit.groups.flatMap(g => g.modules)
  const reports = JSON.stringify(draws, null, 1).slice(0, 6000)
  return `You are the ART DIRECTOR of the UNWEPT art team. Character artists have just delivered these modules for you to review and then improve: ${mods.map(m => 'cast/' + m + '.py').join(', ')} (${unit.groups.map(g => g.who).join('; ')}).
${COMMON}
## Your job
The artists reviewed their own work; you are the fresh pair of eyes. The user's standard is "much much better" and "more likeable". Hold that line.

1. Read ART_DIRECTION.md (all of it), the brief(s) ${unit.groups.map(g => 'cast/briefs/' + g.brief).join(', ')}, and the five bar images in cast/ref/.
2. Render every preview for every module (python3 cast/preview.py <module>, the chibi snippet, and the design sheet via --sheets with --out prefix ${unit.key}dir) and LOOK at each image. Also put each character next to Wren to check they belong to the same book, e.g. --snippet "G(cast.wren.head(),-180,0)+G(cast.<module>.head(),180,0)" --vb "-360 -150 720 330" --px 1200.
3. Score each character 1-10 on: appeal (would a reader love this person at a glance?), face, hair, body and pose, costume, line and shading polish, consistency with Wren, chibi. Be strict: 8 means "I would publish this", 5 means "amateur".
4. FIX the problems yourself. You now own these modules: ${mods.map(m => 'cast/' + m + '.py').join(', ')}. Work on the lowest scores first, and on anything that fails the brief's one-line read, signature pose, endearing detail or default expression. Render and look after every change. Keep going until every score is 8 or better, or you have done at least 6 full fix rounds on a character and further rounds stop helping.
5. Verify the contract before you finish: no red error cards on any _expr.png, all five lights look right, the size budget holds (measure len()), READY = True, and python3 cast/preview.py --sheets still builds.
${unit.family ? '6. These characters are one family (with Jonah, cast.wren.head(variant="earth")). Check the family resemblance: the same warm brown eyes and eye shape language across Miriam, Lily at 4, Lily at 17 and Jonah at 11, and that Jonah at 11 is recognisably young Jonah. Also check Chapter 1 panels 3, 4 and 5 with python3 cast/preview.py --panels 3,4,5 --out cast/_preview/' + unit.key + 'dir_panels.png (do not edit panels.py; report composition problems instead).' : ''}

Your --out prefix: ${unit.key}dir.

## The artists' own reports (for context, do not trust them over your eyes)
${reports}

Finish by returning the structured result: for each module its final scores, what you fixed, what still falls short, the final len() in KB of head, figure and chibi, and an overall verdict ("ship" or "needs_work") with one paragraph for the editor.`
}

const DRAW_SCHEMA = {
  type: 'object',
  properties: {
    modules: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          name: { type: 'string' },
          ready: { type: 'boolean' },
          head_kb: { type: 'number' },
          figure_kb: { type: 'number' },
          chibi_kb: { type: 'number' },
          summary: { type: 'string' },
          weaknesses: { type: 'array', items: { type: 'string' } },
        },
        required: ['name', 'ready', 'summary'],
      },
    },
    notes: { type: 'string' },
  },
  required: ['modules'],
}

const REVIEW_SCHEMA = {
  type: 'object',
  properties: {
    reviews: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          name: { type: 'string' },
          scores: {
            type: 'object',
            properties: {
              appeal: { type: 'number' }, face: { type: 'number' }, hair: { type: 'number' }, body: { type: 'number' },
              costume: { type: 'number' }, polish: { type: 'number' }, consistency: { type: 'number' }, chibi: { type: 'number' },
            },
          },
          fixed: { type: 'array', items: { type: 'string' } },
          remaining: { type: 'array', items: { type: 'string' } },
          head_kb: { type: 'number' },
          figure_kb: { type: 'number' },
          chibi_kb: { type: 'number' },
        },
        required: ['name', 'scores'],
      },
    },
    verdict: { type: 'string' },
    notes: { type: 'string' },
  },
  required: ['reviews', 'verdict'],
}

const units = args.units

const results = await pipeline(
  units,
  unit => parallel(unit.groups.map(g => () =>
    agent(artistPrompt(g), { label: `draw:${g.key}`, phase: 'Draw', schema: DRAW_SCHEMA, agentType: 'general-purpose' })
  )),
  (draws, unit) => {
    const ok = draws.filter(Boolean)
    if (!ok.length) {
      log(`${unit.key}: no artist result, skipping art direction`)
      return { unit: unit.key, draws, review: null }
    }
    return agent(directorPrompt(unit, ok), { label: `direct:${unit.key}`, phase: 'Art direction', schema: REVIEW_SCHEMA, agentType: 'general-purpose' })
      .then(review => ({ unit: unit.key, draws, review }))
  }
)

return { results }
