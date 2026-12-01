# Tile backs review: Tiffany's notes, Nov 30 2026 (6:22-6:49pm)
Source: review page claude.ai/artifact/PW8ukJNHs2U3XhwaejpUKq (db collection `verdicts`, 113 taps). She got through Amahj to Bespoke, plus my flags; she stopped there. Prompt her again Tue Dec 1 for the rest (Bespoke onward).

## What her notes say, grouped (each group = one mechanical fix)
1. **Brand back designs missing.** Walls show a plain colour where the real back has the brand's design.
   - Amahj: logo design on every back (Original Stamped: white with a light orange logo).
   - Bespoke: the signature star design on every back.
   - Anders Ruff: Brownstone Bloom (violet butterfly), Eau de Mahj, House of Hydrangea, Mahj in Bloom, Dear Santa (Christmas design), Green Light Gatsby (gold emblem, and the colour is wrong).
   - Averill: Christmas Gift Edition (pearlescent with a design); Monet's Garden Pearl (light pink pearl).
   - Fix: one back-design overlay per brand, cut from a real back photo, laid over each set's colour (sprite), plus a per-set colour fix.
2. **Glassy finish missing.** All Bam! Let's Mahjong sets: Garden Party x5, Grandmillennial x3, Holly Jolly x3, Nantucket x2, Palm Royale x3, Mint & Roses, Hocus Pocus. The colours are right; they need gloss and light reflection like Bam Bird Classic. Lavender Bloom is actually a glassy spring green.
   - Fix: a gloss flag in the wall renderer (specular streak), on by brand.
3. **Every back identical; should vary.** Tortoise (Bam Bird Classic + EMW), Beaumont, Talulah, 90s Pool Party, Merry Merry, Eloise (also too dark and too blurry).
   - Fix: the wall picks a different real back per tile (several sprites or a wider random window), not one repeated patch.
4. **Crops off.** Tigre de Tartán House Hearts (hearts not centred, background in the corners), House Tigers (crop completely off), House Clovers (wrong green, not centred), Boots & Bubbles Pink Swirl.
5. **Wrong colour or texture.** Mahj Pit Original Confetti S/L (should be blue). The Chalet Frosty Lilac (white + star). The Chalet Frosty Pearl White (frosty pearl, grey star). Pop Diva / Springtime Safari Bright White (bright white). Springtime Safari Sky Blue (too deep). Wild Pink Pearl (pearl marble). Grateful Dead Sunshine (too grey, not pearly). Gray Malin Ocean Blue + Icy Blue (colour off). Amahj On the Water (sky blue, not periwinkle). Amahj Pink Coastal (baby pink, not grey). Amahj Round Top (white, not grey).
6. **Pearlescent:** better, but still low resolution.
7. **Emerald:** it is OMM Emerald (not malachite); could be better.
- OK as is: Bam Bird Classic x3, Deco x3, EMW Emerald/Periwinkle, MCM x2, Origami, Boots & Bubbles Blue; YMI God of Fortune, Harbor Mint/Tide, Huntington, Indigo Bay, Koi, Panda, Pattaya, Peony, Pepper, Rosehill, Toucan; Anders Ruff Bams & Bubbly; Averill Charleston Garden No. 8 (both), Monet's Garden; Bam! Art Deco.

## Tiffany Dec 1 11:16am (through Miss Mahjong + Oh My Mahjong notes in progress) — STANDING RULES
- Every back is CUT from a real photo of that set's back (brand listing photos: curl /products/<handle>.json, look at ALL images), never a measured flat colour. Papaya Spritz (minus the black dot upper-left) and My Fair Style Your Life are the bar: real texture, reflection, dimension.
- Pattern / logo / insignia backs: the real cut is made AT ONBOARDING, same run the set comes into FYM. Table view is the lead view: a set left out of Table view is a failure, never a parking spot. Gray-out only if the back truly can't be found after the brand research below, and then Tiffany is asked the same day (with what was checked). No odd crops, no kaleidoscope/diamond tiling of a texture: cut the real back, recreate only where no clean image exists.
- Blank tiles are FACES (blank face), never the back. A back source must show the back side.
- Variation: if real backs vary (tortoise, marble, pearl), use several cuts, one per tile.
- Gloss/glassiness: comes from the real photo cut, not a painted streak where a photo exists.
- Tile SHAPE: per-brand proportions measured from photos (OMM is shorter/wider than our current shape). Default shape: shorter and wider than now.
- Claude does the full first pass for every set BEFORE her review; she checks, she does not research.

## Tiffany Dec 1 11:25am (approach)
- Work BY BRAND first: each brand follows a pattern (solid back same colour as faces / logo-insignia back / printed image under clear acrylic / cut marble-pearl sheet). Learn the brand once, then each set mostly follows; if one set's back is unclear, piece it together from the brand's other sets.
- Variation: OMM printed-image backs repeat the SAME image on every tile (Heritage etc.) up to Talulah; OMM Beaumont + Oasis (and possibly newer) vary. Cut-sheet backs (marble, pearl, tortoise acrylic) vary per tile. Miss Mahjong backs vary.
- Finish matters: glassy / light reflection vs matte comes from the real photo.
- TILE SIZE + SHAPE: once PER BRAND from a listing's specs (height x width x depth); never per set. Large-format: Sunday, Miss Mahjong; shorter: OMM, Bam Bird Boutique.
- Usage: don't look up what common sense derives from the brand pattern; look at sets only for their backs.
- Show her the best Claude can do; she checks.
