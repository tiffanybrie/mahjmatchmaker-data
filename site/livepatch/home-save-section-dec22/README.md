# Home page "Save on Mahjong Tiles, Mats & Racks" section (Tiffany Dec 22 2026 1:00am)
Her words: the photo behind it makes it "hard to read", "looks really long on mobile".
Measured live Dec 22 (390 wide): section id 69b1d01489d0f8016ee3d5a9, background photo with a light overlay at 0.35; navy text on
a busy pink/teal mat photo. FIX (tested at 390 and 1280): overlay to 0.86 so the text reads and the photo stays as a soft texture.
  section[data-section-id="69b1d01489d0f8016ee3d5a9"] .section-background-overlay{opacity:.86!important}
APPLY (needs her Chrome): Squarespace > edit Home > that section > Background > Overlay opacity 86 (the setting itself, no code);
if the slider cannot be driven, paste the CSS line into Custom CSS. Then screenshot 390 / 1280.
Length: bottom of home on a phone = Save section 425px + "Looking for the perfect mat" 332px + footer 281px.
