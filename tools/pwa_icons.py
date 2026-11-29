"""Build the app icons (PWA, Apple touch, favicon) from deploy/assets/tcm-logo.jpg.

The logo is a gradient TCM monogram on white. We lift the monogram off the white
background (alpha from how far each pixel is from white, then un-premultiply the colour)
and set it on the brand's dark navy, so the icon matches the site.

Run: python3 tools/pwa_icons.py   (writes deploy/assets/app/*.png)
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'deploy', 'assets', 'tcm-logo.jpg')
OUT = os.path.join(ROOT, 'deploy', 'assets', 'app')
NAVY = (7, 5, 26)

def monogram():
    a = np.asarray(Image.open(SRC).convert('RGB')).astype(float)
    alpha = np.clip((255 - a.min(axis=2)) / 150.0, 0, 1)
    # keep only the TCM letters (rows above the small "TOP CREATION MEDIA" line)
    alpha[1133:] = 0
    safe = np.maximum(alpha, 1e-3)[..., None]
    rgb = np.clip((a - (1 - alpha[..., None]) * 255) / safe, 0, 255)
    img = Image.fromarray(np.dstack([rgb, alpha * 255]).astype('uint8'), 'RGBA')
    return img.crop(img.getbbox())

def icon(size, mark_frac, rounded=False):
    m = monogram()
    s = 4  # draw big, then downscale for clean edges
    W = size * s
    bg = Image.new('RGBA', (W, W), NAVY + (255,))
    # soft brand glow behind the letters
    glow = Image.new('RGBA', (W, W), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([W * .18, W * .3, W * .82, W * .7], fill=(124, 58, 237, 90))
    bg.alpha_composite(glow.filter(ImageFilter.GaussianBlur(W * .12)))
    w = int(W * mark_frac)
    h = int(m.height * w / m.width)
    m = m.resize((w, h), Image.LANCZOS)
    bg.alpha_composite(m, ((W - w) // 2, (W - h) // 2))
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
