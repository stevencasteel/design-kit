"""Lay a floor grid over a picture to find the camera that painted it. Needs: pip install pillow

python3 tools/pipeline/plane.py <picture.png> <out.png> "horizon,eye,f,yaw[,roll[,tile]]" [more settings, up to 4]

  horizon  pixel row of the horizon, for a picture 1536 by 1024 (may lie anywhere, also far below the middle)
  eye      height of the camera above the floor
  f        focal length in pixels (start with 1100)
  yaw      turn of the floor's seams in degrees, roll: tilt of the camera, tile: size of a square

Red is the horizon, yellow and cyan are the seams. The grid is right when it runs parallel to the painted seams everywhere.
"""
import math
import sys

from PIL import Image, ImageDraw

from canvas import HEIGHT, WIDTH, open_picture

RED, YELLOW, CYAN = (255, 0, 0), (255, 255, 0), (0, 255, 255)
STEPS = 160  # points along each seam
REACH = 40  # half the length of a seam, before it is clipped to the floor in view
GAP = 4  # pixels between pictures when several settings are compared


def turn(degrees):
    return math.cos(math.radians(degrees)), math.sin(math.radians(degrees))


def draw_grid(picture, horizon, eye, f=1100, yaw=20, roll=0, tile=3):
    image = picture.copy()
    pen = ImageDraw.Draw(image)
    pitch = math.atan((HEIGHT / 2 - horizon) / f)
    cos_pitch, sin_pitch = math.cos(pitch), math.sin(pitch)
    cos_roll, sin_roll = turn(roll)
    cos_yaw, sin_yaw = turn(yaw)

    def project(x, y, z):
        """Pixel of a point in the world, or None behind the camera."""
        up = (y - eye) * cos_pitch - z * sin_pitch
        depth = -z * cos_pitch - (y - eye) * sin_pitch
        if depth < .5:
            return None
        return (WIDTH / 2 + f * (x * cos_roll - up * sin_roll) / depth,
                HEIGHT / 2 - f * (x * sin_roll + up * cos_roll) / depth)

    def seam(start, end, color):
        last = None
        for step in range(STEPS + 1):
            u, v = (a + (b - a) * step / STEPS for a, b in zip(start, end))
            x, z = u * cos_yaw - v * sin_yaw, u * sin_yaw + v * cos_yaw - 14
            point = project(x, 0, z) if -28 <= z < -1 and abs(x) < 26 else None
            if point and last:
                pen.line([last, point], fill=color, width=2)
            last = point

    for i in range(-12, 13):
        seam((i * tile, -REACH), (i * tile, REACH), YELLOW)
        seam((-REACH, i * tile), (REACH, i * tile), CYAN)
    ends = project(-60, eye, -60), project(60, eye, -60)
    if all(ends):
        pen.line(ends, fill=RED, width=3)
    pen.text((10, 10), f'horizon {horizon} eye {eye} f {f} yaw {yaw} roll {roll} tile {tile}', fill='white')
    return image


def contact_sheet(images):
    """Two half-size pictures per row."""
    w, h = WIDTH // 2, HEIGHT // 2
    sheet = Image.new('RGB', (WIDTH + GAP, HEIGHT + GAP if len(images) > 2 else h))
    for n, image in enumerate(images):
        sheet.paste(image.resize((w, h)), ((n % 2) * (w + GAP), (n // 2) * (h + GAP)))
    return sheet


def parse_settings(text):
    try:
        values = [float(v) for v in text.split(',')]
    except ValueError:
        values = []
    if not 2 <= len(values) <= 6:
        sys.exit(f'Settings "{text}" should look like "horizon,eye,f,yaw[,roll[,tile]]"')
    return values


def main(args):
    if not 3 <= len(args) <= 6:
        sys.exit(__doc__)
    settings = [parse_settings(text) for text in args[2:]]
    picture = open_picture(args[0])
    images = [draw_grid(picture, *values) for values in settings]
    (images[0] if len(images) == 1 else contact_sheet(images)).save(args[1])


if __name__ == '__main__':
    main(sys.argv[1:])
