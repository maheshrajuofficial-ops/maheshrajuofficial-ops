# How to draw an UNWEPT chapter

UNWEPT is an original dark-fantasy manhwa (vertical webtoon). All art is
hand-authored SVG written from Python. Chapter 1 (`panels.py`) and the whole cast
are finished and approved by the user. You draw one more chapter in the same
style. The user cares about quality AND cost: work in large batches, look at
each batch once, fix what is clearly wrong, move on.

## Files

* `cast/ref/chapters/chNN.md`: the chapter script. Every panel has a mood, a
  size, an ART line (what to draw) and its lettering.
* `chapters/chNN.py`: YOUR file. One function per script panel: `p1()`, `p2()`,
  and so on. Each returns `panel(h, svg, zone=..., at=...)`.
* `chapter_kit.py`: import everything from here (`from chapter_kit import *`).
  Read its docstring.
* `locations.py`: SHARED reusable backgrounds (Lanternhall, the Pale, the Spill,
  the Fringe...). Before drawing a location, check whether it is already there.
  Whenever you draw a background that later chapters will need again, add it
  here as a function `loc_<name>(W, h, seed=1, **opts)` with a one-line
  docstring. Never change existing functions' signatures. You may improve an existing
  location's drawing if it looks crude.
* `panels.py`: Chapter 1. Read 4–5 of its panel functions as composition
  examples (e.g. P5, P10, P45, P52, P60). Do not edit it.
* `cast/ART_DIRECTION.md` section 3: the expression (`expr`) and lighting
  (`lit`) keys every character accepts.

## Lettering is automatic

Do not type any dialogue, captions, sound effects or system windows. The kit
letters every panel from the script. Your job is to leave room for it and point
it at the right place:

* `zone` decides where the lettering stacks: "top" (default), "bottom", "left",
  "right", or "split" (captions top, bubbles bottom). Compose the art so the zone
  is free of faces.
* `at=[...]` moves single items (one entry per script item, in order, None =
  auto). Use it to put each speech bubble beside its speaker: `at=[None, (8, 60),
  (52, 18, 34)]`. Values are % of panel width/height: (x, y) or (x, y, w), or
  dict(x=, y=, w=, tail="b|t|l|r", tx=30).
* If text overflows (the build prints "lettering overflow in [...]"), make that
  panel taller or switch zones.
* Text that is part of the scene (a sign, a page, a screen) may be drawn in the
  art with `T(...)`. Then drop that item from the lettering with `drop=(i,)`.

## Characters

Never draw a main character by hand. Use the finished models so everyone stays
on-model.

* Head and bust: `hd(key, x, y, scale, expr, lit, rot=0, flip=False, body=True)`.
  * Face center lands at (x, y). At scale 1 the bust spans about 340×330.
* Full figure: `fig(key, figkey, x, ground_y, scale, expr, rim, lit)`.
  * The feet land on `ground_y`. At scale 1 the figure is about 965 tall.
* Head keys and the looks they draw:
  * `wren`: Lanternhall coat
  * `wren_tunic`: exile tunic
  * `jonah`: Earth, age 24
  * `jonah11`, `lily4`, `lily17`
  * `june`, `otto`, `solenne`, `dorian`, `iona`, `severin`, `miriam`, `maren`
  * Arc 3 supporting cast: `vesk`, `kit`, `moth`, `brannoch`, `imogen`, `halloran`, `dorian_armor` (after Ch 27), `miriam_crystal` (Ch 30)
  * Plus any keys registered later in `cast/__init__.py` HEADS (supporting
    characters and extras).
* Figure keys (the second argument to `fig`):
  * `wren` (Lanternhall), `wren_exile` (tunic), `jonah`
  * `june`, `otto`, `solenne`, `dorian`, `iona`, `severin`, `miriam`, `jonah11`, `lily4`
  * Plus registered FIGS.
* Creatures:
  * `hush(seam, with_mist)`, figure frame, feet at y 965
  * `hush_mask`
  * `murmur(s, facing)`, `murmur_skull()`
  * `wail(s)`, `dirge(s)`, `lament(s)` (origin at the feet)
  * `crumb(s, scared, mood)`
  * `cast.tomorrow.tomorrow(s)`: Tomorrow, the First Unwept (Ch 16+), origin at the feet, ~1300 tall; `tomorrow_bust()` for close-ups (vb `-330 -280 660 600`, origin at the lantern)
  * `cast.tomorrow.capsize(s)`: Capsize (Ch 19), a mountain-sized silent Hush, origin at the feet, ~2600 tall, x within +-1000
  * `cast.hush_forms.maelstrom_knight(s)`: Jonah's evolved Hush form (Ch 23), figure frame, feet at y 965, 3.5 m (about 1.17x the Hush, horn crest to y -150 at s=1), x within +-430; s scales about the feet
  * `cast.hush_forms.deepwarden(x, gy, s)` / `deepwarden_mask(cx, cy, s)`: the Deepwarden (Ch 29, Arc 4), a 30 m colossus of black tide and plating with a whale-skull mask; local ground at y 0, about 1300 tall at s=1, x within +-450; feet at (x, gy), s scales about the feet
  * Fathom (Ch 38, Jonah's final form) and Severin's Zenith form (Ch 37) are character modules: heads `fathom` and `severin_zenith`, figures `fathom` and `severin_zenith` (cast.fathom, cast.severin_zenith)
  * `human_silhouette(h, col)` for crowds
* Which look Wren wears depends on the story. Read the script: outside the Pale
  he wears the tunic; at Lanternhall he wears the coat and black gloves.
* Lighting: `light_for(mood)` gives the preset for the panel's mood (VIOL, MON,
  RAIN, UNDER, FIRE, GOLD, COLD, DAWN, NIGHT). Use the same one on every
  character in a panel.
* Unnamed people (students, soldiers, citizens, Auditors): use the extras
  registered in `cast/__init__.py` if they exist. Otherwise use silhouettes or
  figures seen from far away. Never draw a sloppy close-up face by hand.

## Camera shots (use them)

`from shots import *` gives ready-made camera shots that draw the character layer
and return `(svg, zone)`. Read the `shots.py` docstring. They are the easiest way
to make panels look like a real webtoon instead of the same bust over and over:

* `shot_close`
* `shot_eyes`
* `shot_bust`
* `shot_two`
* `shot_wide`
* `shot_hero`
* `shot_back`
* `shot_hand`
* `shot_impact`
* `dutch`

Hard rules (the user rejected a draft that broke them):

* Never use the same shot type in two consecutive panels.
* Every batch of 10 panels has at least one wide/establishing shot, two
  close-ups or eye shots, one insert (hand or object), and a two-shot whenever
  two characters share a scene.
* No more than 3 panels per batch may be a plain centred bust.
* People must have correct anatomy. The user rejected a draft whose humans had
  crooked, broken-looking limbs.
  * Never draw a human body, arm or leg yourself with `P()`, lines, tubes or
    primitive shapes.
  * Full bodies come only from `fig()` and the `shot_*` helpers. Hands come only
    from `shot_hand` or the kit's `hand()`.
  * If the script asks for a pose the models do not have (sitting, crawling,
    reaching), frame the panel so it still reads: a close-up of the face, the
    hand alone, a silhouette, or the figure partly hidden by scenery or mist.
    Never draw a bent or broken-looking limb.
* Never draw a body part with primitive shapes (a pill for an arm, an oval for a
  hand).
* A hand is never cut off at the wrist. The user called floating hands "severed".
  * `shot_hand` draws a sleeved forearm from the wrist off the panel edge opposite
    the fingers. Choose `ang` so that arm comes from the side the owner is on:
    `ang=0` fingers down (arm from the top edge), `180` fingers up (arm from the
    bottom), `90` fingers toward the left (arm from the right edge), `-90` fingers
    toward the right (arm from the left). `sleeve=` sets the sleeve colour (match
    the owner's outfit), `sleeve=None` gives a bare arm.
  * When the owner is in the same panel, the arm must lead back to their body: a
    hand beside a bust holds its object with fingers up and the arm coming from
    the bottom edge under the bust (`ang` about 160–200), never an arm from the
    top edge.
  * `kit.hand(...)` does the same with `arm=<length>` and `sleeve=`. Use `arm=0`
    only when something real hides the wrist (a sleeve, a table edge, the body).
* Standing legs are straight. The kit no longer bends a relaxed knee inward; do
  not add knock-knees or knees bent toward each other.
* Every chapter page runs a lettering layout script (`team/layout.js`). It moves
  captions, bubbles and sound effects off each other, off the panel edge, off
  every eye band and off every marked face, at the reader's real screen width.
  Faces drawn by `hd`, `fig`, the `shot_*` helpers and the shared creatures are
  marked automatically. Anything with a face that you draw yourself (a local
  creature, a mask, a statue, a portrait) needs a marker: add `FA(x, y, w, h)`
  over the face in the drawing's own coordinates, inside the same transform. The
  user complained about text covering enemy creatures' faces.
* `python3 cast/preview.py --chapter N --panels ...` prints `LETTERING cNpM: ...`
  for any panel that still has text over text, eyes or a face. Fix those.
* Check that no lettering covers a face or eyes in your render. If it does,
  change the zone, use `at=`, or make the panel taller. A full figure at scale
  0.55 or more in a panel under 700px tall has its head in the top 10%, right
  under a "top" bubble: put the figure on the other half of the panel from the
  bubble's x range, or use zone "bottom".
* Every panel has a real background: a `locations.py` location or a scene built
  from `scenes.py` pieces (ruins, ground, sky, props). A plain `mood_bg` is
  allowed alone only for deliberate empty beats (a void, a flash, a system
  window).

## Panels

* Width is always 800.
* Height by script size:
  * md: 520–760
  * sm: 380–480
  * wide: 420–520
  * xl or tall: 900–1300
* Backgrounds: `mood_bg(mood, h, seed)`, the scenes helpers (`drowned_ruins`,
  `silt_ground`, `void_bg`, `mud_splash`, `rain`, `particles`, `mist`, `rglow`,
  `vignette`, `speed_lines`...), and `locations.py`.
* Vary the shots like a real webtoon:
  * establishing wide shots
  * medium two-shots
  * tight close-ups on eyes or hands
  * inserts of objects
  * impact panels with speed lines

  Never draw five busts in a row from the same angle.
* For panels that are mostly a system window or text, keep the art simple:
  `mood_bg` plus a soft glow or a hand. The window itself is lettered
  automatically.
* Size: every panel must stay under 350 KB, and the strict build FAILS on any
  panel over 600 KB. The whole chapter page should stay under 6 MB; the build
  prints its size.
  * A full figure or a creature costs about 120 KB, and a head about 70 KB.
  * To show the same creature, figure or extra several times, draw it ONCE with
    `repeat(svg, [(x, y, s), (x, y, s, flip), ...])`. Ten copies then cost
    about the same as one.
  * Avoid hundreds of particles.
* Deterministic output: seeded `random.Random(n)` only. Use `uid()` for every
  id.

## Workflow (keep it cheap)

1. Read this guide, the `chapter_kit.py` docstring, your script, and 4–5 Chapter 1
   panel functions. Check `locations.py`.
2. If `chapters/chNN.py` already exists, an earlier run was cut off. Keep what is
   there and continue with the missing panels: the build prints which panels are
   still placeholders.
3. Write panels in batches of about 10 in a single edit.
4. Render the batch once with lettering:
   `python3 cast/preview.py --chapter N --panels 1,2,...,10 --out cast/_preview/chNN_a.png`
   and Read the image. Fix clear problems: a broken character, lettering over a
   face, an empty or confusing panel, a wrong outfit. At most 2 render rounds per
   batch.
5. When every panel is drawn, run the strict build:
   `UNWEPT_STRICT=1 UNWEPT_NOINDEX=1 python3 build.py --book N`. It must report
   N/N panels drawn, no errors and no lettering overflow.
6. Commit and push your files only (the chapter file, `locations.py` if changed,
   and the built `../book/chNN.html` and `../book/status.json`):
   ```
   git add art_src/chapters/chNN.py art_src/locations.py book/chNN.html book/status.json   # from unwept/
   git commit -m "Draw Chapter N: <title>" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
   Claude-Session: https://claude.ai/code/session_01Ncr1V5yTiPNu3ZLfjWJMd4"
   git push -u origin claude/busy-noether-nbmr62
   ```
   Retry the push up to 4 times on network errors. Never force-push. Push to no
   other branch.
