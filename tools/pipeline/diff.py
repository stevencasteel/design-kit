"""How far is our render from the picture? Cell by cell. Needs: pip install pillow numpy

python3 tools/pipeline/diff.py <picture.png> <ours.png> <out folder> [cell]

  map.png     the difference in black and white: black is the same, white is far off, with the grid and scores
  lines.png   the outlines on top of each other: picture red, ours cyan, white where they meet
  scores.txt  the cells, worst first (0 is the same, 100 as far off as can be)
  <cell>.png  with a cell such as B3 (or a range such as B3:C4): picture, ours, difference and outlines, large
Rows are letters from the top, columns are numbers from the left. The grid is 8 by 6.
"""
from pathlib import Path
import re
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from canvas import HEIGHT, WIDTH, open_picture

COLUMNS, ROW_NAMES = 8, 'ABCDEF'
CELL_W, CELL_H = WIDTH // COLUMNS, HEIGHT / len(ROW_NAMES)
LUMA = np.array([.299, .587, .114], np.float32)
COLOR_SHARE, SHAPE_SHARE = .6, .4
GRID, LABEL = (70, 90, 160), (255, 210, 0)
GAP = 6  # pixels between the four crops


def pixels(image, blur=0):
    if blur:
        image = image.filter(ImageFilter.GaussianBlur(blur))
    return np.asarray(image, np.float32) / 255


def to_image(array):
    return Image.fromarray((array * 255).astype(np.uint8))


def edges(image):
    dy, dx = np.gradient(pixels(image.convert('L'), 1.6))
    strength = np.hypot(dx, dy)
    return np.clip(strength / (np.percentile(strength, 97) + 1e-6), 0, 1)


def widen(lines):
    return pixels(to_image(lines).filter(ImageFilter.MaxFilter(9)))


def cell_box(row, column, last_row=None, last_column=None):
    last_row = row if last_row is None else last_row
    last_column = column if last_column is None else last_column
    return column * CELL_W, int(row * CELL_H), (last_column + 1) * CELL_W, int((last_row + 1) * CELL_H)


def parse_cells(text):
    """B3 or B3:C4 as first row, first column, last row, last column."""
    match = re.fullmatch(r'([A-F])([1-8])(?::([A-F])([1-8]))?', text.upper())
    if not match:
        sys.exit(f'Cell "{text}" should look like B3 or B3:C4, from A1 to F8')
    r, c, r2, c2 = match.groups()
    box = ROW_NAMES.index(r), int(c) - 1, ROW_NAMES.index(r2 or r), int(c2 or c) - 1
    if box[2] < box[0] or box[3] < box[1]:
        sys.exit(f'Range "{text}" should run from the top left to the bottom right')
    return box


def score_cells(picture, ours, difference, picture_edges, our_edges):
    """Score, name, color, shape, brightness and red, green, blue error of each cell in reading order."""
    a, b = pixels(picture, 2), pixels(ours, 2)
    # Lines with no partner within a few pixels
    unmatched = np.clip(np.maximum(picture_edges - widen(our_edges), our_edges - widen(picture_edges)), 0, 1)
    cells = []
    for row, letter in enumerate(ROW_NAMES):
        for column in range(COLUMNS):
            x0, y0, x1, y1 = cell_box(row, column)
            area = np.s_[y0:y1, x0:x1]
            color = difference[area].mean() * 100
            shape = unmatched[area].mean() * 100 * 2.5
            brighter = ((b[area] @ LUMA).mean() - (a[area] @ LUMA).mean()) * 100
            rgb = (b[area].mean((0, 1)) - a[area].mean((0, 1))) * 100
            cells.append((color * COLOR_SHARE + shape * SHAPE_SHARE, f'{letter}{column + 1}', color, shape, brighter, rgb))
    return cells


def draw_cells(difference_map, lines, cells):
    map_pen, lines_pen = ImageDraw.Draw(difference_map), ImageDraw.Draw(lines)
    for n, (score, name, *_) in enumerate(cells):
        box = cell_box(*divmod(n, COLUMNS))
        map_pen.rectangle(box, outline=GRID)
        lines_pen.rectangle(box, outline=GRID)
        map_pen.text((box[0] + 5, box[1] + 4), f'{name} {score:.0f}', fill=LABEL)


def report(cells):
    lines = [f'all {np.mean([cell[0] for cell in cells]):.1f}',
             'cell score color shape brighter(+)/darker(-)  red green blue too much(+)']
    for score, name, color, shape, brighter, rgb in sorted(cells, key=lambda cell: -cell[0]):
        lines.append(f'{name}  {score:5.1f} {color:5.1f} {shape:5.1f} {brighter:+6.1f}   ' + ' '.join(f'{v:+5.1f}' for v in rgb))
    return lines


def crop_sheet(images, box):
    """The same area of four pictures, enlarged, two by two."""
    width, height = box[2] - box[0], box[3] - box[1]
    zoom = min(4, 1500 / (2 * width), 1500 / (2 * height))
    w, h = int(width * zoom), int(height * zoom)
    sheet = Image.new('RGB', (w * 2 + GAP, h * 2 + GAP), 'white')
    for n, image in enumerate(images):
        sheet.paste(image.crop(box).resize((w, h), Image.LANCZOS), ((n % 2) * (w + GAP), (n // 2) * (h + GAP)))
    return sheet


def main(args):
    if not 3 <= len(args) <= 4:
        sys.exit(__doc__)
    zoomed = parse_cells(args[3]) if len(args) == 4 else None
    picture, ours, out = open_picture(args[0]), open_picture(args[1]), Path(args[2])
    out.mkdir(parents=True, exist_ok=True)

    difference = np.clip(np.abs(pixels(picture, 2) - pixels(ours, 2)).mean(2) * 1.6, 0, 1)
    picture_edges, our_edges = edges(picture), edges(ours)
    cells = score_cells(picture, ours, difference, picture_edges, our_edges)
    difference_map = to_image(difference).convert('RGB')
    lines = to_image(np.dstack([picture_edges, our_edges, our_edges]))
    draw_cells(difference_map, lines, cells)

    difference_map.save(out / 'map.png')
    lines.save(out / 'lines.png')
    text = report(cells)
    (out / 'scores.txt').write_text('\n'.join(text) + '\n', encoding='utf-8')
    print('\n'.join(text[:14]))
    if zoomed:
        crop_sheet((picture, ours, difference_map, lines), cell_box(*zoomed)).save(out / f'{args[3].replace(":", "-")}.png')


if __name__ == '__main__':
    main(sys.argv[1:])
