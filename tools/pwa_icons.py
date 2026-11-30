"""Build the app icons (PWA, Apple touch, favicon) from deploy/assets/tcm-logo.jpg.

The logo is a gradient TCM monogram on white. We lift the monogram off the white
background (alpha from how far each pixel is from white, then un-premultiply the colour)
and set it on white, like the logo itself.

Run: python3 tools/pwa_icons.py   (writes deploy/assets/app/*.png)
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'deploy', 'assets', 'tcm-logo.jpg')
OUT = os.path.join(ROOT, 'deploy', 'assets', 'app')

def monogram():
    """The TCM letters exactly as in the logo (gradient on white), as an RGBA cut-out."""
    a = np.asarray(Image.open(SRC).convert('RGB')).astype(float)
    alpha = np.clip((255 - a.min(axis=2)) / 150.0, 0, 1)
    alpha[1133:] = 0   # drop the small "TOP CREATION MEDIA" line; unreadable at icon size
    safe = np.maximum(alpha, 1e-3)[..., None]
    rgb = np.clip((a - (1 - alpha[..., None]) * 255) / safe, 0, 255)
    img = Image.fromarray(np.dstack([rgb, alpha * 255]).astype('uint8'), 'RGBA')
    return img.crop(img.getbbox())


def icon(size, mark_frac, rounded=False):
    """White, like the logo, with a faint brand-colour wash so it does not look flat."""
    m = monogram()
    s = 4
    W = size * s
    bg = Image.new('RGBA', (W, W), (255, 255, 255, 255))
    wash = Image.new('RGBA', (W, W), (0, 0, 0, 0))
    d = ImageDraw.Draw(wash)
    d.ellipse([-W * .25, W * .55, W * .55, W * 1.25], fill=(180, 85, 255, 34))    # purple, bottom left
    d.ellipse([W * .45, W * .55, W * 1.25, W * 1.25], fill=(53, 196, 240, 34))    # cyan, bottom right
    bg.alpha_composite(wash.filter(ImageFilter.GaussianBlur(W * .14)))
    w = int(W * mark_frac)
    h = int(m.height * w / m.width)
    m = m.resize((w, h), Image.LANCZOS)
    # thin gradient rule under the letters, echoing the logo's double lines
    y = (W - h) // 2 - int(W * .02)
    bg.alpha_composite(m, ((W - w) // 2, y))
    rule = Image.new('RGBA', (w, max(2, int(W * .012))), (0, 0, 0, 0))
    ra = np.zeros((rule.height, w, 4), dtype='uint8')
    t = np.linspace(0, 1, w)
    c0, c1 = np.array([180, 85, 255]), np.array([53, 196, 240])
    ra[..., :3] = (c0[None, :] * (1 - t)[:, None] + c1[None, :] * t[:, None]).astype('uint8')[None]
    ra[..., 3] = (255 * np.minimum(1, np.minimum(t, 1 - t) * 6)).astype('uint8')[None]
    bg.alpha_composite(Image.fromarray(ra, 'RGBA'), ((W - w) // 2, y + h + int(W * .06)))
    if rounded:
        mask = Image.new('L', (W, W), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, W - 1, W - 1], radius=int(W * .22), fill=255)
        bg.putalpha(mask)
    return bg.resize((size, size), Image.LANCZOS)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    icon(192, .72).save(os.path.join(OUT, 'icon-192.png'), optimize=True)
    icon(512, .72).save(os.path.join(OUT, 'icon-512.png'), optimize=True)
    icon(512, .56).save(os.path.join(OUT, 'icon-maskable-512.png'), optimize=True)   # inside the 80% safe zone
    icon(180, .70).convert('RGB').save(os.path.join(OUT, 'apple-touch-icon.png'), optimize=True)
    icon(48, .80, rounded=True).save(os.path.join(OUT, 'favicon-48.png'), optimize=True)
    icon(32, .82, rounded=True).save(os.path.join(OUT, 'favicon-32.png'), optimize=True)
    print('wrote', sorted(os.listdir(OUT)))
