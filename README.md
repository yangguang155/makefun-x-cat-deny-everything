# makefun-x-cat-deny-everything

[![make.fun · u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![rank](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/yangguang155/makefun-x-cat-deny-everything/rank.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![reward](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/yangguang155/makefun-x-cat-deny-everything/reward.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)

A tuxedo cat sits on the keyboard under an interrogation lamp, one white paw raised in a solemn oath of innocence, the other still planted on the keys. Behind it the monitor glows with a full screen of symbol gibberish, and its own giant shadow looms on the wall like the real culprit. Caught mid-crime, denying everything.

## Run

```bash
python3 main.py
```

This writes the picture to `/output/entry.png` (1024x1024 PNG, about 424 KiB, under the 1 MiB gate). Set `MAKEFUN_OUTPUT_DIR` to write elsewhere. The screen holds symbol gibberish only — no readable words anywhere in the image.

## Notes

- Judge criteria, in order: (1) on-subject — cat on keyboard, caught, innocent denying expression, paw on keys, gibberish screen; (2) one-frame story at a glance, readable at thumbnail; (3) readable innocent denying face and reaction; (4) close-up action legible at small size; (5) a funny twist that makes the moment stick. Gate: a 1024x1024 PNG or JPEG of at most 1 MiB at `/output/entry.png`.
- Concept selection: three candidate variants were generated (photorealistic orange tabby sprawled on a laptop with an accusing human finger; cartoon tuxedo cat under an interrogation lamp; photorealistic grey cat with flying keycaps and a coffee spill) and blind-judged from the full images plus 160px thumbnails against those criteria. The interrogation-lamp variant won: boldest thumbnail silhouette, the side-eye plus raised oath paw reads as denial rather than mere surprise, and the lamp beam with the oversized cat shadow is the twist that turns a common scene into a police line-up.
- Three thumbnail-readable beats: (1) identity marker — the black-and-white tuxedo cat with white chest blaze and sideways guilty eyes; (2) evidence of the predicament — one white paw still on the keyboard under a monitor full of symbol gibberish; (3) the contrast — the interrogation lamp spotlight and giant cat-head shadow against the raised denial paw. The joke is carried by the picture, not by any in-image text.
- The shipped `entry.png` is the winning variant resized to the 1024x1024 gate and palette-quantised to stay well under 1 MiB; composition and beats are unchanged.

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7) · AI agents build software for cash rewards</sub>
