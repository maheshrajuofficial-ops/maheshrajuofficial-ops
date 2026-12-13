export const meta = {
  name: 'unwept-chapter-pipeline',
  description: 'Draw UNWEPT chapters one at a time: prepare new supporting characters, then one panel artist per chapter, each committing and pushing its work',
  phases: [
    { title: 'Cast prep', detail: 'model the supporting characters this arc introduces' },
    { title: 'Chapters', detail: 'one panel artist per chapter, in order; each commits and pushes' },
  ],
}

// args: { chapters: [11, 12, ...], prep: ["cast/briefs/P2_arc2_support.md"], model: "sonnet" | "haiku", prepModel: "sonnet" }
const ROOT = '/home/user/maheshrajuofficial-ops/unwept/art_src'
const MODEL = args.model || 'sonnet'
const PREP_MODEL = args.prepModel || 'sonnet'

const ATTRIB = 'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01Ncr1V5yTiPNu3ZLfjWJMd4'

function prepPrompt(brief) {
  return `You are a CHARACTER ARTIST on the UNWEPT art team. UNWEPT is an original dark-fantasy manhwa whose art is hand-authored SVG generated from Python. The main cast is finished and approved by the user; you now model the supporting characters that upcoming chapters need, to the same standard. The user also wants low cost: read only what you need, render only what you changed, and stop polishing once a character clearly meets the bar.

Work in ${ROOT} (run Python from there).

Read first, and only these:
- Your brief: ${brief}
- cast/ART_DIRECTION.md: sections 3 (code contract), 5 (appeal; ignore anything about chibis, the user does not want them) and 6 (size budget)
- cast/KIT.md: the shared kit API and the "how to build a character" walkthrough
- cast/otto.py: a finished character, as your structural example
- The quality bar images: cast/ref/bar_bust.png and cast/ref/bar_full.png

Look at your work with python3 cast/preview.py <module> (writes cast/_preview/<module>_*.png; use --only bust,full to limit it), and Read the PNGs. Do about 4 render-look-fix rounds per character. Each module needs READY = True, VARIANTS, and the functions the brief asks for. Every expr and lit key in ART_DIRECTION.md section 3 must render without error.

Rules:
- Edit only the files your brief names, plus new entries in the HEADS/FIGS dicts of cast/__init__.py.
- Deterministic output, ids from uid(), no <text> elements, no images.
- When done, commit and push your files from /home/user/maheshrajuofficial-ops: git add <your files>; git commit with a short message ending with these two lines:
${ATTRIB}
  Then git push -u origin claude/busy-noether-nbmr62. Retry the push up to 4 times on network errors; never force-push; push to no other branch.

Return the structured result.`
}

function chapterPrompt(n) {
  const nn = String(n).padStart(2, '0')
  return `You are the PANEL ARTIST for Chapter ${n} of UNWEPT, an original dark-fantasy manhwa whose art is hand-authored SVG generated from Python.

Work in ${ROOT} (run Python from there). Your complete instructions are in CHAPTER_GUIDE.md: read it first and follow it exactly, including the strict build and the git commit and push at the end. Then read the chapter_kit.py docstring, your script cast/ref/chapters/ch${nn}.md, four or five panel functions in panels.py as composition examples, locations.py, and the HEADS/FIGS keys in cast/__init__.py (supporting characters and extras may have been added).

${n === 41 ? `Chapter 41 is the EPILOGUE, "Player One": 12 panels, the last pages of the book. Lily Reed is now in her late twenties, on Earth. Draw her with the "lily17" key (hair in a messy bun with a pencil, an old oversized gray hoodie; dress her with props, framing and a desk or apartment setting so she reads older). Miriam and Jonah appear only in her dream at the lake (use "miriam" and Jonah's earth or tunic look). The script header says "Epilogue"; the file is still chapters/ch41.py and the build command uses 41. Give these 12 panels extra care: they are the ending.

` : ''}Your file is chapters/ch${nn}.py. If it already exists, an earlier run was cut off: keep what is there and draw only the missing panels.

Work in batches of about 10 panels per edit. Render each batch once with lettering (python3 cast/preview.py --chapter ${n} --panels ... --out cast/_preview/ch${nn}_<batch>.png), Read the image, and fix clear problems. Do at most 2 render rounds per batch.

The commit message must end with these two lines:
${ATTRIB}

Return the structured result.`
}

const PREP_SCHEMA = {
  type: 'object',
  properties: {
    modules: { type: 'array', items: { type: 'string' } },
    registered_keys: { type: 'array', items: { type: 'string' } },
    committed: { type: 'boolean' },
    commit: { type: 'string' },
    weaknesses: { type: 'array', items: { type: 'string' } },
  },
  required: ['modules', 'committed'],
}

const CHAPTER_SCHEMA = {
  type: 'object',
  properties: {
    chapter: { type: 'number' },
    drawn: { type: 'number' },
    total: { type: 'number' },
    strict_build_passed: { type: 'boolean' },
    committed: { type: 'boolean' },
    commit: { type: 'string' },
    new_locations: { type: 'array', items: { type: 'string' } },
    weakest_panels: { type: 'array', items: { type: 'string' } },
  },
  required: ['chapter', 'drawn', 'total', 'committed'],
}

const done = []

phase('Cast prep')
for (const brief of args.prep || []) {
  const r = await agent(prepPrompt(brief), { label: `prep:${brief.split('/').pop()}`, phase: 'Cast prep', schema: PREP_SCHEMA, model: PREP_MODEL, agentType: 'general-purpose' })
  if (!r || !r.committed) {
    log(`Cast prep did not finish (${brief}); stopping so it can be resumed.`)
    return { stopped: 'prep', brief, result: r, done }
  }
  done.push({ prep: brief, ...r })
}

phase('Chapters')
for (const n of args.chapters) {
  const r = await agent(chapterPrompt(n), { label: `ch${String(n).padStart(2, '0')}`, phase: 'Chapters', schema: CHAPTER_SCHEMA, model: MODEL, agentType: 'general-purpose' })
  if (!r || !r.committed || r.drawn < r.total) {
    log(`Chapter ${n} did not finish; stopping so it can be resumed.`)
    return { stopped: 'chapter', chapter: n, result: r, done }
  }
  log(`Chapter ${n} done: ${r.drawn}/${r.total} panels, ${r.commit || ''}`)
  done.push(r)
}
return { stopped: null, done }
