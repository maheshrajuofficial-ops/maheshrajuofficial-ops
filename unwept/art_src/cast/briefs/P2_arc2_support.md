# Cast prep, Arc 2 (chapters 11–20)

Find each character's description in the chapter scripts
(`cast/ref/chapters/chNN.md`; grep the name in the ART lines, starting at the
first chapter given) and in `cast/ref/bible.md`.

* **Hask** (from Ch 11, recurring): `cast/hask.py`, with `head` and `figure`.
* **Elder Cassius Holloway** (from Ch 12): `cast/cassius.py`, with `head` and
  `figure`. He is Solenne's father, so give him a family resemblance (silver
  hair, cold blue eyes).
* **Tomorrow, the First Unwept** (from Ch 16): `cast/tomorrow.py`, a creature
  module in the style of `beasts.py`.
  * A 4-metre knight in mismatched Vigil plate from three centuries, fused
    together.
  * A cracked iron lantern where the head should be, burning violet.
  * Tattered green Vigil banners as a cape, and a colossal broken-tipped
    greatsword, *Homeward*.
  * Provide `tomorrow(s=1)` (origin at the feet, height about 1300 units at
    s=1, so a 965-unit human stands about 3/4 of its height lower) and
    `tomorrow_bust()` for close-ups.
* **Capsize** (Ch 19): add `capsize(s=1)` to `cast/tomorrow.py` or a new
  `cast/hush_forms.py`. It is a malformed Hush the size of a mountain, its mask
  cracked down the centre and covered in dozens of eye-slits, completely silent.
  Reuse `beasts.hush_mask` for the language.

Register the human characters in HEADS/FIGS of `cast/__init__.py` (keys `hask`,
`cassius`). Creatures are plain functions; document them in `CHAPTER_GUIDE.md`
under Characters → Creatures (add one bullet each).
