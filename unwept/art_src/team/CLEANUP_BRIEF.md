# Cleanup pass (after the user's read-through)

The user read several chapters and reported:

1. Text windows overlapping each other.
2. "The guy's left leg is crooked, like he is holding his pee."
3. Text covering the faces of enemy creatures.
4. Hands that look like they have an extra finger.
5. "Only a severed finger in some" panels: hands floating with no arm, cut off at the wrist.

Items 1–4 are fixed centrally:
- `team/layout.js` moves lettering at read time.
- Faces are marked with `FA`/`FE`.
- The kit's standing knees are straight.
- Hand shading and the thumb were redrawn.
- `shot_hand` now draws a sleeved forearm.

What is left needs an artist's eye, panel by panel. You fix your arc's list. Read `CHAPTER_GUIDE.md`
first: the anatomy, hand and lettering rules there are current.

## Your jobs, in order

1. **Hand panels** (listed in your prompt): every hand must belong to someone.
   - Open each panel's function, then render the panels in batches of up to 8
     (`python3 cast/preview.py --chapter N --panels a,b,c --scale 0.4 --out cast/_preview/cl_chNN_x.png`)
     and look.
   - Fix any hand whose arm comes from the wrong side. The classic case is a hand beside a bust with its
     arm hanging from the top edge: it should rise from the bottom edge, under the owner.
   - Fix any hand that floats with no arm. A direct `kit.hand(...)` call, or a local helper like `rhand`
     or `ghand`, needs `arm=` and `sleeve=` passed through.
   - Match the sleeve colour to the owner's outfit:
     - Jonah lanternhall `#1e2433`
     - Jonah tunic `#5a5048`
     - Solenne `#e8e4ec`
     - June `#4a5a3a`
     - Dorian `#7a1a1a`
   - If a hand insert still can't read clearly, recompose: show the hand from the owner's side with the
     arm entering from the panel edge, or replace the insert with a figure or bust shot.
2. **Faces you or earlier artists drew by hand**: the local creature and mask functions listed in your
   prompt have no face marker, so the layout script can't keep text off them. Add `FA(x, y, w, h)` over
   each face, in the function's own coordinates inside its transform. Render one panel that uses each
   function to check that the marker lines up and the lettering moved.
3. **Lettering QA**: run
   `node team/lettering_qa.js ../book cast/_preview/qa_mine.json <your chapters, comma-separated>`
   after a build. Fix every panel it lists, using `zone`, `at=`, a taller panel, or moving the art. Run
   it again until it lists nothing, or only panels where text over a huge face is unavoidable.
4. **Anything else broken that you notice** in the panels you render: a crooked limb, a face covered by
   art, an empty or confusing panel. Fix it the same way. Do not go looking through panels outside your
   list. This pass is about the user's complaints, not a redraw.

## Rules

- Edit only `chapters/chNN.py` for your chapters (and `locations.py` only if a fix needs it). Do not edit
  the kit, the cast modules or `team/layout.js`. If you find a central bug, describe it in your result.
- Low cost: render only panels you change, at `--scale 0.4`, and at most 2 render rounds per batch.
- Strict build at the end: `UNWEPT_STRICT=1 python3 build.py --book <your chapters>`. It must pass.
- Commit and push as the prompt says.
