# System failures Dec 6 2026

## GoAffPro signed out, reported to Tiffany as "an error" (her 10:29am: "WRONG - https://goaffpro.com/login")
- Miss: Main read goaffpro.com/affiliate three times, saw GoAffPro's "Application error: a client-side exception" page and called it an error. It was a SIGN-OUT: goaffpro.com/login shows the login form. The rule (sign-out = prompt her the same hour) did not fire because the page never said "sign in".
- Why: no check knew that GoAffPro's signed-out state looks like a crash at /affiliate.
- Fix: HQ vip item "GoAffPro is signed out" with the login link (10:30am). Reading rule for every money read: if goaffpro.com/affiliate shows "Application error" or a blank page, open goaffpro.com/login; a login form there = SIGNED OUT, raise the vip item, never "error".

## Homepage headline (her ask Dec 3, 70h) still open at Dec 6 11am
- What stopped it: the fix (non-breaking hyphen in the hero H1) is a Squarespace editor save on her homepage; the line is marked BLOCKED on her yes (asked in chat + hq/now ten Dec 6 10:45am) and no yes has come. This run had no Chrome and did not touch it.
