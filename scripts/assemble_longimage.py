#!/usr/bin/env python3
"""
Assemble ordered detail-page slices into one seamless long image.

Pipeline per slice: resize -> edge veil toward base color -> crossfade stitch
between adjacent slices. Edit CONFIG for each project.

Usage:
    python assemble_longimage.py
"""
from PIL import Image, ImageFilter
import numpy as np
import os

# ----------------------------- CONFIG -----------------------------
CONFIG = {
    'input_dir': '.',
    'output_dir': './deliverables',
    # ordered slice file names (top -> bottom of long image)
    'slices': ['01.png', '02.png', '03.png'],
    'width': 750,
    'height': 1000,
    'base_color': (246, 238, 219),
    'veil': {
        'top_band': 64, 'bottom_band': 72, 'side_band': 16,
        'top_alpha': 0.8, 'bottom_alpha': 0.85, 'side_alpha': 0.5,
    },
    # default crossfade band (px) per seam
    'blend': 70,
    # seam index -> override band (seam i sits between slice i and i+1)
    'seam_blend': {5: 130},
    'long_image_name': '详情长图.png',
    'save_pages': True,
}
# -------------------------------------------------------------------


def edge_veil(im, W, H, base, veil):
    """Fade slice edges toward the base color so seams blend cleanly."""
    a = np.asarray(im).astype(np.float32)
    alpha = np.zeros((H, W), dtype=np.float32)
    for y in range(veil['top_band']):
        alpha[y, :] = veil['top_alpha'] * (1 - y / veil['top_band'])
    for y in range(veil['bottom_band']):
        alpha[H - 1 - y, :] = veil['bottom_alpha'] * (1 - y / veil['bottom_band'])
    for x in range(veil['side_band']):
        alpha[:, x] = np.maximum(alpha[:, x], veil['side_alpha'] * (1 - x / veil['side_band']))
        alpha[:, W - 1 - x] = np.maximum(alpha[:, W - 1 - x], veil['side_alpha'] * (1 - x / veil['side_band']))
    alpha = alpha[:, :, None]
    base = np.array(base, dtype=np.float32)
    out = a * (1 - alpha) + base * alpha
    return Image.fromarray(out.clip(0, 255).astype(np.uint8))


def stitch(pages, blend, seam_blend):
    """Vertical stitch with linear crossfade over each seam band."""
    canvas = pages[0].copy()
    for i in range(1, len(pages)):
        b = seam_blend.get(i - 1, blend)
        tail = canvas[-b:]
        head = pages[i][:b]
        t = np.linspace(0, 1, b)[:, None, None]
        band = tail * (1 - t) + head * t
        canvas = np.vstack([canvas[:-b], band, pages[i][b:]])
    return canvas


def main():
    cfg = CONFIG
    os.makedirs(cfg['output_dir'], exist_ok=True)
    W, H = cfg['width'], cfg['height']
    pages = []
    for name in cfg['slices']:
        im = Image.open(os.path.join(cfg['input_dir'], name)).convert('RGB')
        im = im.resize((W, H), Image.LANCZOS)
        im = edge_veil(im, W, H, cfg['base_color'], cfg['veil'])
        if cfg['save_pages']:
            im.save(os.path.join(cfg['output_dir'], name))
        pages.append(np.asarray(im).astype(np.float32))

    long_arr = stitch(pages, cfg['blend'], cfg['seam_blend'])
    long_img = Image.fromarray(long_arr.clip(0, 255).astype(np.uint8))
    long_img.save(os.path.join(cfg['output_dir'], cfg['long_image_name']), quality=92)
    print('long image size:', long_img.size)


if __name__ == '__main__':
    main()
