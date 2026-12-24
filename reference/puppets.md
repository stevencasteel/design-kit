# From a photographed puppet to a playable character

Start with one difficult moment. Can the character in the approved shot turn away, reach for something and come back under player control without changing identity? Test a rough moving model before commissioning the whole cast.

This covers one character. [The pipeline](pipeline.md) has the whole path, with the texture sheet, the comparison tools and working examples.

## Give the workshop a brief

Separate the jobs of the references. A blockout fixes proportion, part count and silhouette. A craft reference supplies surface treatment and photographic conditions. A previous character sheet fixes identity across variants. Record which reference wins if they disagree.

For each important part, specify what it is made of, how it is joined, where handling leaves a mark and what the light reveals. For example:

> Photograph a small hand-built courier puppet. The satchel is waxed canvas folded over a wire frame. Two uneven stitches pull the flap tight. The brass catch is polished where a thumb presses it. Keep the weave matte and the catch bright. Use a broad cool key above left and a narrow rim along the dark coat. Keep the entire figure sharp against plain gray.

Match the project's art direction. A new toy might have crisp mold lines and no wear. Choose evidence of manufacture that tells this character's story.

Ask for equal-scale front, three-quarter and rear views in one pose. Trace each limb to its tip, count repeated parts and track asymmetric marks on the character's own left or right. Record discrepancies beside the original in a same-stem .txt file with the view, observed fault and expected correction. Flag any approved exceptions so a later variant does not silently inherit the error.

## Build a model that can leave the picture

1. Mark the support point, joint centers, tips and prop contacts on the approved view. Record a scale conversion and camera. Use other views to estimate depth. Mark guesses where views conflict.
2. Build the silhouette and moving overlaps in geometry. Put pivots inside hinges. Save the picture pose and a neutral pose on one rig. Rotate the untextured model to check the back, joint gaps and clearance at full reach.
3. Give each surface a physical scale. Start with evenly lit base color. Align height and roughness to that same pattern. A raised stitch and its ridge must coincide. Derive normals from height where useful. Assign metalness by exposed material. Check color as sRGB and data maps as linear in a conventional PBR workflow.
4. Sweep one light over a tiled sample and a curved part. A highlight stuck in the color map survives when the light moves. A reversed dent suggests a normal convention or height polarity error. Check seams, then repeat with shipping textures and gameplay lighting. Preserve the largest readable cue when shrinking maps.

## Make the performance answer to play

| Layer | What it controls | How to catch a mistake |
|---|---|---|
| Simulation | Root, facing, action phase, hit events and targets | Freeze at the hit event and show the contact point |
| Rig | Segment lengths, bend direction, reach and attachments | Hold a grip in world space while the body moves. Check for sliding or a flipped elbow |
| Acting | Gaze, lids, jaw, hands and weight shift | Mute the layer. The action and its timing should still read |
| Secondary motion | Loose cloth, cords and antennae | Reverse direction, interrupt and respawn. Look for clipping, stretching and stale motion |

Pin contacts only for their intended duration. Define what yields when a target goes out of reach. Move the body, release the grip or choose a new foothold according to the action. Give bulky parts clearance and flexible parts a chance to settle. Reset motion history on a cut.

### How Silk's Weaver does it

- **The game stays in charge.** Its own flat joints are turned into 3D ones by the same code in the viewer and in the game, so a move tuned in one looks the same in the other: [body.js](https://github.com/TmTvrn/silk/blob/5305d79/assets/weaver-puppet/moves/body.js).
- **One list of wishes.** Each frame starts from a blank list: where the eyes look, pupils, lids, brows, jaw, hands, head, body. A move writes only what it wants. Every part then eases there at its own speed, quick for eyes and slow for mood. Heavy parts, the head and the body, overshoot a little and settle. A wish that is no longer made fades by itself, so interruptions need no special case: [acting.js](https://github.com/TmTvrn/silk/blob/5305d79/assets/weaver-puppet/moves/acting.js).
- **Faces as ingredients.** Cross, sorry, startled, pleased, doubting and weary mix by strength over any attack: [face.ts](https://github.com/TmTvrn/silk/blob/5305d79/src/render/weaver/puppet/face.ts). Color keeps one meaning: red means she will hurt you, gold means an opening.
- **A shut eye must read as shut.** Lids have the hood's color, with a pale line along the edge.
- **Legs have thickness.** They push off each other and the body until nothing overlaps: [solid.js](https://github.com/TmTvrn/silk/blob/5305d79/assets/weaver-puppet/moves/solid.js).
- **One loose end sells the weight.** A short cord of beads swings, brushes over the legs and hangs exactly as modelled when nothing moves: [stray.js](https://github.com/TmTvrn/silk/blob/5305d79/assets/weaver-puppet/moves/stray.js).

## Review the transition

Capture the last still frame, first input, anticipation, contact, recovery and interrupted action. First lock the camera and overlay the first two frames. Then watch at normal speed from the real camera, including a rear view. If a jump appears only with camera motion, inspect framing and lighting before editing the rig.

Keep the reference, a neutral turn, a lit runtime frame and the action sequence together. Label offline lighting, texture sizes, device, quality setting and any untested angles. Record the largest remaining mismatch and the smallest experiment that could explain it.

See [image production](images.md), [character design](../guides/02.md), [animation](../guides/03.md) and [lighting and materials](../guides/06.md).
