# Cast prep, Arc 1 (chapters 2–10): extras, Mags and Fennick

## 1. `cast/extras.py`: reusable unnamed people
Chapters keep needing crowds, students, soldiers and officials. Build ONE module
with variants, each with `head(variant, expr, lit, body, part)` and
`figure(variant, expr, lit, rim)`. Design each variant so it reads clearly at
small size and does not look like a main character.

| variant | look |
|---|---|
| `student_m`, `student_f` | Lanternhall students in the charcoal-navy coat (same coat language as Wren's, without his patch) |
| `student_lantern` | a higher-Grade student in the black-and-crimson Lantern coat (Dorian's crowd) |
| `student_beacon` | white-and-gold Beacon uniform (Solenne's peers) |
| `vigil` | a Vigil soldier: deep green coat (Iona's colour), steel half-helm, spear or lantern pole |
| `auditor` | Concord secret police: long gray coat, high collar, a glowing blue lens-visor over the eyes; faceless and menacing |
| `citizen_m`, `citizen_f` | plain working people of the Kindle Ward: muted browns, aprons, caps |
| `elder` | an old man or woman with a cane |
| `child` | a ward child of about 8 |
| `instructor` | an elderly bald instructor with round brass spectacles and a brown-trimmed robe (Instructor Pell, Ch 8) |

Give every variant a seed-able face (`expr` keys as usual). Vary skin tones
across variants. Heads ≤ 70 KB, figures ≤ 120 KB.

## 2. `cast/mags.py` and `cast/fennick.py` (from Ch 10, recurring)
Find their descriptions in `cast/ref/chapters/ch10.md` (search the ART lines for
"MAGS" and "FENNICK"). Members of Otto's Order of the Hush:

* **Mags:** a short, freckled kitchen apprentice.
* **Fennick Wexley:** Otto's lanky, nervous cousin, with heavy eye-bags and rat-patrol leathers.

Each needs `head` and `figure`, a signature default expression, and one
endearing detail.

## Registration
Add every new key to the HEADS and FIGS dicts in `cast/__init__.py` (add entries
only; change nothing else there):

* Extras: keys `x_<variant>`, e.g. `"x_auditor": ("extras", "auditor")`.
* Mags and Fennick: keys `mags` and `fennick`.

The chapter artists then call `hd("x_auditor", ...)` and
`fig("x_auditor", "x_auditor", ...)`.
