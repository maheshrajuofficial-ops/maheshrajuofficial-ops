export const meta = {
  name: 'unwept-cleanup-pass',
  description: 'Fix the user-reported problems arc by arc: floating or wrong-side hands, unmarked creature faces, leftover lettering overlaps; each arc agent commits and pushes',
  phases: [
    { title: 'Cleanup', detail: 'one Sonnet artist per arc, in order; each fixes its listed panels and commits' },
  ],
}

// args: { arcs: [{ chapters: [2..10], hands: {"2": [5, 9]}, faces: {"2": ["wail_at"]}, qa: {"4": [17]} }], model: "sonnet" }
const ROOT = '/home/user/maheshrajuofficial-ops/unwept/art_src'
const MODEL = args.model || 'sonnet'
const ATTRIB = 'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01Ncr1V5yTiPNu3ZLfjWJMd4'

function list(obj, what) {
  const ks = Object.keys(obj || {})
  if (!ks.length) return `- ${what}: none`
  return ks.map(k => `- Chapter ${k}: ${obj[k].join(', ')}`).join('\n')
}

function prompt(a) {
  const chs = a.chapters
  return `You are a PANEL ARTIST on the UNWEPT cleanup pass, for chapters ${chs[0]}–${chs[chs.length - 1]}. UNWEPT is an original dark-fantasy manhwa whose art is SVG generated from Python. The user read the book and reported problems; the central fixes are done and you fix what needs an artist's eye in your chapters.

Work in ${ROOT} (run Python from there). Read team/CLEANUP_BRIEF.md first and follow it exactly, then the "Panels" anatomy and lettering rules in CHAPTER_GUIDE.md. Read shots.py's shot_hand docstring and the hand() docstring in cast/kit.py (grep for "def hand(").

Your lists:

Hand panels to check (panel numbers):
${list(a.hands, 'hand panels')}

Local functions that draw a face and need an FA() marker:
${list(a.faces, 'face functions')}

Panels the lettering QA still flags:
${list(a.qa, 'QA panels')}

Your chapter files are chapters/chNN.py for chapters ${chs.join(', ')} (chapter 41 is the epilogue, chapters/ch41.py). Some chapters import helpers from earlier chapters (e.g. rhand from ch32, ghand from ch33); if you change a shared helper's default, check the chapters that import it still build.

When done: run the strict build for your chapters (UNWEPT_STRICT=1 python3 build.py --book ${chs.join(',')}), then node team/lettering_qa.js ../book cast/_preview/qa_arc${chs[0]}.json ${chs.join(',')} and fix anything it lists. Then commit and push from /home/user/maheshrajuofficial-ops: git add the files you changed plus unwept/book (the rebuilt pages); git commit with a short message ending with these two lines:
${ATTRIB}
Then git push -u origin claude/busy-noether-nbmr62. Retry the push up to 4 times on network errors; never force-push; push to no other branch. If the push is rejected because the remote moved, run git fetch origin claude/busy-noether-nbmr62 && git merge --no-edit FETCH_HEAD, rebuild if book pages conflict (take yours), and push again.

Return the structured result.`
}

const SCHEMA = {
  type: 'object',
  properties: {
    chapters: { type: 'array', items: { type: 'number' } },
    hand_panels_fixed: { type: 'array', items: { type: 'string' } },
    faces_marked: { type: 'array', items: { type: 'string' } },
    qa_remaining: { type: 'array', items: { type: 'string' } },
    other_fixes: { type: 'array', items: { type: 'string' } },
    central_bugs: { type: 'array', items: { type: 'string' } },
    strict_build_passed: { type: 'boolean' },
    committed: { type: 'boolean' },
    commit: { type: 'string' },
  },
  required: ['chapters', 'strict_build_passed', 'committed'],
}

phase('Cleanup')
const done = []
for (const a of args.arcs) {
  const label = `cleanup:ch${a.chapters[0]}-${a.chapters[a.chapters.length - 1]}`
  const r = await agent(prompt(a), { label, phase: 'Cleanup', schema: SCHEMA, model: MODEL, agentType: 'general-purpose' })
  if (!r || !r.committed || !r.strict_build_passed) {
    log(`${label} did not finish; stopping so it can be resumed.`)
    return { stopped: label, result: r, done }
  }
  log(`${label} done: ${r.commit || ''}`)
  done.push(r)
}
return { stopped: null, done }
