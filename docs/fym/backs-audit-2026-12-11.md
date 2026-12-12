# Table view backs audit, Dec 11 2026 (read-only, live 1.25.21 data)

Source: D.tv.backs of the live 1.25.21 build (386 visible tile sets + 2 with no backs entry; hidden sets excluded). Method: a set counts as REAL when its walls draw from a patch image of 100 px or more on both sides (the Nov 20 patch sheets are 260-300 x 400), a lazily loaded patch (placeholder in the index, real image in the chunk files) or a sprite; FLAT = a single colour (gradient) and nothing else; TINY = one small crop under 100 px on a side (the 'one tiny back crop' of the Nov 30 audit). Lazily loaded patches (43) were counted as real without opening each chunk.

## Totals
- Visible tile sets checked: 388
- Real back patch or sprite: 87 (43 lazy-loaded, 17 inline, 27 sprite)
- FLAT colour: 281
- ONE TINY crop: 18
- No backs entry at all: 2
- Walls NOT from a real back patch: 301 of 388

Note: 25 of the flat sets are the Mah Jongg Maven sets; build 1.25.22 (staged, not live) replaces those with real cuts, so 1.25.22 would leave 276.

## By brand (sets with flat / tiny / no walls texture, of the brand's visible sets)
| Brand | not real | of | flat | tiny | none |
|---|---|---|---|---|---|
| Bespoke Mahjong | 30 | 31 | 23 | 7 | 0 |
| Sweet Jojo Mahjong | 27 | 30 | 27 | 0 | 0 |
| Oh My Mahjong | 26 | 38 | 26 | 0 | 0 |
| Mah Jongg Maven | 25 | 25 | 25 | 0 | 0 |
| Bam! Let's Mahjong | 18 | 18 | 18 | 0 | 0 |
| My Fair Mahjong | 16 | 20 | 16 | 0 | 0 |
| Yellow Mountain Imports | 15 | 40 | 15 | 0 | 0 |
| Let's Mahj On | 13 | 14 | 13 | 0 | 0 |
| Virora Mahjong | 13 | 17 | 13 | 0 | 0 |
| Royal Mahjong Society | 12 | 12 | 12 | 0 | 0 |
| Amahj | 11 | 11 | 11 | 0 | 0 |
| Hip Hip Mahjong | 9 | 10 | 8 | 1 | 0 |
| Peace Love Mahjong | 8 | 9 | 8 | 0 | 0 |
| Mahj Mood | 7 | 9 | 5 | 2 | 0 |
| Middle & Main Mahjong | 7 | 7 | 7 | 0 | 0 |
| Anders Ruff | 6 | 8 | 6 | 0 | 0 |
| Bird & Bamboo | 6 | 6 | 4 | 0 | 2 |
| Sunday Mahjong | 6 | 6 | 6 | 0 | 0 |
| Maison Mahj | 6 | 6 | 6 | 0 | 0 |
| Mahj Squad | 5 | 5 | 5 | 0 | 0 |
| Tala Mahj | 5 | 5 | 4 | 1 | 0 |
| Averill Mahjong | 5 | 5 | 5 | 0 | 0 |
| Miss Mahjong | 4 | 7 | 2 | 2 | 0 |
| Mac + Miller Mahjong | 4 | 6 | 2 | 2 | 0 |
| Noli June | 4 | 4 | 4 | 0 | 0 |
| Charleston Mahjong Club | 3 | 6 | 3 | 0 | 0 |
| Bam Bird Boutique | 3 | 16 | 0 | 3 | 0 |
| Mahj Pit | 3 | 6 | 3 | 0 | 0 |
| Mahjong Co. | 1 | 1 | 1 | 0 | 0 |
| YOLO Mahjong | 1 | 1 | 1 | 0 | 0 |
| Brewtifully | 1 | 1 | 1 | 0 | 0 |
| Lemondrop Mahjong Co. | 1 | 1 | 1 | 0 | 0 |

## Every set (brand: set, kind)

**Bespoke Mahjong** (30): Brooks Brothers Oxford White [flat]; Corey Paige Color Crush (Bright White) [flat]; Corey Paige Color Crush (Pearl Crush) [tiny-patch 90x30]; Garden Glow (Matcha Pearl) [tiny-patch 100x42]; Garden Glow (Sunshine Glow) [tiny-patch 96x42]; Grateful Dead (Stealie Blue Tie Dye Pearl) [tiny-patch 96x47]; Grateful Dead (Sunshine Daydream Tie Dye Pearl) [tiny-patch 93x36]; Gray Malin Beach Club (Cabana Blue) [flat]; Gray Malin Beach Club (Ocean Blue) [flat]; Gray Malin Beach Club XL Mega (Cabana Blue) [flat]; Gray Malin Getaway Dogs (Beverly Hills Pink) [flat]; Gray Malin Getaway Dogs (Bright White) [flat]; Gray Malin Getaway Dogs (Icy Blue) [flat]; It's a Vibe (Glitter Glow Green) [flat]; Lucky Charms (Marshmallow Pink) [flat]; Pop Diva (Bright White) [flat]; Pop Diva (Cotton Candy Pearl) [flat]; Springtime Safari (Petal Pink) [flat]; Springtime Safari (Sky Blue) [flat]; Springtime Safari (Wild Pink Pearl) [flat]; Springtime Safari (Wild Pink) [flat]; The Chalet (Frosty Lilac) [flat]; The Chalet (Frosty Pearl White) [tiny-patch 45x23]; XL Mega Pop Divas (Baddie Black) [flat]; XL Mega Pop Divas (Hottie Pink) [flat]; XL Mega Pop Divas (Petal Pink) [flat]; XL Mega Springtime Safari (Bright White) [flat]; XL Mega Springtime Safari (Petal Pink) [flat]; Year of the Horse (Pearl Cream) [tiny-patch 96x36]; Year of the Horse (Saddle Pink) [flat]

**Sweet Jojo Mahjong** (27): Blue Abstract (Melamine) [flat]; Blue Art Deco [flat]; Blue Coastal Paradise [flat]; Blue Italian Summer [flat]; Blue Monkey (Melamine) [flat]; Blue Seaside (Melamine) [flat]; Blue Tiger [flat]; Green Classic [flat]; Green Hat [flat]; Holiday Red Christmas [flat]; MJTI Community Blue [flat]; MJTI Community Pink [flat]; Mint Green Jester [flat]; Mint Green Royal Palm [flat]; Navy Blue Folk [flat]; Orange Folk [flat]; Pink Mask [flat]; Pink Pagoda [flat]; Pink Shabby Chic [flat]; Pink Western [flat]; Purple Classic [flat]; Purple Secret Garden [flat]; Red Vintage Antique [flat]; Sage Green Vintage Paradise [flat]; Sage Green Woodland [flat]; Sky Blue Coastal Paradise [flat]; Yellow Italian Summer [flat]

**Oh My Mahjong** (26): Amara [flat]; Birdie [flat]; Dandy [flat]; Drake [flat]; Gatsby [flat]; Gemma [flat]; Glitterville [flat]; Jasmine [flat]; La Fete [flat]; Lagoon [flat]; Limoncello [flat]; Lola [flat]; Luminaire [flat]; Moonlight [flat]; Nantucket [flat]; Osler [flat]; Pippa [flat]; Sadie Jane [flat]; Seabreeze [flat]; Sierra [flat]; Solara [flat]; Sorbet [flat]; Sunset [flat]; Taylor [flat]; Willow [flat]; Year of the Goat [flat]

**Mah Jongg Maven** (25): Black [flat]; Black with Pink Ink [flat]; Blue Gray [flat]; Bubble Gum Pink [flat]; Burgundy Classic [flat]; Butter Yellow [flat]; Butterscotch Yellow [flat]; Dark Pink [flat]; Dark Pink Magenta Sparkle [flat]; Deep Sky Blue [flat]; Emerald Jade Green [flat]; Green [flat]; Green Classic [flat]; Lavender [flat]; Light Blue [flat]; Light Blue Sparkle [flat]; Light Pink [flat]; Mauve [flat]; Mediterranean Blue Sparkle [flat]; Mint Green Sparkle [flat]; Red [flat]; Royal Blue [flat]; Tangerine Orange [flat]; Teal Blue [flat]; Turquoise [flat]

**Bam! Let's Mahjong** (18): Art Deco [flat]; Garden Party Lavender Bloom [flat]; Garden Party Petal Pink [flat]; Garden Party Sea-Glass Green [flat]; Garden Party Sky Blue [flat]; Grandmillennial Blue [flat]; Grandmillennial Green [flat]; Grandmillennial Pink [flat]; Hocus Pocus Halloween [flat]; Holly Jolly (Grinch Green) [flat]; Holly Jolly (Rudolph Red) [flat]; Holly Jolly (Sugarplum Pink) [flat]; Mint and Roses [flat]; The Nantucket Coastal Blue [flat]; The Nantucket Seaside Blue [flat]; The Palm Royale Lemon Drop [flat]; The Palm Royale Strawberry Sangria [flat]; The Palm Royale Tangerine Twist [flat]

**My Fair Mahjong** (16): Anywhere Series [flat]; Crystal Confetti [flat]; Florida Series [flat]; Legacy Wave Series (Lavender Haze) [flat]; Motor City Series [flat]; NYC Series [flat]; Southeast Series [flat]; The California Series [flat]; The Hawaii Series [flat]; The Lumera Series [flat]; The New England Series [flat]; The Park Series [flat]; The Play Series [flat]; The Scandinavian Folk Art Series [flat]; The Southwest Series [flat]; The Texas Series [flat]

**Yellow Mountain Imports** (15): Celestial Harmony [flat]; Classic Luxe [flat]; Classic Royale II [flat]; Easy Reader [flat]; Harbor Snow [flat]; Heather [flat]; Indigo Tides [flat]; Ivory Stripes [flat]; Jade Horizon [flat]; Mojave [flat]; Peony Blush [flat]; Sakura Pink [flat]; Seabreeze [flat]; The Classic [flat]; Verdant Spring [flat]

**Let's Mahj On** (13): Let's Be Iconic! Brilliant Pink [flat]; Let's Be Iconic! Jeweled Green [flat]; Let's Be Iconic! Jeweled Purple [flat]; Let's Be Merry! [flat]; Let's Cocktail Party! [flat]; Let's Game. Set. Mahj! [flat]; Let's Garden Party! [flat]; Let's Get Nautical! [flat]; Let's Get Tropical! [flat]; Let's Get Wild! [flat]; Let's Golf! in Celedon Mist [flat]; Let's Golf! in Magnolia Blush [flat]; Let's Wander! [flat]

**Virora Mahjong** (13): Améthisse [flat]; Aveline [flat]; Florielle [flat]; Floréa [flat]; Iriselle [flat]; Lilacée [flat]; Marivelle [flat]; Petalée [flat]; Pomélia [flat]; Rosanelle [flat]; Sylvaria [flat]; Viozelle [flat]; Élanisse [flat]

**Royal Mahjong Society** (12): Heirloom Collection Cottage [flat]; Heirloom Collection Crown Jewels [flat]; Heirloom Collection Girly [flat]; Heirloom Collection Island [flat]; Heirloom Collection Mahj Royale [flat]; Heirloom Collection Newport [flat]; Heirloom Collection Shore [flat]; Studio Series Cottage [flat]; Studio Series Crown Jewels [flat]; Studio Series Girly [flat]; Studio Series Island [flat]; Studio Series Newport [flat]

**Amahj** (11): Foundation Beginner [flat]; Garden Stamped [flat]; Light Blue Signature [flat]; Lilac Signature [flat]; Navy Signature [flat]; On the Water Signature [flat]; Original Stamped [flat]; Pink Coastal Signature [flat]; Round Top Stamped [flat]; Teal Coastal Signature [flat]; White Signature [flat]

**Hip Hip Mahjong** (9): Birthday [flat]; Celebration [flat]; Hoppy EAST-Hare [flat]; I ❤️ Mahj [flat]; Mahj-O-Ween [flat]; Rackin' Rudolph [flat]; So Bam Grateful [flat]; The House [tiny-patch 62x56]; Too Savvy for School [flat]

**Peace Love Mahjong** (8): Merry Nutcracker [flat]; Mod Chartreuse [flat]; Mod French Blue [flat]; OG Desert Dreams [flat]; OG Pretty in Pink [flat]; OG Totally Teal [flat]; OG Vibrant Vibes [flat]; Taylor's Tiles [flat]

**Mahj Mood** (7): Ballerina Pink [flat]; Imperfect Serenity Mood [flat]; Lake Day [flat]; Mauve-Blush [flat]; Radiant Mood Collection White Pearl [tiny-patch 46x36]; The Bow and Bloom Collection [flat]; The Eloise Collection [tiny-patch 60x61]

**Middle & Main Mahjong** (7): Barrier Island [flat]; Charleston [flat]; Clearwater Dockside [flat]; Palmetto [flat]; Peach & Pine [flat]; Summit to Sea [flat]; Sunshine [flat]

**Anders Ruff** (6): Bams & Bubbly [flat]; Brownstone Bloom [flat]; Dear Santa [flat]; Eau De Mahj [flat]; House of Hydrangea [flat]; Mahj in Bloom [flat]

**Bird & Bamboo** (6): The Allure [flat]; The Belle [NO ENTRY]; The Boho Chic [NO ENTRY]; The Empress [flat]; The Iconic [flat]; The Madeira [flat]

**Sunday Mahjong** (6): December 1994 [flat]; Hummingbird [flat]; Nature Walk [flat]; Plum Panda [flat]; Sunday [flat]; Sunday Blues [flat]

**Maison Mahj** (6): Après Mahj [flat]; Empire State of Mahj [flat]; House Line No. 1 [flat]; Keep Calm and Mahj On [flat]; La Vie en Mahj [flat]; The Baja Mahj [flat]

**Mahj Squad** (5): Blue Chinoiserie [flat]; Just Peachy [flat]; Nutcracker Ballet [flat]; Palm Springs [flat]; Parisian [flat]

**Tala Mahj** (5): Tradewind (Aqua) [flat]; Tradewind (Emerald Jade) [flat]; Tradewind (Petal) [flat]; Tradewind (Sage Jade) [flat]; Tradewind (Tortoise) [tiny-patch 23x22]

**Averill Mahjong** (5): Charleston Garden No. 8 [flat]; Charleston Garden No. 8 Four-Layer Edition [flat]; Christmas Gift Edition [flat]; Monet's Garden [flat]; Monet's Garden Pearl Edition [flat]

**Miss Mahjong** (4): Miss Catrina [tiny-patch 140x90]; Miss Cowgirl [flat]; Miss Darling (Lilac) [flat]; Miss Darling Cameo Blue [tiny-patch 126x80]

**Mac + Miller Mahjong** (4): Fire + Fortune (Ember) [tiny-patch 96x48]; Fire + Fortune (Verdant) [tiny-patch 121x67]; Golden Heirloom [flat]; Sweet Dreams Collection [flat]

**Noli June** (4): Best In Show (Pink) [flat]; Chinoiserie Breezy Blue [flat]; Chinoiserie Polished Pink [flat]; Holiday Soirée [flat]

**Charleston Mahjong Club** (3): Après Ski Club [flat]; Cocktail Club 2.0 Edition [flat]; Yacht Club Edition [flat]

**Bam Bird Boutique** (3): Boots & Bubbles (Blue Swirl) [tiny-patch 92x128]; Boots & Bubbles (Pink Swirl) [tiny-patch 94x128]; Origami (Timber) [tiny-patch 91x133]

**Mahj Pit** (3): Commuter Skinny (Midnights) [flat]; The Martha [flat]; The Raven (Large) [flat]

**Mahjong Co.** (1): Kaleidoscope [flat]

**YOLO Mahjong** (1): Journey to the West [flat]

**Brewtifully** (1): Swirl (Green and Pink) [flat]

**Lemondrop Mahjong Co.** (1): Ooh La La! [flat]

## Against the OVERDUE backs lists
**'FYM TABLE VIEW BACKS AUDIT' (since Nov 30, '27 more sets draw their walls from ONE tiny back crop').** Shipped in 1.24.0-1.24.7: Talulah, Heritage, Heritage 2.0, Malachite, Jade, Smith, Glow Wild, Coquette, Palm Royale, Emerald, CMC Hunt Club + Country Club (patch sheets of 4 real backs). That is 10 patterned sets plus the two CMC sets. NOT fixed on the live data: Tala Mahj Tradewind Tortoise (still a 23 x 22 crop), Mac + Miller Fire + Fortune (Ember) (96 x 48), Mahj Mood Eloise (60 x 61) and White Pearl (46 x 36), Hip Hip The House (62 x 56), Bespoke pearl sets (Frosty Pearl White 45 x 23, Pearl Cream, Matcha Pearl, Pearl Crush, Sunshine Daydream, Stealie Blue: all tiny; Pop Diva Cotton Candy Pearl and Wild Pink Pearl: flat), Averill Monet's Garden Pearl Edition (flat). Not checked pixel by pixel: Let Freedom Ring, Grateful Dead Rose Pink Tie Dye Pearl and OMM Jardin Debutante load a lazy patch (counted as real). Mahjong Studios sets are no longer in the app (Mahjong Studios mats were removed Oct 20).
**'TILE BACKS ROUND 2 BUILD' (since Dec 1, 'first pass for EVERY set: real back cuts, per-brand shape, blanks never backs').** No release in docs/FYM-VERSIONS.md ever shipped it (1.24.7 to 1.25.21 are new partners, fast-load, racks, twins, Maven). The brands named in the Nov 30 / Dec 1 notes as needing real backs are still flat: Amahj 11 of 11 flat, Anders Ruff 6 of 6, Averill 5 of 5, Bam! Let's Mahjong 18 of 18 (glass finish), Bespoke 30 of 30 except 1 lazy patch, Mahj Pit 3 of 3, and every other brand in the table above. The new brands added after Dec 1 (Sweet Jojo 27 flat after 3 Pearl sets, Maven 25, Virora, Noli June, Maison Mahj, Mahj Squad, Let's Mahj On, Royal Mahjong Society) were onboarded with measured flat colours, not real cuts, which is the same miss the Maven set had: the Dec 1 rule (real cut at onboarding, same run) was not applied to any brand added since, and the one exception (Sweet Jojo Pearl x3, Dec 5; Something Blue, Lemondrop, Bird Bam, Heritage, Sweet Carolina on Dec 2) shows it was possible.

## Honest answer to 'is everything else fixed'
No. The earlier backs work was started (about 10 of the 27 sets, 1.24.0-1.24.7) and never finished; Round 2 was never built. 301 of 388 visible sets still draw flat or one-tiny-crop walls. Maven was not a one-off miss; it was the usual outcome for every brand onboarded after Dec 2.
