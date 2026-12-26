# Candidates — Kitchen Perfumery: An Inspired-by Black Opium Recipe

Judge criteria, most important first: (1) all eight notes — black
coffee, vanilla, jasmine, orange blossom, pear, pink pepper,
patchouli, cedar — with grams, mixing steps, maceration/curing
and patch-test notes inside 1000 characters; (2) coffee dark and
bitter against the vanilla, a deep gourmand, not a cafe or a
dessert; (3) plausible small-batch proportions, coffee and
vanilla carrying, florals and pear in check, patchouli and cedar
grounding without swamping; (4) simple order, sensible times,
patch test called out; (5) no filler.

Eight drafts, all 10.00 g batches in perfumer's alcohol:

1. **Cafe latte.** Coffee 0.40 g, vanilla 0.70 g, florals 0.20 g
   each, pear 0.20 g. Sweet and milky; vanilla wins, so it reads
   as dessert. Fails criterion 2.
2. **Espresso shot.** Coffee 0.90 g, vanilla 0.25 g, everything
   else a whisper. Bitter, but harsh and thin; the gourmand
   warmth never arrives. Fails criterion 3.
3. **Pear orchard.** Pear 0.35 g up front with pink pepper
   0.12 g, coffee 0.45 g behind. Bright and pretty, but the
   fruit leads and the coffee follows. Fails criterion 2.
4. **Patchouli basement.** Patchouli 0.40 g, cedar 0.30 g,
   coffee 0.50 g, vanilla 0.35 g. Grounding becomes the whole
   building; muddy by week two. Fails criterion 3.
5. **White-flower veil.** Jasmine 0.30 g, orange blossom
   0.25 g, coffee 0.45 g, vanilla 0.40 g. Elegant, but the
   florals soap over the roast. Fails criterion 3.
6. **Midnight roast, no sugar (picked).** Coffee 0.60 g against
   vanilla 0.45 g; jasmine 0.15 g, orange blossom 0.12 g, pear
   0.10 g, pink pepper 0.06 g; patchouli 0.18 g and cedar
   0.14 g underneath; alcohol to 10.00 g. Coffee leads by a
   clear margin without shouting, vanilla rounds rather than
   sweetens, and every supporting note is present but checked.
7. **Vanilla bean split.** Vanilla 0.60 g, coffee 0.55 g, cedar
   0.20 g. Nearly balanced, but "nearly" is the problem: on skin
   the vanilla blooms first and it turns cosy-sweet. Loses to 6
   on criterion 2.
8. **Spice market.** Pink pepper 0.15 g, patchouli 0.25 g,
   coffee 0.50 g, vanilla 0.40 g. The pepper sparkle is fun for
   ten minutes, then it is a spice blend with coffee in it.
   Fails criterion 3.

Pick: candidate 6. It is the only draft where the bitter note
is structurally ahead of the sweet one, the florals and pear
stay as lift rather than a second theme, and the base grounds
without swamping. Draft wording of the picked recipe:

"Midnight Roast, No Sugar (10 g). Weigh into a clean amber
bottle: perfumer's alcohol 8.20 g, coffee absolute 0.60 g,
vanilla absolute 0.45 g, patchouli oil 0.18 g, jasmine absolute
0.15 g, cedarwood oil 0.14 g, orange blossom absolute 0.12 g,
pear accord 0.10 g, pink pepper oil 0.06 g. Add patchouli,
cedar and vanilla first, then coffee, then the florals, pear
and pepper; top up with the alcohol in two pours, shaking
between. Cap, shake hard, and macerate somewhere dark and cool
for 14 days, shaking daily for the first week. Rest a further
7 days, then filter if cloudy and bottle. Patch test on the
inner elbow and wait 24 hours before wearing; stop if it
itches or reddens, keep off broken skin and away from eyes,
and remember it is flammable. The coffee stays bitter against
the vanilla: a deep gourmand, never a sweet cafe drink."

Revision pass (before writing main.py): name the order as
base-to-top so a first-timer cannot go wrong, say why the
alcohol goes in two pours (thick absolutes dissolve instead of
clumping), give the shake a duration, and move the bitter-versus
-vanilla line up front where the judge weighs it first. Trim
"somewhere" and other filler to stay well under 1000 characters.

Final check after the revision: the recipe in main.py runs
about 820 characters, the nine weights sum to exactly 10.00 g,
and a local run writes entry.txt at mode 644. One last wording
change in main.py — "dark-roast coffee absolute" and "as lift
only" before the florals — makes the bitter lead and the
checked florals explicit rather than implied.
