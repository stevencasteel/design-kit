"""Cut a painted material sheet into repeating PBR maps, and check it. Needs: pip install pillow numpy

  python3 tools/pipeline/sheet.py sheet.json

Adapted from make-maps.py of the Weaver in Silk. sheet.json names the three sheets, the grid and each square in
reading order (see sheet-example.json). Paths are relative to that file. Settings of a square, all optional:
  even       0 to 1: how much uneven painted light is taken out (0.6)
  relief     strength of the normal map (1)
  rough      middle roughness, 0 mirror to 1 matte (0.5), and spread: how much the painted map moves it (0.6)
  metal      0 or close to 1 (0), gain: brightness of the color (1)
  scratched  true where bright hairlines are scratches, so that they go in and not out
Writes for each square <name>-c.jpg color, <name>-n.jpg normal (+Y up), <name>-m.jpg red hollows, green roughness,
blue metal. Also proof-<name>.jpg: the color four times, then one corner as color, height and roughness.
"""
import json
from pathlib import Path
import sys

import numpy as np
from PIL import Image

Image.MAX_IMAGE_PIXELS = None  # 8K sheets are larger than Pillow's safety limit
KINDS = ('color', 'height', 'roughness')
GRID_LINE = .016  # share of a square that is trimmed on each side, to leave the gray lines out
FOLD = .1  # share of a square that is folded over so that it repeats
MIN_FIT, MAX_SHIFT, MAX_REPEAT = .3, .6, .3


def cut(sheet, kind, i, columns, rows, size):
    """Square i of a sheet, a little larger than needed so that its edge can be folded over."""
    w, h, (r, c) = sheet.width / columns, sheet.height / rows, divmod(i, columns)
    m = GRID_LINE * w
    box = tuple(round(v) for v in (c * w + m, r * h + m, (c + 1) * w - m, (r + 1) * h - m))
    a = np.asarray(sheet.crop(box).resize((round(size * 1.12),) * 2, Image.LANCZOS), np.float32) / 255
    return a if kind == 'color' else a.mean(2, keepdims=True)


def resize(t, s):
    return np.stack([np.asarray(Image.fromarray(c).resize((s, s), Image.LANCZOS)) for c in t.transpose(2, 0, 1)], -1)


def wide(t, r):
    """Heavy blur, done small."""
    z = resize(t, 96)
    k = np.exp(-.5 * (np.arange(-int(2.5 * r), int(2.5 * r) + 1) / r) ** 2)
    k /= k.sum()
    p = len(k) // 2
    z = np.pad(z, ((p, p), (p, p), (0, 0)), 'symmetric')
    for ax in (0, 1):
        z = np.apply_along_axis(np.convolve, ax, z, k, 'valid')
    return resize(z.astype(np.float32), t.shape[0])


def join(t, ax, b):
    """Fold the last b rows over the first b, so that the square repeats."""
    if ax:
        t = t.transpose(1, 0, 2)
    n = len(t) - b
    w = np.linspace(0, 1, b, dtype=np.float32)[:, None, None]
    w = w * w * (3 - 2 * w)
    o, m = t[:n].copy(), t[:n].mean((0, 1))
    o[:b] = m + ((t[n:] - m) * (1 - w) + (t[:b] - m) * w) / np.sqrt(w * w + (1 - w) ** 2)
    return o.transpose(1, 0, 2) if ax else o


def repeat(t, size):
    b = round(len(t) * FOLD)
    return resize(join(join(t, 0, b), 1, b), size)


def soft(t, r):
    f = np.fft.fftfreq(len(t))
    return np.fft.ifft2(np.fft.fft2(t) * np.exp(-2 * (np.pi * r) ** 2 * (f[:, None] ** 2 + f[None] ** 2))).real


def fit(a, b):
    """Do the outlines agree? 1 is a perfect fit. Also how far they are shifted, in percent of the square."""
    def e(g):
        g = np.asarray(Image.fromarray(g).resize((484, 484), Image.LANCZOS))
        y, x = np.gradient(g)
        m = np.hypot(x, y)
        return (m - m.mean()) / (m.std() or 1)
    c = np.fft.ifft2(np.fft.fft2(e(a)) * np.conj(np.fft.fft2(e(b)))).real / 484 ** 2
    y, x = np.unravel_index(c.argmax(), c.shape)
    return c.max(), max(min(v, 484 - v) for v in (x, y)) / 4.84


def twice(g):
    """How much the square looks like itself when moved, 1 at most. Only the part that overlaps counts, so the trimmed
    edge does no harm. Moves along one axis are left out: straight grain does that."""
    n = min(1024, len(g))
    g = np.asarray(Image.fromarray(g).resize((n, n), Image.LANCZOS))
    q = np.fft.fftfreq(n) * n
    d = np.fft.ifft2(np.fft.fft2(g - g.mean()) * (1 - np.exp(-(np.hypot(*np.meshgrid(q, q)) / 6) ** 2))).real
    d = np.clip(d, -4 * d.std(), 4 * d.std())  # one loud mark must not decide
    pad = lambda t: np.fft.rfft2(t, (2 * n, 2 * n))
    f, e, o = pad(d), pad(d * d), pad(np.ones_like(d))
    back = lambda x, y: np.fft.irfft2(x * np.conj(y), (2 * n, 2 * n))
    c = back(f, f) / np.sqrt(np.maximum(back(e, o) * back(o, e), 1e-12))
    away = np.abs(np.fft.fftfreq(2 * n) * 2 * n)
    off = (away < n // 10) | (away > n * .62)
    c[off[:, None] | off[None, :]] = 0
    return c.max()


def save(path, a):
    Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype('uint8')).save(path, quality=92, subsampling=0)


def check(color, height, roughness, relief):
    """Measure one square before it is repaired. Returns the report line and the faults."""
    gray = color.mean(2)
    height_fit, height_shift = fit(gray, height[..., 0])
    rough_fit, rough_shift = fit(gray, roughness[..., 0])
    again = twice(gray)
    faults = []
    if relief and (height_fit < MIN_FIT or height_shift > MAX_SHIFT):
        faults.append('HEIGHT DOES NOT FIT')
    if rough_fit < MIN_FIT or rough_shift > MAX_SHIFT:
        faults.append('ROUGHNESS DOES NOT FIT')
    if again > MAX_REPEAT:
        faults.append('REPEATS INSIDE')
    return f'height fits {height_fit:.2f}  roughness fits {rough_fit:.2f}  inner repeat {again:.2f}', faults


def normals(height, relief, size):
    """Normal map, +Y up."""
    h = soft(height, size / 1400) * relief * size / 80
    n = np.stack([np.roll(h, 1, 1) - np.roll(h, -1, 1), np.roll(h, -1, 0) - np.roll(h, 1, 0), np.ones_like(h)], -1)
    return n / np.linalg.norm(n, axis=-1, keepdims=True)


def make_maps(color, height, roughness, square, size):
    """Even out painted light, make the square repeat and derive the color, normal and mixed maps."""
    relief = square.get('relief', 1)
    light = wide(color, 15)
    color = color * (1 + square.get('even', .6) * (light.mean((0, 1)) / np.maximum(light, .016) - 1))
    height, roughness = height - wide(height, 12), roughness - wide(roughness, 15) * .8
    if square.get('scratched'):
        height = height - 2 * np.maximum(height - resize(resize(height, size // 6), len(height)), 0)
    color, height, roughness = repeat(color, size), repeat(height, size)[..., 0], repeat(roughness, size)[..., 0]
    roughness = np.clip(square.get('rough', .5) + (roughness - roughness.mean()) * square.get('spread', .6), .04, 1)
    hollow = np.clip(1 + (height - soft(height, size / 40)) * 2.2 * min(relief, 1.6), .25, 1)
    mixed = np.stack([hollow, roughness, np.full_like(height, square.get('metal', 0))], -1)
    return color, normals(height, relief, size), mixed


def proof(color, painted, size, s=512):
    """The finished color four times, then one corner of each painted square."""
    corner = [np.broadcast_to(a, a.shape[:2] + (3,))[:size // 2, :size // 2] for a in painted]
    four = np.tile(resize(np.float32(color), s), (2, 2, 1))
    c, h, r = (resize(np.float32(a), s) for a in corner)
    blank = np.full((s, s, 3), .5)
    return np.concatenate([four, np.concatenate([c, h], 0), np.concatenate([r, blank], 0)], 1)


def main(args):
    if len(args) != 1:
        sys.exit(__doc__)
    book = Path(args[0]).resolve()
    settings = json.loads(book.read_text(encoding='utf-8'))
    missing = [key for key in (*KINDS, 'squares') if key not in settings]
    if missing:
        sys.exit(f'{book.name} is missing: {", ".join(missing)}')
    size, columns, squares = settings.get('size', 1024), settings.get('columns', 4), settings['squares']
    rows = -(-len(squares) // columns)
    out = book.parent / settings.get('out', 'maps')
    out.mkdir(parents=True, exist_ok=True)
    sheets = {kind: Image.open(book.parent / settings[kind]).convert('RGB') for kind in KINDS}

    flagged = 0
    for i, square in enumerate(squares):
        name = square['name']
        painted = [cut(sheets[kind], kind, i, columns, rows, size) for kind in KINDS]
        measured, faults = check(*painted, square.get('relief', 1))
        flagged += bool(faults)
        color, normal, mixed = make_maps(*painted, square, size)
        save(out / f'{name}-c.jpg', color * square.get('gain', 1))
        save(out / f'{name}-n.jpg', normal * .5 + .5)
        save(out / f'{name}-m.jpg', mixed)
        save(out / f'proof-{name}.jpg', proof(color, painted, size))
        print(f'{name:10} {measured}  ' + ', '.join(faults), flush=True)
    print(f'{len(squares)} squares, {flagged} to look at. Open every proof: a soft seam or painted light does not show in numbers.')


if __name__ == '__main__':
    main(sys.argv[1:])
