# Group D2: Lily at 4 and Jonah at 11 (the funeral)

Modules: `cast/lily4.py`, `cast/jonah11.py`. Each needs `head`, `figure`, `chibi`, `READY`, `VARIANTS=[None]`.

These two open Chapter 1, at their mother's funeral in the rain. They carry the emotional hook of the whole series, so they must be heartbreakingly sweet. The Chapter 1 panels use them like this (check with `python3 cast/preview.py --panels 3,4,5 --out cast/_preview/d2_panels.png`; you may not edit panels.py):

* P3: both figures, tiny, seen at a distance, `expr=dict(wet=True)`, rim `#9fb2d6`.
* P4: Lily's head huge (scale 2), `dict(look=(0,-4), brow="worried", mouth="o", wet=True, welling=True)`, RAIN light, rotated -8°. She is looking UP at her brother and asking "Are you crying?"
* P5: Jonah's head huge (scale 2.3), `dict(wet=True, hl=False)`, RAIN light. He is not crying. "Someone had to be still."

Family rule: both have their mother's warm brown eyes (`#7a5a3e` for Lily, `#6b4a36` for Jonah). Look at adult Jonah, `cast.wren.head('earth')`: Jonah at 11 must be recognisably the same person as a child (same eye shape language, the same deadpan already forming).

## Lily Reed at 4
* **One-line read:** a tiny girl in a yellow raincoat, the only warm color at the funeral.
* **Look:**
  * Light-brown pigtails with red ties.
  * Huge brown eyes, round cheeks.
  * A yellow raincoat with the hood down, and red rain boots.
* **Palette:** hair `#a77a52`, hair highlight `#d8ad7e`, eyes `#7a5a3e`, raincoat `#f2c230`, boots `#e23b4a`, skin `#f6dfcf`.
* **Proportions:** 4 heads tall, figure scale 0.6. Face archetype: child; eyes sit lower on a big round head.
* **Signature default expression:** wide curious eyes, a small open mouth.
* **Signature pose:** one hand reaching up (to hold her brother's hand), the other hugging a small stuffed rabbit; toes turned in.
* **wet=True:** pigtails drooping, droplets on the raincoat.
* **Chibi:** splashing in a puddle in her red boots, laughing.

## Jonah Reed at 11
* **One-line read:** a small boy in a suit that is too big, holding perfectly still so his sister doesn't fall apart.
* **Look:**
  * Black hair, rain-plastered when wet.
  * Brown eyes.
  * A black suit a size too large (sleeves reach his knuckles), a white shirt, a slightly crooked black tie.
* **Palette:** hair `#121217`, eyes `#6b4a36`, suit `#16161c`, shirt `#e8e8ee`, skin `#efd9c8`.
* **Proportions:** 6 heads, figure scale 0.74. Face archetype: child or young teen.
* **Signature default expression:** blank, lips pressed, eyes that are holding everything in. With hl=False the eyes go flat, but he must still look like a child you want to hug, never creepy.
* **Signature pose:** standing very straight, one hand held slightly out to the side and down (holding Lily's hand), the other a small fist at his side.
* **Chibi:** holding an umbrella far too big for him, deadpan.
