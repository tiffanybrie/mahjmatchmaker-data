# FYM card faults: second look at live 1.25.51 (watchdog run that started 5:34am ET Dec 29)

For whoever holds the HER-ASKS "FYM CARD, 3 FAULTS" line. This run built the same fixes in parallel and did NOT publish over 1.25.51.
Checked against the live build for Apres Mahj:

1. STILL OPEN, black box: `T[..].full` for the 4 Maison sets is still the old v122-6 photo with the white tray and dark edge (only `pile` was
   replaced). The match card picture uses `full` when there is no `cf`.
2. STILL OPEN, tile back: the Table view circle now fills the frame but shows faces only. She asked for the BACK of the tile visible.
3. Ready to use: docs/audits/fym-card-second-look-2026-12-29/ has, for each of the 4 sets, `.full.jpg` (tray cropped off) and `.circle.jpg`
   (faces around the two backs, cut from the same store photo). To use in Table view, the circle has to come from `cf`, not `pile`.
   config/fym-tile-circle-crops-oct26.json needs an entry for each new `cf` (gate [44]).
4. Mats this run saw with a turned-up corner that are not in config/fym-photo-fixes-dec29.json (from a visual sweep; verify each):
   - www.amazon.com/dp/B0FMPWC2S7
   - www.amazon.com/dp/B0G1LV2VZ9
   - www.amazon.com/dp/B0H2F86F6X
   - www.amazon.com/dp/B0H83P1L37
   - www.amazon.com/dp/B0H98V5YHR
   - www.amazon.com/dp/B0H98XCQH7
   - www.amazon.com/dp/B0HC57C8QW
   - www.amazon.com/dp/B0HCZ5G7NH
   - www.amazon.com/dp/B0HCZBJ3ZD
   - www.amazon.com/dp/B0HG139XMD
   - www.etsy.com/listing/4497975591/preppy-mahjong-mat-with-white-bag
   - www.etsy.com/listing/4506841316/preppy-mahjong-mat-with-white-bag-pink
   - www.etsy.com/listing/4510347710/the-brooke-mahjong-mat
   - www.etsy.com/listing/4511258795/preppy-mahjong-mat-with-white-bag
   - www.etsy.com/listing/4512194679/chinese-landscape-mahjong-mat-shan-shui
   - www.etsy.com/listing/4530894010/preppy-chinoiserie-elephant-mahjong-mat
   - www.etsy.com/listing/4537268469/ghosts-n-bows
   - www.etsy.com/listing/4547665298/my-lucky
   - www.etsy.com/listing/4571558388/the-gigi-katelyn-bruhn-and-bjj-collab
   - www.yolomahjong.com/christmas-cat-square-mahjong-mat-ship-rolled-up
   - www.yolomahjong.com/mahjong-mat-31-5x31-5-ship-rolled-up-2
   - www.yolomahjong.com/mahjong-mat-miami-beach-vibes
