# Material Sheet

All materials of one character on a single picture, then the same sheet as height and as roughness. Adapted from the Weaver in Silk: [color](https://github.com/TmTvrn/silk/blob/5305d79/assets/weaver-puppet/textures/prompt-1-color-v2-seamless.txt), [height](https://github.com/TmTvrn/silk/blob/5305d79/assets/weaver-puppet/textures/prompt-2-height.txt), [roughness](https://github.com/TmTvrn/silk/blob/5305d79/assets/weaver-puppet/textures/prompt-3-roughness.txt). See [the pipeline](../../reference/pipeline.md), step 4.

Nano Banana, 4:3, 8K, opaque. Each prompt in a fresh chat. Finish and check the color sheet before the other two.

**Describe marks in every square.** They are what the height and roughness sheets trace. Skip squares for plain glass or clean plastic.

## 1 · Color

Image 1: the character sheet with numbered arrows and enlarged crops. Image 2: the clean character sheet.

```text
Make a sheet of twelve perfectly seamless, tileable material textures for a photorealistic 3D [CHARACTER OR OBJECT]. Seamless tiling is the most important requirement: each of the twelve squares is its own separate repeating texture. When copies of one square are laid side by side and stacked, its left edge continues exactly into its right edge and its top edge into its bottom edge, with every grain line, scratch, crack and stain carrying across and no visible seam. Each square must also look even when repeated many times, so spread the detail across the whole square, with no single large feature, no border, no frame, no worn rim, no rounded corners and no change in brightness from one side to the other. Image 1 is a marked-up guide: the red boxes are close-ups and each red number points at the material for that square. Image 2 is the clean picture of the same [CHARACTER OR OBJECT]. Use both only to see what each material is, how it has aged and what color it is. Do not draw the [CHARACTER OR OBJECT] or any part of it. Lay out a 4 by 3 grid of twelve equal squares that fills a 4:3 canvas exactly, in reading order from the top left, with a thin, straight, flat gray #808080 line between squares and around the outside edge. Every square is an endless flat surface of one material, photographed straight down with a sharp macro lens and running past all four edges. Square 1 (top row, first), for [PART]: [MATERIAL, COLOR, GRAIN AND ITS DIRECTION, SMALL MARKS, DIRT]. Square 2 (top row, second), for [WHERE IT IS RUBBED]: the same material worn through, [WHAT SHOWS UNDERNEATH], in many small, evenly scattered patches. [SQUARES 3 TO 12 IN THE SAME WAY.] Go well past the reference in quality: real, tactile, close-up detail with honest age, dirt and wear, rich enough to hold up in a film close-up. These are base color maps, so the light must be completely even: no highlights, shine, reflections, cast shadows, dark corners or bright centers. Show depth only through dirt and true color. No red marks, arrows, circles, numbers, letters, labels, objects or perspective. Above all, every one of the twelve squares must tile seamlessly with itself in both directions.
```

## 2 · Height

Image 1: the finished color sheet.

```text
Turn Image 1 into a height map. Image 1 is a finished sheet of twelve material squares. Keep every square, every scratch, pore, crack and stain in exactly the same position and at the same scale, so the two sheets line up pixel for pixel. Keep the gray grid lines where they are. Redraw it in pure grayscale, where brightness means only how high the surface stands: white is the highest point, black is the deepest, and mid gray is the average level. Ignore color completely: a dark stain on a flat surface stays mid gray, and black material is not low. [FOR EACH GROUP OF SQUARES: WHAT IS RAISED AND WHAT IS SUNKEN.] Use smooth, continuous tones with fine detail. No lighting, shading, shadows, highlights, color, text or marks.
```

## 3 · Roughness

Image 1: the finished color sheet.

```text
Turn Image 1 into a roughness map. Image 1 is a finished sheet of twelve material squares. Keep every square, every scratch, pore, crack and stain in exactly the same position and at the same scale, so the two sheets line up pixel for pixel. Keep the gray grid lines where they are. Redraw it in pure grayscale, where brightness means only how rough or shiny the surface is: black is mirror-smooth and white is completely matte. Ignore how light or dark the color is. [FOR EACH SQUARE: ITS GRAY, AND WHERE IT IS DARKER FROM POLISHING OR LIGHTER FROM DIRT.] No lighting, shading, shadows, highlights, color, text or marks.
```

Cut and check with `python3 tools/pipeline/sheet.py sheet.json`. Look at every proof. Some color often survives in the gray sheets, and the tool ignores it.
