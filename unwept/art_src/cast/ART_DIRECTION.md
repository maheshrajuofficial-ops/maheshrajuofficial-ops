# UNWEPT cast v2: art direction and contract

UNWEPT is an original dark-fantasy manhwa (vertical webtoon). There is no image
generator: every picture is hand-authored SVG written from Python. The first pass
of character art (chars.py, hair.py, figures.py) was judged **sloppy**. Cast v2
replaces it, character by character, with carefully drawn models.

## 1. What was wrong with v1 (do not repeat)

Run `python3 cast/preview.py wren --legacy` to see the old art.

1. **Bodies built from tubes and boxes.** Arms and legs are uniform-width tubes,
   torsos are trapezoids, feet are blobs. There is no shoulder, elbow, wrist,
   knee, calf or ankle, and no fabric folds.
2. **Same generic face on everyone.** Eyes look pasted on, the nose is a line plus
   a dot, and a hard diagonal shadow block covers half of every face. Skin reads
   gray-lavender.
3. **"Comb" hair.** Rows of same-size parallel locks give a striped helmet. The
   hair has no volume, no layering and no shape language per character.
4. **Rectangular necks and stiff shoulders.**
5. **Stiff, symmetrical poses.** Arms hang straight down and hands are mittens.
6. **Thin costume design.** Outfits have few seams, trims or layers, and the
   silhouettes are not distinctive.

## 2. Target look

Modern Korean action-fantasy webtoon: elongated, elegant, cool-toned, crisp. Think
"clean digital lineart + two-tone cel shading + soft gradient + strong colored
rim light and glows". The style is like the genre, but **every design is
original**: never imitate a specific existing character, costume or logo.

* **Proportions.** Teens 16–17: 7.5 heads tall, long legs (crotch at about 50%
  of height), small heads, narrow waists. Adults: 8 heads. June (13): 6.5 heads.
  Lily (4): 4 heads. Male shoulders are about 2 head-heights wide, female about
  1.6. Necks are slender, with the trapezius sloping into the shoulder.
* **Faces.** These are the manhwa construction rules:
  * Eyes sit on the head's vertical midline. They are almond-shaped, with a
    **thick tapered upper lash line** that flicks outward, a thin broken lower
    lid, and a large vertical-oval iris. The iris shades from dark at the top
    (lid shadow) to lighter at the bottom, with a pupil and 1–2 crisp highlights.
  * Brows are thin and expressive.
  * The nose is minimal: a small shadow wedge on the shaded side and a tiny tip
    mark. No dot nostrils.
  * The mouth is a short line with a soft lower-lip shadow.
  * The jaw is a clean V with a soft chin, plus a cheekbone hint on males. Ears
    sit between eye and nose level.
  * Each face shape must differ by age, sex and build (Otto round, Severin
    gaunt, Iona strong, Lily chubby).
* **Hair.** Hair is the identity. Build it from **big clumps of varied size**,
  each a smooth closed bezier shape tapering to a sharp tip. Layer it:
  * a back layer (darker),
  * side layers,
  * front bangs that break the face outline,
  * a few loose strands.

  Shade it with a darker underside or occlusion shapes plus a broken "angel-ring"
  band highlight. Use 2–4 thin strand lines per big clump, no more. The hair
  must sit on a skull (volume above the forehead), never painted flat on the
  face.
* **Line.** The ink color is `#120c18` (never pure black). Line weight varies:
  * silhouette 2.2–3 units
  * interior lines 1.1–1.6
  * hair strands 0.7–1

  Use round joins. Prefer tapered lines (filled shapes) for lash lines, hair
  strands and folds.
* **Shading.** The key light is upper-left. Use cel shadows in two tones: shadow
  = base mixed ~40% toward `lit["shade"]`, plus a deeper occlusion tone under the
  chin and fringe, in folds and in armpits. Place shadows by **form** (under the
  brow, the side plane of the nose, the cheek below the cheekbone, the neck under
  the jaw). Never place them as a half-face diagonal block. Clip every shadow to
  its shape. Add a soft gradient for roundness where it helps.
* **Rim light.** The rim light is `lit["rim"]` on side `lit["rim_side"]` (1 =
  viewer's right). Draw it as a thin bright strip *inside* the silhouette edge on
  that side (clip a stroked path to the shape), with the `glow` filter. Apply it
  to the face, hair, shoulders and limbs, and keep it consistent.
* **Skin.** Default skin must read as warm/neutral skin under the default light,
  not gray. Ambient tint (`amb`, `amb_t`) only shifts it for chapter scenes.
* **Clothes.** Show the fabric:
  * Add 2–4 fold shapes at every bent joint and at the waist.
  * Seams, hems with thickness, trims and layered garments.
  * Buttons and insignia sit on the garment's form.
  * Sleeves bend at the elbow.

  Each outfit needs a readable, distinctive silhouette.
* **Pose.** Use a front or slight 3/4 standing pose with **contrapposto**: weight
  on one leg, a hip tilt and an opposite shoulder tilt. Arms are relaxed and
  bent, or hold a signature prop. Hands have readable fingers and thumbs.
* **Glow.** Undertow violet `#a673ff`, `#b48cff`. Use the shared filters `glow`,
  `glow2`, `glow3`, `blur2`, `blur6`, `blur14`, `blur30`, `grain`, `smoke`, `smoke2`,
  defined in `art.SHARED_DEFS`.

## 3. Code contract

Each module `cast/<name>.py` (run from `unwept/art_src`, imports `from art import *`
and the shared kit `from cast.kit import *`) must provide:

```python
READY = True            # set only when it is good enough to replace v1
VARIANTS = [...]        # e.g. ["lanternhall", "tunic", "earth"] or [None]
PROFILE = {...}         # optional: palette, notes

def head(variant=None, expr=None, lit=None, body=True, part="all") -> str
def figure(variant=None, expr=None, lit=None, rim="#9a7bff") -> (str, scale)
def back_head(variant=None, rim="#b48cff", body=True, cloth="#6c6a68") -> str   # only wren
```

### Head frame (used by the chapter panels and sheet busts)

* The face center is (0, 0). The eye line is y ≈ 0..6, the chin is y ≈ 70, the
  top of the hair is ≈ -110, and ears are at x ≈ ±46.
* With `body=True`, draw the neck, shoulders and clothing down to **y = 270**,
  spanning about x ±175 (fill to the bottom: panels crop the bust there).
* Sheet bust viewBox: `-170 -150 340 330`. Expression card viewBox:
  `-95 -125 190 205`. Both must look composed.
* `part` other than "all" may be ignored.

### Figure frame (sheet stage, wide panels)

* x is centered on 0 and the soles are at **y = 965**. An adult's hair top is
  near y = 0–20; keep x within about ±190.
* Return `(svg, scale)`, where `scale` is the character's height relative to an
  adult. Use these values: wren and jonah 1.0, otto 1.04, dorian 1.04,
  iona 1.04, severin 1.06, solenne 0.98, miriam 0.97, june 0.86, jonah11 0.74,
  lily4 0.6. Draw at full frame height; the caller multiplies by `scale`.
* Reuse your own `head(..., body=False)` inside the figure, scaled, so faces stay
  on-model.

### `expr` keys

These are the defaults. Every value must render without error and read clearly.

| key | values |
|---|---|
| eyes | normal, wide (shock: small irises, white all round), pin (tiny pupils, panic), half (lidded), closed (curved lash lines), dead (no highlight, flat iris) |
| mouth | flat, frown, smile, smirk, tiny, open, cough (wide open, tongue), o, grit (clenched teeth), sob (wavy open) |
| look | (dx, dy) pupil offset, range ±5 |
| brow | None = character default, flat, soft, worried, sharp, angry |
| sweat, tears, blush, welling | bool. welling = wet line and extra highlights, no falling tears |
| wet | bool: rain-soaked, darker hair clumped into points, droplets |
| cracks | bool: Wren family only. Dry-mud cracks on the skin leaking violet light |
| glow | color or None: irises glow that color |
| sludge | bool: a thin black drip from one lip corner |
| hl | bool, default True: eye highlights (Wren's dead-eyed default uses False) |
| headset | bool: Jonah only, over-ear gaming headset with mic |

### `lit` keys

`rim` (color or None), `rim_side` (1/-1), `shade` (shadow tint), `amb` + `amb_t`
(ambient tint color and strength), `rim_w`, `key` (key-light color for a soft
highlight). Defaults: `rim="#9a7bff", rim_side=1, shade="#4a2e6e", amb=None,
amb_t=0, rim_w=3, key="#fff4e8"`. The chapter presets are in `cast/preview.py`
(`LIGHTS`). Every character must look right under all five.

### Rules

* Use `art.uid()` for every id (clipPath, gradient). Output must be
  deterministic (seeded `random.Random` only). No `<text>`, no images.
* Only edit the files you own. Never edit `panels.py`, `build.py`, another
  agent's module or `cast/kit.py` (unless you are the kit owner). If you need a
  kit change, write a local helper in your own module.
* Do not run git commands that change state (no commit, no checkout, no stash).
* Keep each module readable: named helpers per body part, and constants for the
  palette.

## 4. How to work

1. Read this file, `cast/KIT.md` (the shared kit API, once it exists) and the
   reference character `cast/wren.py`.
2. Draw. Then **look** at the result:
   `python3 cast/preview.py <module>`, then open the PNGs in `cast/_preview/`
   with the Read tool. Check `zoom` for line quality, `scale` for readability at
   tiny and huge sizes, and `lights` for every preset.
3. Critique yourself like a strict art director and iterate. Expect many
   rounds. Before you finish, run through the checklist:
   * No stray or broken lines.
   * Nothing pokes outside a silhouette, and there are no gaps at the
     neck/collar or wrist/sleeve.
   * Hair fully covers the skull.
   * Left and right eyes match.
   * Rim light only on the rim side.
   * The character is recognisable from silhouette plus palette alone at 12%.
   * All expressions read at card size.
4. Finish with: the files you wrote, the final preview PNG paths, and any known
   weaknesses, stated honestly.

## 5. Appeal: make them likeable (user direction, highest priority)

The user's verdict on the first redraw direction: "much much better" and "make it
more likeable". Technical polish is not enough. A reader should like each person
at first glance and know who they are from one image.

* **One-line read.** Every character sheet must answer "who is this?" instantly:
  silhouette, signature pose, signature prop and signature expression all say the
  same thing. Each brief gives you the hook.
* **Faces with life.**
  * Eyes are generous: large iris, a clear catchlight, soft reflected light in
    the lower iris.
  * Cheeks are soft and jaws are clean. No gaunt hollows or carved eye-bags,
    except where a brief asks for them.
  * Skin is alive: a faint warm blush on the cheeks, nose and ear tips, even on
    pale characters.
* **Signature default expression.** When the caller gives no `eyes`/`mouth`/
  `brow`, draw the character's own default (June's cheeky grin, Otto beaming,
  Dorian's smirk, Wren's deadpan). Explicit keys always win.
* **Poses with personality.** No one stands like a mannequin. Weight shift,
  hands doing something characteristic, a tilt of the head.
* **One endearing detail** per character that a fan would draw: a cowlick, a
  bandaged finger, a crooked pin, a pencil in a bun.
* **Villains are charismatic**, not ugly. Severin is serene and beautiful in a
  frightening way; Dorian is the handsome bully you later forgive.
* Never trade away the dark, elegant manhwa look for cuteness in the main art.
  The cute register lives in the chibi.

### Chibi contract (new, required for every human character)

```python
def chibi(variant=None, mood="default") -> str
```

* Chibi frame: origin (0,0) at feet center on the ground, total height about
  200 units, about 2.3 heads tall, x within ±90. Sheet viewBox:
  `-100 -215 200 230`.
* Build it with the kit's chibi builder (see KIT.md) so all chibis match: thick
  clean outline, big sparkly eyes, mitten hands, the main model's palette and
  hair shape simplified to 5–8 big clumps.
* It shows the character's funniest or sweetest self, with a prop (the brief
  suggests one).

### Family resemblance

Jonah Reed, Lily Reed and Miriam Reed are one family: the same warm brown eyes
and eye shape language. Wren's body is not Jonah's, but the deadpan is the same.

## 6. Output size budget (hard rule)

The book is one self-contained HTML file. Every model is embedded many times, so
each call must stay small:

| output | max `len(svg)` |
|---|---|
| `head(body=True)` | 90 KB |
| `head(body=False)` | 60 KB |
| `figure` | 160 KB |
| `back_head` | 50 KB |
| `chibi` | 30 KB |

Use the kit's path output (few true bezier segments, 1-decimal numbers), never
dense resampled polylines. Check with `python3 -c "import cast.<name> as m;
print(len(m.head()), len(m.figure()[0]), len(m.chibi()))"` before you finish.
