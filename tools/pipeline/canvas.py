"""The shared picture size. Pixel numbers in plane.py and cells in diff.py refer to this canvas."""
from PIL import Image

WIDTH, HEIGHT = 1536, 1024


def open_picture(path):
    return Image.open(path).convert('RGB').resize((WIDTH, HEIGHT))
