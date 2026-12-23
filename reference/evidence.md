# Source notes and corrections

The starting point is the supplied Game Design Knowledge Library, including its twelve discipline chapters, rule records and source catalog. The interface and theme park references come from the companion guides. The image workflow reflects production preferences. The cross-discipline tests and short guides are editorial synthesis.

The 325 records retain the original IDs, applicability, diagnostic questions, adjustments, verification, exceptions, tradeoffs and source trails. Selected entries have scope corrections. Access labels and confidence describe the original research, not new verification. The 503 catalog entries include partial and inaccessible works. Distinct references may cover the same work. Research leads and named books are not evidence until the relevant material has been inspected.

Use the short guides first. An engine recipe applies to that rendering path and version. A published default can still be optional. For a compliance or safety judgment check the original current criteria, all exceptions and a suitable test. The kit cannot certify a build. The deeper records flag partial evidence, platform claims, external analogies and individual production choices.

## What to check before automating edits

- All source IDs cited by the 325 rules resolve in the 503-entry catalog. A working lookup confirms a catalog entry exists. It says little about how much of that source was read.
- The library rates 318 rules high and 7 medium. Five high-confidence rules cite only sources labeled partial. Review RULE-04-021, RULE-04-023, RULE-09-017, RULE-10-026 and RULE-12-022 at the claim level. A partial source can fully support a specific finding. Record the precise passage that does.
- The original RULE-08-016 groups a 44 CSS px web target with platform requirements. Keep 44 as a useful design default and distinguish [WCAG 2.2 AA, 2.5.8](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) at 24 × 24 CSS px or its applicable exceptions, including spacing, from [AAA, 2.5.5](https://www.w3.org/WAI/WCAG22/Understanding/target-size-enhanced.html) at 44 × 44 CSS px with its own exceptions. A refinement agent should identify the applicable level before reporting a violation.
- For proposed changes, request an observed symptom, a relevant rule and source passage, and a repeatable before-and-after check. Avoid making a change solely because a high-confidence rule matched a keyword.

## Public readings for reported gaps

These are additional routes to the subject. Preserve the original access history. The suggested tests are my application of the readings.

### R03-05 · Combat animation

Mariel Cartwright’s [Powerful and Effective Animation for 2D/3D Games](https://media.gdcvault.com/gdcchina14/presentations/833784_MarielCartwright_PowerfulAndEffective_EN.pdf#page=6), slides 6–11, is a related 45-slide GDC China presentation by the same animator. The original video remains a separate lead. The slides distinguish a player’s need for prompt movement from an enemy’s need to signal danger.

**Test.** Inspect the pose silhouettes at gameplay scale. For a player action measure time from input to visible movement. For an enemy action measure time from a recognizable cue to first damage. A single windup duration is unlikely to answer both questions.

### R07-07 · VFX color and composition

[VFX Apprentice’s written overview](https://www.vfxapprentice.com/blog/five-artistic-principles-gaming-vfx), sections 4 and 6, provides companion material for the two unavailable transcripts. It discusses variation within a color family and the use of composition to guide attention. The article is a partial substitute for the demonstrations.

[VFX Apprentice’s color lesson](https://www.vfxapprentice.com/blog/color-101-vfx-artists) also offers a color-matching exercise near the Unreal color picker discussion.

**Test.** Pause a busy encounter at the decision point. Compare the color frame with a grayscale copy. If the underlying hierarchy survives but effect identities blur, investigate palette differentiation. If the focal point disappears, inspect brightness and placement first.

### R10-12 · Sound and perceived motion

Michel Chion’s [Audio-Vision and Sound](https://www.sfu.ca/sonic-studio-webdav/AudioMedia/Readings/Alphabetical/Chion-Audio-Vision_and_Sound.pdf) is an accessible text by the author. Search for “synchresis” and “spatial magnetization.” Chion explains why simultaneous picture and sound can seem to share a cause. This does not establish access to the full book.

**Test.** Replay the same action muted, with its normal audio, and with the onset shifted. Check whether perceived impact follows the animation or the sound before revising the key poses.

## Animation and composition

**Game Anim.** Jonathan Cooper’s [Five Fundamentals of Video Game Animation](https://www.gameanim.com/2020/04/04/the-five-fundamentals-of-video-game-animation/) supplies the five categories missing from the preview, with an outline for each. Review feel (response and momentum), fluidity (transitions and settling), readability (silhouettes and balance at gameplay distance), context (repetition and placement) and elegance (economy and reuse). The page links to Dan Root’s videos. The outline was accessible, while the book’s detailed walk/run critique remains unresolved.

**Dream Worlds · R01-08.** In [Depth](https://one1more2time3.wordpress.com/2008/09/21/depth/), second paragraph, Hans Bacher explains how alternating light and dark masses, simplified foliage and a foreground grass overlay give a largely flat Bambi background depth. For a game, inspect whether the values leave a clear stage for movement before adding more geometry or parallax. His [Mulan composition and color studies](https://one1more2time3.wordpress.com/2011/09/05/roughs-1/) are another author-published visual reference. These posts do not reproduce the complete book.

## Theme park claims confirmed by Disney

- **PG05-14.** [Disneyland’s Big Thunder Mountain](https://disneyparksblog.com/dlr/look-closer-big-thunder-mountain-railroad-at-disneyland-park/), opening paragraph, confirms the Bryce Canyon reference. [Disney’s historical feature](https://disneyparksblog.com/dlr/today-in-disney-history-big-thunder-mountain-railroad-opening-date-at-disneyland-in-1979/) identifies Tony Baxter. Apply this reference to the California attraction specifically.
- **PG05-59.** [Keys to the Kingdom](https://disneyworld.disney.go.com/events-tours/magic-kingdom/keys-to-the-kingdom-tour/), Utilidor section, confirms that the Magic Kingdom guest level sits above service circulation. Separating service and visitor routes preserves sightlines.
- **PG05-61.** [Disneyland press fact sheet](https://disneyexperiences.com/disneyland-press/release/star-wars-galaxys-edge-fun-facts/), construction figures, confirms more than 200,000 square feet of rockwork at Galaxy’s Edge. The area figure alone does not establish how the reveal was designed.
