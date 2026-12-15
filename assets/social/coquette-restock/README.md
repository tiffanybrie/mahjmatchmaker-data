# Coquette (LoveShackFancy x Oh My Mahjong) restock set, built Tue Dec 15 2026 (Main)
Restock: Wed Dec 16 10am CT. Tiffany Dec 14 5:52-5:55pm: a reel (reach), goes under the Coquette tile pile in Rainbow Row; NOT the ep13 dating reel.
- coquette-restock-reel.mp4 (28.6 s, 1080x1920, 30fps, one encode): hook on OMM's tile photo -> album cover -> flip of 8 real album match cards whose mat is current on ohmymahjong.com (Fleur, Chantilly, Jade, Anastasia, Luna, Isla, Capri, Birdie Green; checked Dec 15 8am) -> Find Your Mat-ch live capture with Coquette, brand filter Oh My Mahjong, real swipes -> approved end card (set_endcard.py "Coquette"). Builder: scripts/social/coquette_restock/reel.py.
- coquette-restock-reel-cover.jpg: her existing Coquette cover card (assets/covers/albums/uniform-v3/coquette.jpg: corner frame, FIND YOUR MATCH tagline; Tiffany Dec 15 11:53am: the 00-coquette cover with bows and the old tagline is WRONG, never use it) at 9:16, real tile photo full-bleed (reel_cover_check PASS).
- coquette-middle-top8.jpg: middle card, "My top 8 mat matches" in album order (albumgrid/build.py, off-white ground).
- caption.txt, song.txt.
NOT built: a dating-profile carousel (Coquette has no approved profile-card text; that text needs her approval first).
layout_lint not run on the reel (no line-box json from this builder): text starts y>=190, link lane y1620-1740 clear in the built scenes.
