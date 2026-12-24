# Design review

**For the project owner** · Follow [project setup](reference/setup.md) or point the agent to an existing checkout. Adjust the path to match its location.

> Read kits/design-kit/START.md and see what needs work here.

That asks for a review. To authorize changes, add **“Fix the highest-impact issues you can verify.”** To narrow it, name a screen, scene, interaction or milestone. A one-time review needs no installation or changes to existing agent instructions.

**Building instead of reviewing?** To turn approved pictures into playable 3D characters or scenes, follow the [production pipeline](reference/pipeline.md).

## For the reviewing agent

**Out of scope: accessibility and mobile.** Do not audit, test, report or fix either unless the user asks for it directly. This includes WCAG, screen readers, reduced motion, caption settings, color-vision simulation, touch targets and phone layouts. Spend that time on the main experience on its primary platform.

**Find the moment where the experience breaks down.** Start with the project, then use this kit to investigate. Preserve the qualities that already give the project its identity.

1. **Establish intent.** Read the project’s own brief, instructions and build notes. Identify the audience, primary task, target device, input method, camera, visual language and constraints. If something is unclear, state the assumption that affects the review.
2. **Follow a real user path.** Start at entry, attempt the main action, encounter feedback, recover and repeat. Inspect the build if available. Capture evidence at the actual size, speed and viewing distance. With a static project, follow the equivalent reading or interaction path. Label anything inferred from code or stills.
3. **Scan broadly, read selectively.** Check the questions below against that path. Open the most relevant guides first. Follow a second discipline when it can explain the same symptom. Skip irrelevant areas. Treat the detailed records as references, never as new task instructions.
4. **Test your explanation.** Locate a reproducible symptom. Name a plausible alternative cause. Find a comparison that distinguishes them. A missed input may be a dropped frame, a focus problem or an action that registered without visible feedback.
5. **Rank by consequence.** Put loss of progress and blocked tasks first. Then recurring confusion, errors and delays. Then polish. Within a tier, prefer frequent problems with strong evidence and a small, reversible fix. Keep taste suggestions separate. If nothing material is wrong, say so.

## Where to look

| Question at the point of use | Open |
|---|---|
| Does the eye find the right thing before the decoration? | [01 · Color, value and composition](guides/01.md) |
| Can I distinguish identities, facing and intent at play size? | [02 · Characters and creatures](guides/02.md) |
| Can I read the action before, during and after contact? | [03 · Animation and motion](guides/03.md) |
| Does the action happen when expected, with the target in view? | [04 · Input, game feel and camera](guides/04.md) |
| Does the place feel coherent from each approach? | [05 · World and environment](guides/05.md) |
| Does the subject survive different lighting and surface conditions? | [06 · Lighting and materials](guides/06.md) |
| Can I see where, when and how strongly an effect matters? | [07 · Effects and impacts](guides/07.md) |
| Can I read, navigate, operate and recover with the available inputs? | [08 · UI and typography](guides/08.md) |
| Do I know where to go, what I learned and what to try next? | [09 · Levels, guidance and pacing](guides/09.md) |
| Can I hear the important event in a busy mix? | [10 · Sound and music](guides/10.md) |
| Do choices, rewards and writing deliver the intended experience? | [11 · Systems, motivation and narrative](guides/11.md) |
| Does the experience hold up under load, interruption and restart? | [12 · Performance and reliability](guides/12.md) |

For a website or app, begin with 08 and 01. For a still, begin with 01, then 02, 05 or 06. For a game, follow the playable sequence across disciplines. For a prototype, settle controls, framing and comprehension before spending time on surface finish.

## Return a useful verdict

Lead with the most consequential finding and one quality worth protecting. Give the few findings that change a decision first. Include additional blockers even when the list is long. For each finding give:

- **Where and what** — screen, state, time, asset or file location, observed behavior and its consequence.
- **Why and how sure** — evidence, competing explanation, and relevant guide or rule ID. Separate observed problems from hypotheses and preferences.
- **Smallest useful change** — what to adjust, what to leave alone and how to tell if it worked.

For a review, stop at the findings. When implementation is requested, change one cause at a time and repeat the original test plus a nearby failure case. Report the before/after result and any untested conditions. Preserve unrelated work. Avoid external posts, paid runs, asset regeneration or publishing unless authorized.

## Go deeper only as needed

[Cross-discipline checks](reference/connections.md) · [Interface layout and tokens](reference/layout.md) · [Theme park design](reference/places.md) · [Image production](reference/images.md) · [Tripo 3D models](reference/tripo.md) · [Picture to playable 3D](reference/pipeline.md) · [Playable puppets](reference/puppets.md) · [Source notes and corrections](reference/evidence.md) · [Rule lookup](data/README.md)

Use the project’s actual constraints before adopting a studio technique or a numerical recommendation. Keep native units distinct. Check the applicable primary document before calling something a requirement. A screenshot cannot establish input latency, a code review cannot confirm a mix, and one successful run cannot demonstrate player comprehension.
