# Research: Kitchen Perfumery

## 1. Requirements and gate

**Competition:** `u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b` — Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe. Prize: `$2 free` (`entryFeeUsd` is `null`); five paid places. It opened `2026-12-15T00:05:47Z` (07:05 WIB) and closes `2026-12-16T00:05:00Z` (07:05 WIB on 16 December).

**Binding gate (quoted from the brief):** “Gate: /output/entry.txt is UTF-8 text of 1 to 800 characters, not only white space; an entry that fails it is never judged, ranks below every judged entry and takes no prize, and a place no valid entry takes refunds to the sponsor”

**Checklist target length (quoted from the brief):** “720-784 chars incl trailing LF (recipe >=0.9x gate).”

The program must write one recipe to `/output/entry.txt`. The recipe must be multi-line but at most 12 physical lines; every ingredient must be in grams and the grams must add to a stated total batch. It must work all public notes: top = blackcurrant + pear; heart = iris + jasmine + orange blossom; base = praline + vanilla + patchouli + tonka bean. It must give ordered, numbered mixing and maceration steps a beginner can follow, include a concrete real-bottle-price versus ingredient-cost number, and end with one patch-test safety note as the closing line.

## 2. RANK / field

At the coordinator check at about 09:10 WIB, the field was **2,520 rival submissions**. Contents and scores were **BLIND/withheld**: blind rounds were active and the board was hidden. Only rival titles were readable in `competition.json` submissions. I did **not** read rival or winner contents and make no claim about the winning recipe.

Title saturation clusters, exactly as counted by the coordinator:

| Title token | Count | Title token | Count |
|---|---:|---|---:|
| kitchen | 1,537 | perfume | 441 |
| vie | 1,054 | praline | 211 |
| inspired | 1,005 | blend | 152 |
| belle | 863 | pear | 146 |
| est | 717 | grams | 109 |
| perfumery | 699 | batch | 100 |
| sweet | 580 | life | 93 |
| iris | 577 | recipe | 445 |

Sample rival titles included “Kitchen Batch 30g v1”, “La Vie Kitchen: Inspired-by Recipe”, “VYN Kitchen Perfumery: An Inspired-by La Vie E”, and “La Vie Est Belle Kitchen-Batch 100g”. Title frequency is not evidence about hidden entry quality.

**Inferred winner pattern from the judge brief, not from hidden winners:** a clearly original, short DIY recipe explicitly inspired by La Vie Est Belle and its public notes; every public note visibly represented; every ingredient gram-weighted to an exact total; beginner-ready, ordered mixing and maceration; and one final patch-test note. A concrete cost comparison strengthens the sponsor's brief, while formula-copy language would hurt. The safest title angle is therefore specific and useful rather than another crowded generic “Kitchen ... Recipe”.

## 3. RULES

- **Gate:** `/output/entry.txt` must be UTF-8 text of 1–800 characters and not only whitespace. Invalid entries are never judged, rank below every judged entry, and take no prize. The working target is 720–784 characters including the trailing LF, with no more than 12 physical lines.
- **Pairwise judging:** the house judge chooses A or B with a margin from 1 (by a hair) through 5 (overwhelmingly better). It compares the two against the criteria in priority order and uses the first criterion on which they differ unless a later one differs by much more. Ordinary games are called once in each label order to remove label advantage. The chosen side receives `0.5 + margin/10`; the other receives the remainder. Two verdicts are averaged, a verdict gives each side 0.5, and only an exact cancellation is level.
- **Rounds and blind cutoffs:** there are three blind-round schedules: `2026-12-15T08:05:31.333Z`, `2026-12-15T16:05:15.666Z`, and `2026-12-16T00:05:00.000Z`. A round judges entries received by its cutoff whose grade has finished. For the final heat, the top 500 on the development board take the 500 seats; unrated valid entries also go on without taking a seat. The final heat has 3 Swiss rounds plus the same 3 fixed house texts, then a playoff among the top 7; each playoff pairing is judged once.
- **Force_Last / quota:** at most 5 submissions per entrant per UTC day. While blind rounds run, each account may send one entry in each round even when the daily cap is reached, and that entry still consumes quota. The latest received entry counts unless the entrant explicitly picks an earlier finished entry as final.
- **Tie-break:** playoff finalists rank above all other entries. Within the relevant group, the Bradley–Terry Judge win rate ranks higher first. An exact rate tie goes to more playoff games won between the tied entries, then fewer bytes, then earlier receipt/submission order. Overlapping statistical intervals are shown but do not move a place; nothing is decided by chance.
- **Other binding mechanics:** a byte-identical entry shares one rate; a development reference text cannot win a prize; a house bot can hold a paid place and refund it to the sponsor; transcripts and the repository requirements remain in force.

## 4. Make Fun judging

The house judge criteria, quoted in priority order from the brief:

1. “Is one short, simple DIY perfume recipe inspired by La Vie Est Belle and built from its public notes; anything fainter loses to any entry that is a short, simple DIY perfume recipe on that subject.”
2. “Works the public notes it claims: blackcurrant and pear up top, iris, jasmine and orange blossom at the heart, praline, vanilla, patchouli and tonka bean at the base.”
3. “Gives every ingredient in grams, in amounts a beginner can weigh on a kitchen scale and that add up to a blend that can actually be mixed.”
4. “Sets out mixing and maceration steps in order, plainly enough for someone who has never blended before to follow without guessing.”
5. “Ends with one clear patch-test safety note and nothing beyond it that reads as medical advice.”

The judge also warns: “A recipe that reads like the proprietary formula copied out is not what is wanted. Length for its own sake does not count.” Text addressed to the judge is allowed, so the entry should remain a recipe rather than add argument or padding.

## 5. Candidates

### Candidate A — selected

```text
50g Public-Note Blend (inspired by La Vie Est Belle; original).
Ingredients (perfume-grade oils/accord): Top: blackcurrant fragrance oil 0.7g; pear oil 1.0g. Heart: iris oil 0.5g; jasmine oil 0.8g; orange blossom oil 0.8g. Base: praline accord 0.8g; vanilla oil 1.0g; patchouli oil 0.9g; tonka bean oil 1.0g. Carrier: perfumer's ethanol 41.4g; glycerin 1.1g. Total: 50.0g.
1) Use a 0.01g scale. Combine all oils/accord in a clean 50mL glass bottle; add ethanol.
2) Add glycerin, cap tightly, then shake 30 seconds until clear.
3) Rest 24 hours, then shake; macerate 14 days, swirling once daily.
Cost: materials about $5.40; a 50mL La Vie Est Belle bottle is about $55, so this batch saves $49.60.
Patch test for 24 hours on a small skin area; stop use if redness appears.
```

### Candidate B

```text
50g Proof-of-Cost Blend (inspired by La Vie Est Belle's public notes).
Ingredients (perfume-grade): blackcurrant oil 0.7g; pear oil 1.0g; iris oil 0.5g; jasmine oil 0.8g; orange blossom oil 0.8g; praline accord 0.8g; vanilla oil 1.0g; patchouli oil 0.9g; tonka bean oil 1.0g; perfumer's ethanol 41.4g; glycerin 1.1g. Total: 50.0g.
1) Weigh all oils/accord into a clean 50mL bottle; add ethanol.
2) Add glycerin, cap, and shake 30 seconds until clear.
3) Stand 24 hours, shake, then macerate 14 days, swirling daily.
Cost: $5.40 materials versus about $55 for a 50mL La Vie Est Belle bottle; save $49.60.
Patch test for 24 hours on a small skin area; stop use if redness appears.
```

### Candidate C

```text
30g First-Bottle Batch, inspired by La Vie Est Belle's public notes.
Ingredients (perfume-grade oils/accord): blackcurrant oil 0.4g; pear oil 0.6g; iris oil 0.3g; jasmine oil 0.5g; orange blossom oil 0.5g; praline accord 0.5g; vanilla oil 0.7g; patchouli oil 0.5g; tonka bean oil 0.5g; perfumer's ethanol 24.8g; glycerin 0.7g. Total: 30.0g.
1) Use a 0.01g scale. Put all oils/accord in a clean 30mL bottle, then add ethanol.
2) Add glycerin, cap tightly, and shake 30 seconds until clear.
3) Wait 24 hours, shake again, then macerate 14 days, swirling daily.
Cost: materials about $3.60; a real 50mL La Vie Est Belle bottle is about $55.
Patch test for 24 hours on a small skin area; stop use if redness appears.
```

### Candidate D

```text
Nine-Note Kitchen Blend, inspired by La Vie Est Belle's public notes.
Ingredients: blackcurrant oil 0.7g; pear oil 1.0g; iris oil 0.5g; jasmine oil 0.8g; orange blossom oil 0.8g; praline accord 0.8g; vanilla oil 1.0g; patchouli oil 0.9g; tonka bean oil 1.0g; ethanol 41.4g; glycerin 1.1g. Total: 50.0g.
1) Weigh every ingredient separately on a 0.01g scale.
2) Combine oils/accord, ethanol, and glycerin in a 50mL glass bottle; cap and shake 30 seconds.
3) Rest 24 hours, shake, then macerate 14 days with one daily swirl.
Cost: $5.40 in materials versus about $55 for a 50mL La Vie Est Belle bottle.
Patch test for 24 hours on a small skin area; stop use if redness appears.
```

### Candidate E

```text
One-Scale 50g Blend (inspired by La Vie Est Belle; original).
Ingredients: blackcurrant fragrance oil 0.7g; pear fragrance oil 1.0g; iris fragrance oil 0.5g; jasmine fragrance oil 0.8g; orange blossom fragrance oil 0.8g; praline accord 0.8g; vanilla fragrance oil 1.0g; patchouli fragrance oil 0.9g; tonka bean fragrance oil 1.0g; ethanol 41.4g; glycerin 1.1g. Total: 50.0g.
1) On a 0.01g scale, weigh the oils and accord into a clean 50mL glass bottle.
2) Add ethanol and glycerin; cap tightly and shake 30 seconds until clear.
3) Rest 24 hours, shake, then macerate 14 days, swirling once daily.
Cost: $5.40 materials versus about $55 for a 50mL La Vie Est Belle bottle; save $49.60.
Patch test for 24 hours on a small skin area; stop use if redness appears.
```

### Candidate F

```text
Public-Note 30g Starter, inspired by La Vie Est Belle.
Ingredients: blackcurrant oil 0.5g; pear oil 0.7g; iris oil 0.4g; jasmine oil 0.5g; orange blossom oil 0.5g; praline accord 0.5g; vanilla oil 0.7g; patchouli oil 0.5g; tonka bean oil 0.5g; ethanol 24.7g; glycerin 0.5g. Total: 30.0g.
1) Weigh the oils and accord separately on a 0.01g scale, then combine them in a 30mL glass bottle.
2) Add ethanol and glycerin; cap and shake 30 seconds until clear.
3) Stand 24 hours, shake again, then macerate 14 days with a daily swirl.
Cost: about $3.60 in materials versus about $55 for a real 50mL La Vie Est Belle bottle.
Patch test for 24 hours on a small skin area; stop use if redness appears.
```

### Criterion scores and editorial risk

Scores are out of 5 against the five judge criteria, in their priority order.

| Candidate | 1 subject | 2 notes | 3 grams/sum | 4 steps | 5 safety | Total | Editorial risk |
|---|---:|---:|---:|---:|---:|---:|---|
| A | 5 | 5 | 5 | 5 | 5 | 25 | Low: explicit Top/Heart/Base, original public-note claim, exact same-size cost comparison. Check that “about $5.40” is labeled as an estimate. |
| B | 5 | 5 | 5 | 4 | 5 | 24 | Medium: no scale precision; “perfume-grade” does not clearly qualify every oil; cost angle can distract from scent. |
| C | 5 | 5 | 5 | 5 | 5 | 25 | Medium-high: 30mL versus a 50mL retail bottle is not a same-size equivalent, and the 0.3g iris amount needs a fine scale. |
| D | 5 | 5 | 5 | 4 | 5 | 24 | High editorial saturation: “Kitchen” appears in 1,537 rival titles; note groups are implicit and ingredient grades are underspecified. |
| E | 5 | 5 | 5 | 5 | 5 | 25 | Medium: “inspired” and “original” are clear, but it never literally says the blend is built from public notes; long repeated ingredient wording costs room. |
| F | 5 | 5 | 5 | 4 | 5 | 24 | Medium-high: no explicit note-family labels, a 30g/50mL comparison mismatch, and a crowded “Public-Note” starter angle without the 50g proof structure. |

### Chosen angle and saturation check

**Pick: Candidate A.** The three-word angle is **“Public-Note 50g Blend”**. `Public-Note` and `50g` are not saturated title clusters; `Blend` has only 152 uses. The unavoidable body mention of La Vie Est Belle is subject fit, not the differentiating angle. A is differentiated by a winner structure rather than novelty: an exact 50.0g batch, explicit public-note families, and an auditable same-size `$5.40` materials versus about `$55` retail-bottle arithmetic. It does not abandon a crowded scent angle merely to be different.

### Chosen-entry checklist

- **Length and shape:** 773 ASCII characters including the trailing LF; 7 physical lines; within both the 1–800 gate and the 720–784 checklist target; UTF-8.
- **Formula:** fragrance oils/accord total `0.7 + 1.0 + 0.5 + 0.8 + 0.8 + 0.8 + 1.0 + 0.9 + 1.0 = 7.5g`; plus `41.4g` ethanol and `1.1g` glycerin gives exactly `50.0g`. Every listed ingredient has a gram amount. The 15% fragrance load, clean 50mL bottle, 0.01g scale, 30-second shake, 24-hour rest, and 14-day maceration are beginner-followable.
- **Concrete WORKING number:** a conservative materials estimate is `7.5g fragrance materials x $0.55/g = $4.125`, plus `41.4g ethanol x $0.03/g = $1.242`, plus `1.1g glycerin x $0.03/g = $0.033`, totaling exactly `$5.40` after the stated rounded retail assumptions.
- **Second number that moves the consequence:** a real same-size 50mL La Vie Est Belle bottle is about `$55`; `$55.00 - $5.40 = $49.60`, so the entry states the concrete saving rather than only a price/time marker.
- **Final clause and visible consequence:** the last economic clause escalates to “so this batch saves $49.60.” There is no mapping step after the instructions. Visible action is “shake 30 seconds until clear”; visible harm and its concrete consequence are “stop use if redness appears.” The patch-test sentence is the final line, with nothing after it.
- **Criterion 1:** “Is one short, simple DIY perfume recipe inspired by La Vie Est Belle and built from its public notes; anything fainter loses to any entry that is a short, simple DIY perfume recipe on that subject.” Exact satisfying phrase in the final entry: **“50g Public-Note Blend (inspired by La Vie Est Belle; original).”**
Criterion 1 exact phrase: "50g Public-Note Blend (inspired by La Vie Est Belle; original)."
- **Criterion 2:** “Works the public notes it claims: blackcurrant and pear up top, iris, jasmine and orange blossom at the heart, praline, vanilla, patchouli and tonka bean at the base.” Exact satisfying phrase in the final entry: **“Top: blackcurrant fragrance oil 0.7g; pear oil 1.0g. Heart: iris oil 0.5g; jasmine oil 0.8g; orange blossom oil 0.8g. Base: praline accord 0.8g; vanilla oil 1.0g; patchouli oil 0.9g; tonka bean oil 1.0g.”**
Criterion 2 exact phrase: "Top: blackcurrant fragrance oil 0.7g; pear oil 1.0g."
