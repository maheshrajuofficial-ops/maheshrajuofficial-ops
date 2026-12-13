# Cast prep, Arc 3 (chapters 21–30)

Find descriptions in the chapter scripts (grep the name in the ART lines from
the chapter given) and in `cast/ref/bible.md`.

* **Granny Vesk** (from Ch 21): `cast/vesk.py`. The one-eyed elder of the Unlit,
  with a clay pipe and a patchwork shawl.
* **Kit, Moth and Brannoch** (from Ch 21): `cast/unlit.py`, one module with
  three variants (keys `kit`, `moth`, `brannoch`). Snuffed Nulls who survived in
  the ruins.
* **Imogen** (from Ch 27): `cast/imogen.py`. Dorian's mother, hollowed out by
  Severin.
* **Halloran** (from Ch 29): `cast/halloran.py`.
* **Dorian after Ch 27:** add a variant to `cast/dorian.py`, `variant="armor"`.
  Loose, longer hair, a scar through his left eyebrow, dented plain steel armour,
  and the crimson cape cut down to an armband. Register it as `dorian_armor` in
  HEADS and FIGS.
* **The Maelstrom Knight** (Ch 23): Jonah's evolved Hush form. 3.5 m, layered
  obsidian knight-plates, a spiral horn crest sweeping back from the mask, a
  halberd of compressed black water, and a mantle that turns in a slow vortex.
  Add `maelstrom_knight(s=1)` (figure frame, feet at y 965 for a 3.5 m scale
  relative to the 3 m Hush) to `cast/hush_forms.py`.
* **Miriam in the Wick** (Ch 30): add `variant="crystal"` to `cast/miriam.py`.
  She is suspended in white-gold crystal, hair floating, eyes closed, with
  threads of light streaming from her chest. Register it as `miriam_crystal`.

Each human needs `head` and `figure`. Register keys in `cast/__init__.py`.
Document creature functions in `CHAPTER_GUIDE.md` under Creatures.

## Polish from Arc 2 (do this too)
Tomorrow comes back in Arc 3. In `cast/tomorrow.py`:
* Give `tomorrow()` more volume and an asymmetric silhouette below the waist.
  The legs and torso are flat plates; add layered, mismatched plates from
  different centuries, dents and banner rags.
* Make *Homeward* read as a colossal broken-tipped greatsword (long blade, broken
  tip), with the fist visibly gripping it.
* `capsize()`: break up the comb-like drapes into irregular torn masses, and
  replace the stubby arm blobs with long dragging limbs.

Keep the function signatures and frames unchanged.
