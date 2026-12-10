# UNWEPT cast kit (`cast/kit.py`)

The shared drawing kit for cast v2. Every character module starts with

```python
from art import *
from cast.kit import *      # import AFTER art: kit's P() replaces art.P (same signature, smaller output)
```

The reference character is `cast/wren.py` (Wren in three looks + Jonah). When this guide says
"see `wren._hair_front`", open that function and copy the pattern, not the numbers.

Run everything from `unwept/art_src`. Look at every change:

```
python3 cast/preview.py <module> [--only bust,full,expr,lights,zoom,scale] [--variant x]
python3 cast/preview.py --snippet "cast.<module>.chibi('x')" --vb "-100 -215 200 230" --px 600 --out cast/_preview/<you>_chibi.png
```

Always pass your own `--out` prefix for `--snippet/--panels/--sheets`; other artists render at the same time.

---

## 0. Hard rules

1. **Output size budget** (measured with `len()` of the returned string):

   | output | budget |
   |---|---|
   | `head(body=True)` | **90 KB** |
   | `head(body=False)` | **60 KB** |
   | `figure()` | **160 KB** |
   | `back_head()` | **50 KB** |
   | `chibi()` | **30 KB** |

   Decorate every public function (`head`, `figure`, `back_head`, `chibi`) with `@svg_scope` and check
   with `budget(svg, 90, "head lanternhall")`. Wren's current sizes are listed at the end of this file.
2. Ink is `LINE` (`#120c18`), never black. Key light upper-left; rim light on `L["rim_side"]`.
3. Ids only through `uid()`. Randomness only through a seeded `random.Random`. No `<text>`, no images.
4. Edit only your own module. If you need a kit change, write a local helper and tell the kit owner.

---

## 1. Frames

| frame | origin | landmarks |
|---|---|---|
| **head** | face centre (0,0) | eyes y 0..6, chin ~70, hair top ~-110, ears x +-46; `body=True` fills shoulders to y=270, x +-175. Bust vb `-170 -150 340 330`, expression card vb `-95 -125 190 205`. |
| **figure** | x centre 0, soles y=965 | adult hair top ~0..20, x within +-190. Return `(svg, scale)`. |
| **chibi** | feet centre on the ground (0,0) | ~200 tall (2.3 heads), x within +-90, head centre `CHIBI_HEAD`=(0,-130), chin -86, skull top -174. Sheet vb `-100 -215 200 230`. |
| **hand-local** | wrist (0,0), hand hangs toward +y | side=+1 = viewer-right arm; ~96 long at s=1. |
| **foot-local** | ankle (0,0) | ground at y=36*s; toes turn out toward `side`. |

---

## 2. Build a character in 8 steps (follow `wren.py`)

1. **Palette and config.** Named colour constants, a `CFG` per variant (face archetype, eye preset,
   build), `FACE_OVER` / `EYE_OVER` tweaks, `PROFILE`. See the top of `wren.py`.
2. **Normalise inputs and pick a signature default.** `L = norm_lit(lit, rim)`,
   `X = norm_expr(expr, brow="flat", mouth="flat")`. Keys the caller passes must win. See `wren._expr`
   (Wren gets heavier lids when the caller sets no `eyes`; Jonah a soft brow).
3. **Face.** `F = face_shape(arch, width, jaw, length)`, `ear(...)`, `neck(..., scm=)`. Fill, then shade
   *by form*: `soft_light`, `crescent(F["d"], (11, 2), sk["s"])`, cheek and socket shapes, faint blush,
   all clipped to the face. See `wren._face_layers`.
4. **Features.** `Pm = eye_params(preset, **over)`, `eye_pair`, `nose`, `mouth`, `brow_pair`.
   Brows: draw once under the hair, then again over the hair at ~0.4-0.5 opacity. See `wren._features`, `wren._brows`.
5. **Hair (the identity).** Build big pointed clumps with `clump()` (wren uses a `_cl` wrapper so
   `bow>0` always bulges outward), in layers: back dome + nape (darkest), crown mass, tufts, side locks,
   bangs, a few loose strands. Draw with `hair_layer` (fill + cel shadow + partial edge lines), shade with
   a gradient, `angel_ring`, 1 strand line per big clump, `hair_cast` on the forehead (clip it above the
   eyes) and `rim_light(..., half=)`. See `wren._wren_hair`, `wren._hair_back`, `wren._hair_front`.
6. **Bust.** `bust_base(F, sk, L, build)` gives the shoulder silhouette `body_d` to y=270. Split the
   neck area into layers that both the bust and the figure reuse: behind the neck (collar lining, hood),
   the neck, the garment, then the collar/neckline/hood front. See `wren._neck_layers`, `wren._bust_torso`,
   `wren._head_parts`, `wren.head`.
7. **Figure.** `J = contrapposto(heads=7.5)`; place the head with `G(svg, *J["head"], J["hs"])`. Torso:
   `torso_shape(J, ease, hem_y, hem_flare)`. Legs: `trouser_leg` / `leg`, then `shoe`. Arms: `sleeve`
   (clip with `wren._set_in` for set-in sleeves, `wren._drop_shoulder` for hoodies), `hand(...)` with a
   prop under the fingers. Add 2-4 folds at every joint (`fold`, `fold_fan`, `zfolds`, `drape`). Layer
   order: back hair, collar back, neck, legs/shoes, torso, arms, collar front, face. See
   `wren._fig_lanternhall`, `_fig_tunic`, `_fig_earth`, `figure`.
8. **Back view, chibi, checks.** `back_head` (Wren only), `chibi(variant, mood)` with `chibi_body`.
   Then: `preview --only bust,full,expr,lights,zoom,scale`, panels, and `budget()`.

---

## 3. API

Signature, then one usage line. Unless noted, functions return an svg string and work in whatever
frame you draw in.

### Lighting, colour, expression

| function | usage |
|---|---|
| `norm_lit(lit=None, rim=None)` -> dict | `L = norm_lit(lit, rim)` fills rim, rim_side, shade, amb, amb_t, rim_w, key |
| `norm_expr(expr=None, **defaults)` -> dict | `X = norm_expr(expr, brow="flat")`; clamps `look` to +-6 |
| `LIT_DEFAULTS`, `EXPR_DEFAULTS` | the contract defaults |
| `hex6(c)`, `hexrgb(h)` | `'#abc'` -> `'#aabbcc'`; kit `mix/dark/light` accept 3-digit hex (art.mix does not) |
| `mix(a, b, t)`, `dark(c, t)`, `light(c, t)`, `mul(a, b)`, `luma(c)` | colour maths |
| `tint(col, L, k=1)` | shift toward the ambient light: `tint(COAT, L)` |
| `skin_tones(base, L)` -> b,s,o,h,ln,lip,blush | warm shadows; ambient only half-tints skin so faces never go gray |
| `hair_tones(base, L, hi=None, wet=False)` -> b,s,o,h,ring,strand,strand_hi | `hr = hair_tones(HAIR, L, HAIR_HI)` |
| `cloth_tones(base, L, sheen=.2)` -> b,s,o,h | `ct = cloth_tones(COAT, L)` |
| `tones(base, L, kind)` | dispatcher: `"skin"`, `"hair"`, `"cloth"` |
| `UNDERTOW`, `UNDERTOW_HI`, `LINE` | `#a673ff`, `#b48cff`, `#120c18` |

### Geometry and paths

| function | usage |
|---|---|
| `vadd vsub vmul vlen vnorm vperp lerp dist rot mirror` | 2-tuples; `vperp((1,0)) == (0,1)` |
| `cubic(p0,p1,p2,p3,t)`, `cubic_pts(...,n)`, `quad`, `quad_pts` | Bezier sampling |
| `spline(pts, closed=False, tension=1, corners=())` -> d | Catmull-Rom through every point, compact relative output; `corners` stay sharp |
| `spline_pts(pts, ..., n=8)` | points on the same curve |
| `poly_len(pts)`, `resample(pts, k)`, `simplify(pts, tol=.15)` | length, even resampling, Ramer-Douglas-Peucker |
| `ribbon(center, widths, bias=0)` -> d | filled band around a centre line |
| `taper(pts, w, prof="lens"\|"tail"\|"head"\|"brush"\|"even"\|fn)` -> d | tapered shape; the workhorse for lashes, folds, strands |
| `tline(pts, w, col, prof="lens", op=None)` | `tline([(0,0),(10,4),(20,2)], 2, LINE)` - use instead of stroked paths |
| `num(v)`, `fmt(p)` | compact number / point formatting |

### Shading primitives

| function | usage |
|---|---|
| `clip_to(ds, content)` | clip content to the union of path(s) |
| `mask_to(white, black, content, black_tf="", blur=None)` | content where white and not black |
| `crescent(ds, edge, fill, op=1, occl=())` | strip inside the shape along edges facing `edge`: `crescent(d, (9, 2), t["s"])` |
| `form_shadow(ds, col, depth=6, angle=40)` | crescent away from the key light |
| `cel(shape_d, shadow_d, col)` | a shadow shape clipped to the form |
| `rim_light(ds, L, w=None, occl=(), op=.95, up=.35, side=None, half=None)` | `rim_light([coat_d], L, half=0)`; `half` = centre x, only the rim side of it is lit; `occl` = shapes in front |
| `cast_shadow(ds, onto_d, offset, col, op)` | e.g. jaw on neck |
| `soft_light(shape_d, L, box, op, cx, cy, r)` | key-light bloom |
| `vgrad_fill(shape_d, box, stops)` | vertical gradient fill |
| `outline(ds, sw=2.4)` | silhouette pass: draw BEFORE the fills, the fills leave a clean outer line |
| `glow_dot(x, y, r, col)` | small glowing point |
| `defs(*items)` | wrap items in `<defs>` |

### Size control

| function | usage |
|---|---|
| `@svg_scope` | decorate `head/figure/back_head/chibi`; repeated long paths become one `<defs>` entry plus `<use>` |
| `P(d, fill, stroke, sw, op, flt, cap, extra)` | drop-in for art.P that shares paths inside a scope |
| `shape(d, attrs="")` | raw `<path>`/`<use>` with attribute text (used by clip/mask helpers) |
| `budget(svg, limit_kb, name)` -> KB | prints `[budget] ...` when over |

### Face construction (head frame)

| function | usage |
|---|---|
| `FACE_ARCH` | `teen_m, adult_m, soft_m (young adult, full cheeks), teen_f, adult_f, strong, gaunt, round, child, young` (+ long aliases) |
| `face_shape(arch, width=1, jaw=1, length=1, chin=1)` -> F | `F = face_shape("teen_f", jaw=.95)`; F has d, eye_y, ix, brow, nose, mouth, ear, neck, cheek, jaw, chin_y |
| `face_x_at(F, y)` | half-width of the face at height y |
| `ear(side, F, sk, L, size=1, lobe=1)` -> (svg, d) | `ears = [ear(s, F, sk, L) for s in (-1, 1)]` |
| `neck_shape(F, nw, top, base, flare, scm)` -> d, `neck(F, sk, L, nw, top=24, base=112, flare, scm=0)` -> (svg, d) | `scm>0` widens the top toward the ears; the shape runs 30 units below `base` - hide it under clothing |
| `BUILDS`, `bust_base(F, sk, L, build="m", nw=None, skin=True, neck_svg=None, neck_d=None)` -> dict | `B = bust_base(F, sk, L, "f")`; fill `B["body_d"]` with the garment; `skin=True` gives chest + clavicles |

### Eyes, brows, nose, mouth, extras (head frame)

| function | usage |
|---|---|
| `EYE_PRESETS`, `eye_params(preset, **over)` | `Pm = eye_params("doe", r=11)` keys: w, hu, hl, slant, r, lid, lash, crease, flick, lashes, bags, rx |
| `eye(side, Pm, x, y, iris, mode, look, glow, hl, sk, L, welling, sclera)` | one eye; (x, y) = inner corner; modes normal, wide, pin, half, closed, dead |
| `eye_pair(F, Pm, X, sk, L, iris)` | both eyes from expr X |
| `BROW_KINDS`, `brow(side, Pm, x, y, kind, col, th, length, gap)`, `brow_pair(F, Pm, kind, col, ...)` | one clean tapered shape per brow |
| `nose(F, sk, L, size=1, bridge=True)` | side-plane wedge + tip mark |
| `MOUTHS`, `mouth(mode, F, sk, L, w=1)`, `mouth_corner(mode, F, w, side)` | flat frown smile smirk tiny open cough o grit sob |
| `sweat(x, y, s)`, `tears(F, Pm, side, sk, amount)`, `blush(F, sk)`, `freckles(F, seed)`, `droplet(x, y, r)`, `wet_skin(F, sk)`, `sludge(x, y, length, side)` | expression extras |
| `glow_cracks(x, y, size, seed, col, n, base, spread, op)` | Wren-family violet cracks |

### Hair

| function | usage |
|---|---|
| `clump(root, tip, w, bend=0, curl=0, belly=.3, skew=0, exp=.85, n=12, wet=False)` -> Clump | pointed clump; `Clump.d`, `.spine`, `.hw`, `.nrm` |
| `hair_layer(clumps, fill, line_w, sil_w, shadow, edge, span, full=False)` | fills + cel shadow + partial edge lines; `full=True` for chibis |
| `clump_edges(cl, col, w, span)`, `clump_strands(cl, col, offs, w, span)` | separation lines / 1-2 strand lines |
| `angel_ring(cx, cy, rx, ry, a0, a1, n, length, width, col, flow)` | broken highlight band; clip to the hair mass |
| `hair_cast(ds, onto_d, col, offset, op)` | hair shadow on the forehead |
| `wet_tips(clumps)`, `wet_streaks(clumps)` | wet variant |

### Figure

| function | usage |
|---|---|
| `ik2(a, c, l1, l2, bend)` | two-bone joint |
| `contrapposto(heads=7.5, weight=-1, tilt=5, ...)` -> J | hs, head, H, crown, chin, pit, sh, chest_y, waist, navel, hip, pelvis, crotch, knee, ankle, bone lengths |
| `arm_joints(J, side, wrist, bend=None)` | elbow for a wrist position |
| `limb(bones, out_prof, in_prof, side)` -> dict d, outer, inner, axis(u), tangent(u) | generic contour (u = bone index + fraction) |
| `ARM_OUT ARM_IN LEG_OUT LEG_IN` | half-width profiles |
| `arm(sh, el, wr, side, k=1)`, `leg(hip, kn, an, side, k=1)` | anatomical bare limbs (+ landmarks elbow, forearm, knee, calf...) |
| `sleeve(sh, el, wr, side, k, ease, cuff, start, end)`, `trouser_leg(hip, kn, an, side, k, ease, hem, flare, end)` | clothing over limbs; `end<2` stops early |
| `ragged_limb(Lm, n, amp, seed)` -> d | torn end for a sleeve/trouser dict |
| `torso_shape(J, ease, k, waist_k, hem_y, hem_flare)` -> dict d, right, left, armpit, neck | neck, trapezius, shoulder cap, lats, waist, hip |
| `hand(x, y, pose, side, s, ang, col, sk, L, glove, cuff, prop_under)` | relaxed, fist, hold, open (pocket = nothing); `ang = -degrees(atan2(dx, dy))` of elbow->wrist |
| `hand_grip(x, y, side, s, ang, pose)` | world point of the hold grip (hang props from it) |
| `pocket_hand(wrist, el, lip_d, sleeve_col, L)` | sleeve end + pocket lip |
| `shoe(x, y, side, kind, col, s, L, sole, accent, skin, height, wrap, mud)` | sneaker, boot, shoe, bare, wrapped; use `s~1.3` and `y = ground - 36*s` on a 7.5-head figure |

### Fabric

| function | usage |
|---|---|
| `fold(p0, p1, w, col, bend, op)` | one tapered fold |
| `fold_fan(at, dirn, n, length, spread, col, w)` | folds radiating from a bent joint |
| `zfolds(a, b, n, amp, col)` | scrunched sleeve / trouser break |
| `drape(top, bottom_y, n, width, col)` | hanging folds |
| `ragged_edge(a, b, n, amp, seed)` -> points | torn hem |
| `hem(pts, h, col, hi, stitch)`, `seam(pts, col, sw, dash)`, `cord(pts, col, w)` | trims, stitches, rope |

### Chibi builder (chibi frame)

| function | usage |
|---|---|
| `chibi_body(skin, outfit, eyes, iris, mouth, blush, hl, glow, pose, hair_back, hair_front, prop, prop_back, extra, lit)` | 2.3-head body, big head, mitten hands, 3-unit outline |
| `chibi_eye(x, y, mode, iris, side, hl, glow)` | normal, half (deadpan), closed (happy ^), dead, wide |
| `chibi_mouth(mode, x, y)` | flat, smile, cat (:3), o, open, frown |
| `CHIBI_HEAD`, `CHIBI_FACE`, `CHIBI_OUT` | layout constants |

`outfit` = `dict(top, bottom, shoes, hands=None (mittens in skin), trim=None)`. `pose` = `stand`, `hug`
(mittens meet at the chest; put the hugged item in `prop_back`) or `wave`. Hooks are callables
`f(H)` (or plain svg strings) drawn in the chibi frame; `H = dict(cx, cy, face_d, top, L)`:
`hair_back` behind the head, `hair_front` over the face, `extra` over the body (collar, scarf),
`prop_back` behind the arms, `prop` last (a pet on the head). Example from `wren.chibi`:

```python
@svg_scope
def chibi(variant=None, mood="default"):
    return chibi_body(SKIN, dict(top=COAT, bottom=TROUSER, shoes=BOOT, hands=GLOVE), iris=IRIS,
                      pose="hug", eyes="half", mouth="flat",
                      hair_back=_chibi_hair(False), hair_front=_chibi_hair(True),
                      prop_back=_bread(0, -60, 1.0, -6, L, bite=True))
```

Use `hair_layer(..., full=True)` for chibi hair (clean outlines, small output). Moods to support:
`default`, `happy` (closed eyes + cat mouth), `dead`, `shock`.

---

## 4. Pitfalls I hit (avoid them)

* **Neck extension shows.** `neck_shape` runs 30 units below `base` so it can hide under the collar.
  If you show skin there (open necklines) pass your neck into `bust_base(..., neck_svg=, neck_d=)`,
  which clips it; never draw the raw neck over clothing.
* **Rim light on inner edges.** `crescent`/`rim_light` light every edge facing the rim side, including
  the inner edge of the far arm or a coat split. Pass `half=<centre x>` and occluders.
* **Puffy sleeves.** A sleeve cap pokes above the shoulder. Clip sleeves below the acromion->deltoid
  line (`wren._set_in`); for hoodies also hide the sleeve inside the torso above the armpit
  (`wren._drop_shoulder`).
* **Brows as hatching.** Haloed brows over black bangs look scribbly at 3x. One tapered shape, under the
  hair at full strength and over it at ~0.4.
* **Hair cast shadow on the cheeks.** Clip `hair_cast` above the eye line.
* **Gray skin under coloured light.** Use `skin_tones` (it half-tints and re-warms); never `tint(skin, L)`
  at full strength.
* **Glow halos.** Large blurred halos read as bruises on skin. Keep glow around the iris only.
* **Catchlight under a heavy lid.** `eye` keeps the highlight below the lid line; if you draw your own
  eyes do the same.
* **`art.mix` with `#abc`** crashes. Kit colour helpers accept it; art's do not.
* **Hands.** Do not outline every finger; one silhouette pass + separation lines, thumb root without a
  line (that is how `hand()` works now). Scale ~0.9-1.0 on a 7.5-head figure.
* **Size blow-ups.** Dense sampling and per-tick paths explode the file. Keep curves short in points
  (taper/clump already do), merge many small marks into one path (`cord` does), never loop hundreds of
  `P()` calls, and always use `@svg_scope`.
* **Imports.** `from cast.kit import *` must come after `from art import *` so kit's `P` wins.
* **Path strings are compact and relative.** `spline()` output is `M<abs>c...s...z` in relative
  coordinates. Concatenating several `spline()` strings into one `d` is fine (each starts with an
  absolute `M`), but never parse or regex coordinates out of a `d`; keep the point lists instead.
* **`<use href>`** needs an HTML page or an SVG2 renderer (Chrome, the book). It only appears inside
  `@svg_scope`; outside a scope you get plain `<path>` elements.
* **Determinism.** Every `random.Random(seed)`; ids via `uid()` (the scope relies on it).

---

## 5. Wren reference sizes (KB, after the budget pass)

| variant | head | head(body=False) | figure | back_head | chibi |
|---|---|---|---|---|---|
| lanternhall | 66.7 | 53.5 | 112.9 | 34.2 | 41.1 (12.8 of it is `beasts.crumb`) |
| tunic | 78.6 | 54.2 | 121.1 | 35.2 | 27.2 |
| earth | 53.3 | 41.9 | 85.3 | 27.6 | 21.5 |

Worst expressions measured: tunic `cracks+glow+wide` head 88.3 / 59.5 (body=False) / figure 141.1;
lanternhall `wet` 71.9 / 58.3 / 118.1. Before the budget pass a head was ~520 KB.

What got it there (all in the kit, so you get it for free): relative `c`/`s` path syntax in tenths,
`S`-smooth joins, fewer samples per taper/clump, RDP on ribbons, one path for many small marks
(cord ticks, crack passes, ring slivers, iris fibres), `<use>` for repeated shapes, round caps on one
wrapper `<g>`.
