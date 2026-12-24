# From picture to photoreal, playable 3D

A pipeline for turning approved pictures into real-time characters and scenes. It joins two projects that each solved half:

- **Silk** made one character look photographed, then put it in the running game. [Weaver puppet](https://github.com/TmTvrn/silk/tree/5305d79/assets/weaver-puppet) · [offline render](https://github.com/TmTvrn/silk/blob/5305d79/assets/weaver-puppet/blender/weaver-hero.jpg)
- **Blockhead Bullies** rebuilt four whole pictures as playable scenes with matching camera, pose and layout. [Side by side](https://github.com/TmTvrn/blockhead-bullies/blob/5c1be7d/studies/overview.jpg)

Still open: a whole 3D scene at that quality. Silk's spider fights in front of a drawn wall, and Blockhead's scenes still look cleaner than their pictures.

The three Python tools need `pip install pillow numpy`. Run them from the kit’s root, or use the full path to the script.

**The order that works:** picture → camera → shape → material sheet → light → motion → compare → play. A later step cannot repair an earlier one.

| Step | Finished when |
|---|---|
| 1 · Pictures | One scene and one three-view sheet per character are approved |
| 2 · Camera | A grid lies on the painted floor |
| 3 · Shape | The untextured model matches the outline and turns without gaps |
| 4 · Material sheet | Color, height and roughness line up in every square |
| 5 · Surface and light | A glint travels when the light moves, and wear sits where hands and edges are |
| 6 · Compare | The worst cells are fixed and the largest remaining difference is named |
| 7 · Play | The same body survives the first input, a hit and an interruption, inside the budget |

## 1 · Approve the pictures

- **Scene:** one key picture decides camera, pose, light and color. Nobody redesigns while rebuilding.
- **Character:** front, three-quarter and back at one scale on flat gray. Use [Handmade Character Sheet](../prompts/images/character-sheet.md). Name what each part is made of, how it is joined and where it is worn. That sentence is where the realism starts.
- Record which picture wins when two disagree. Example: the [Weaver sheet request](https://github.com/TmTvrn/silk/blob/5305d79/assets/requests/weaver-sheets/weaver-sheet-B-puppet.txt).

## 2 · Find the camera

Skip this for a turntable. For a scene it comes before everything else.

```sh
python3 tools/pipeline/plane.py picture.png grid.png "horizon,eye,focal,yaw"
```

- Change the numbers until the grid runs parallel to the painted seams everywhere. Then put rough boxes where things stand. If the boxes miss, return here.
- Keep camera, `ray(pixel, depth)` and `spot(pixel)` in one file that everybody uses. Example: [place.js](https://github.com/TmTvrn/blockhead-bullies/blob/5c1be7d/studies/lab/place.js).
- In Blockhead the first horizon was 120 pixel rows too high. Pose, floor and hands all looked wrong until it moved.

## 3 · Build the shape

- **Measure, never eyeball.** Read joints and outlines off the picture as pixels. The Weaver uses one unit per 100 pixels of her sheet: [model.js](https://github.com/TmTvrn/silk/blob/5305d79/assets/weaver-puppet/model.js). Scene toys send each corner through the camera: [walker.js](https://github.com/TmTvrn/blockhead-bullies/blob/5c1be7d/studies/canyon/walker.js).
- **Put into geometry** what shows in the outline or catches a glint: rounded edges, rims, dimples, stitches, screws, strands. A razor-sharp edge never looks real. Give every edge a bevel wide enough to hold a highlight at play size.
- **Let the builder mark wear.** Each vertex carries `wear` from 0 to 1, high on edges, joints and grips, and a dirt shade. Step 5 uses both. Break the wear up with noise, so that no edge gets an even white outline.
- Put pivots inside the hinges. Keep the picture pose and a neutral pose on one rig. See [puppets](puppets.md).

## 4 · Paint one material sheet

**All materials of a character go on one 8K picture**, a 4 by 3 grid of squares. Then the same picture is turned into height, and again into roughness. Three renders per character.

Three things make this work:

1. **A marked guide.** Attach the character sheet with red boxes, enlarged crops and numbers that point at each material, and the clean sheet as second image. [Example](https://github.com/TmTvrn/silk/blob/5305d79/assets/weaver-puppet/textures/ref-marked.png).
2. **Something to trace.** Grain, scratches, pits and stains in the color square are what height and roughness hold on to. Plain paint gives the model nothing, so it invents new marks.
3. **Pairs.** Give important materials a second square, worn through: black wood and rubbed wood, dark pewter and bright pewter.

Measured with `sheet.py` (fit: 1 is best, inner repeat: above 0.3 is visible):

| Test | Fit to color | Pattern repeated inside a picture |
|---|---|---|
| Weaver sheets, [color](https://github.com/TmTvrn/silk/blob/5305d79/assets/weaver-puppet/textures/sheets/color.jpg), [height](https://github.com/TmTvrn/silk/blob/5305d79/assets/weaver-puppet/textures/sheets/height.jpg), [roughness](https://github.com/TmTvrn/silk/blob/5305d79/assets/weaver-puppet/textures/sheets/roughness.jpg) | 0.53 to 0.90 in 23 of 24 | 0.05 to 0.24 |
| The Weaver's one miss: plain glass eye, height | 0.07 | 0.15 |
| Blockhead, [plain red enamel, one picture per map](https://github.com/TmTvrn/blockhead-bullies/blob/a728ab7/assets/requests/pbr-8k/v1/README.md) | 0.08 and 0.06 | 0.34 to 0.62 |

These were single runs, and sheet, prompt and material all differed, so this is strong evidence and no proof. **Fit only says that marks sit in the same place.** The model still paints some light into color and height: the Weaver's pewter shows it. Judge depth under a moving light. Glass, clean plastic and plain lacquer need no painted height. Set them in the material.

Prompts: [Material Sheet](../prompts/images/material-sheet.md). Then cut, repair and check:

```sh
python3 tools/pipeline/sheet.py sheet.json
```

It reads the three sheets and a small [settings file](../tools/pipeline/sheet-example.json), and for each square evens out painted light, folds the edges so that it repeats, works out the normal map and hollows from height, sets metal, and reports fit and inner repeats. Keep the 8K originals outside Git.

Do not ask an image model for a normal map. Do not paint metalness: decide it per square.

## 5 · Dress and light it

- **Blend in the worn square** where the mesh says so, high spots of the relief first. A part that must stand out, such as brows on a dark hood, can start half worn everywhere. This one rule does more for realism than a larger texture. [materials.js](https://github.com/TmTvrn/silk/blob/5305d79/assets/weaver-puppet/materials.js), the `worn` part of `patch`.
- **Keep to true scale.** Choose how many units one repeat covers for each material, so grain has the size of grain.
- **Color sRGB, all other maps linear.** Paint over metal is not metal. What shows through a chip is.
- **Light like a photographer.** A large soft key from upper left, a weak warm fill, two tall strips behind for thin rims, and an environment of softboxes for reflections to run along. See the studio in [index.html](https://github.com/TmTvrn/silk/blob/5305d79/assets/weaver-puppet/index.html). Dark objects are drawn by their reflections. Without something bright to reflect, they look like plastic.
- **Darken where parts meet.** Contact shade in gaps and under overhangs is what makes separate parts read as one object.
- **Clear coat** on lacquer and glass, sheen on fiber, a little light through thin horn and wax. Only where the material does it.
- For a final still, export the same model to an offline renderer: [render.py](https://github.com/TmTvrn/silk/blob/5305d79/assets/weaver-puppet/blender/render.py). Label it as offline.

Test: sweep one light. Painted highlights stay put, real ones travel.

## 6 · Compare cell by cell

```sh
python3 tools/pipeline/diff.py picture.png ours.png out C4:D5
```

| Output | Use it to |
|---|---|
| `map.png`, black and white | Find where it is wrong. Judge light and color |
| `lines.png`, picture red, ours cyan, white where they meet | Repair shape and pose. It shows direction and distance |
| `scores.txt`, 48 cells | Pick the next cell and prove that finished cells did not get worse |

1. Go from the top left to the bottom right, then take the ten worst cells again.
2. Fix **outline and pose, then light, then color, then fine detail.** In Blockhead's lab a light pass gained 0.4 points. Rebuilding the shapes after it gained 1.7.
3. Put both pictures side by side, name the biggest difference in one sentence and make a fresh pass on only that.
4. Compare enlarged crops of one part. A good score can hide plastic surfaces, because small wear barely changes an average.

Scores compare versions of the same picture, never two different pictures. Progress there: 25.0 to 9.0, 23.2 to 13.8, 26.1 to 14.2 and 25.9 to 16.9.

## 7 · Make it playable

- **One body.** The hero of the opening picture must be the hero who plays. Blockhead used special parts for the opening view, and the swap shows. Prove one punch before finishing the scenery.
- **Game events drive the motion.** The Weaver runs on the game's own movement code: [puppet.js](https://github.com/TmTvrn/silk/blob/5305d79/assets/weaver-puppet/moves/puppet.js). Check the layers in [puppets](puppets.md).
- **Build one model with a detail setting.** The builder takes a number from 0 to 1 that thins every curve but keeps a minimum, so the outline survives. Silk's game uses 0.42 and maps of 256 pixels: `cut` in [model.js](https://github.com/TmTvrn/silk/blob/5305d79/assets/weaver-puppet/model.js). Compare both versions at play size and once close up.

| Weaver, measured in the viewer | Model | With shadow pass | Maps |
|---|---|---|---|
| Close-up version | 1,280,000 triangles | 2,526,000 | 4.0 MB |
| Game version | 323,000 | 627,000 | 1.0 MB |

Even close up the two are hard to tell apart. It is still one boss alone on screen, about as heavy as a whole Blockhead scene. Smaller or repeated characters need far less, or their detail baked into maps.

- **Light it from the scene.** In Silk each floor's moon, air, lamps and flashes set the character's lights, and the softbox reflections are turned down to match: `light` in [puppet.ts](https://github.com/TmTvrn/silk/blob/5305d79/src/render/weaver/puppet/puppet.ts). Studio light in a dark level looks pasted on.
- **Mixing 3D into a 2D game:** render the character without tone mapping onto a transparent HDR picture, lay it into the scene **before** glow and color grading, and give it a soft shadow on the wall behind. Then it belongs to the same photograph.
- **Load it behind a stand-in.** Silk starts with the drawn spider, fetches the model, prepares the shaders quietly and fades over in half a second. If loading fails or the machine struggles, the drawn one stays.
- **Prefer light that works from every angle.** Light painted for one camera only holds in the opening view. Say so when it is used.
- Lock the camera, overlay the last still frame and the first frame after input. Then play with real keys: move, hit, get interrupted, fall, come back.

## Work as a team

One lead owns camera, light, budget and assembly. Each builder owns their files. Everyone works from the same written brief, in an own copy, with stand-ins so that the scene always builds. Split by part first, then by region of the picture for the last passes. Shared code goes into a common folder, so one scene cannot break another.

Use existing approvals for paid or quota-bound renders. Trial one sheet of three before ordering any batch.

## Hand over

Picture beside runtime frame, scores before and after, the largest remaining mismatch, triangles, draw calls and texture sizes, which light is painted or offline, and what was not tested.

## Checklist

- [ ] Pictures approved, order of authority written down
- [ ] Grid lies on the painted floor, boxes stand right
- [ ] Untextured model matches the outline, bevels catch light
- [ ] Marked guide made, every square has marks to trace
- [ ] Color, height and roughness fit, squares repeat without a seam
- [ ] Wear and dirt sit on edges, joints and in hollows
- [ ] Glints travel under a moving light
- [ ] All cells passed once, worst ten twice
- [ ] Same body from picture through first input, hit and interruption
- [ ] Measured inside the budget at play size
