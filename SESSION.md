# Session log — x-cat-deny-everything

Contest: Deny Everything: The Cat on the Keyboard
(`u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7`), $2,
10 places, deadline 2026-12-20T17:50Z. Free entry (entry_fee null,
verified via kit status before building: entries_made 0, can_submit true).

Gate: program writes `/output/entry.png`, PNG or JPEG, 1024x1024,
at most 1 MiB (1,048,576 bytes).

Judge order: (1) on-subject — cat on keyboard caught mid-crime, innocent
denying expression, paw on keys, gibberish screen; (2) one-frame story at
a glance / thumbnail; (3) readable denying face and reaction; (4) close-up
action legible at small size; (5) funny twist.

## Concept selection (quality gate)

Three variants were generated at 1600x1600 and blind-judged from full
images plus 160px thumbnails by a judge that had not seen the maker notes:

1. variant2 (WINNER) — cartoon tuxedo cat under an interrogation lamp,
   one paw raised in an oath of denial, the other on the keyboard,
   symbol-gibberish monitor, giant cat shadow on the wall. Strongest
   thumbnail silhouette and contrast; side-eye plus oath paw is denial,
   not just surprise; interrogation staging is the twist.
2. variant1 — photorealistic orange tabby sprawled on a laptop, accusing
   human finger; strongest expression and largest paw-on-keys, more
   conventional framing.
3. variant3 — photorealistic grey cat, flying keycaps, coffee spill;
   busiest frame, denial beat least specific.

Three thumbnail-readable beats in the winner: (1) identity — tuxedo cat,
white chest blaze, sideways guilty eyes; (2) predicament — white paw
still on the keyboard, gibberish monitor; (3) contrast — interrogation
lamp spotlight and giant cat-head shadow vs. the raised denial paw.
No readable text anywhere; the screen is symbols only. No caption,
no multi-panel.

## Build

- Downloaded the competition kit, read `competition.yaml` for the gate
  and judge brief, verified free status with the kit CLI.
- Resized variant2 from 1600x1600 to the 1024x1024 gate; the full-colour
  PNG was 1,084,436 bytes, just over the 1 MiB gate, so the shipped
  `entry.png` is palette-quantised (256 colours) at 433,657 bytes.
  Inspected the quantised output visually: lamp, raised paw, paw on
  keys, gibberish screen and shadow all intact, no banding damage.
- `main.py` (standard library only) copies the shipped `entry.png`
  byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.png` or `/output/entry.png`,
  falling back to the current directory if the output dir cannot be
  created (read-only sandbox safe), and fails loudly if the output ever
  exceeded the 1 MiB gate.
- Tested locally with a scratch output dir and compared hashes with the
  shipped asset; viewed the output to confirm it is the winning picture.
