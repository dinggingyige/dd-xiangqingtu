#!/usr/bin/env python3
"""
Local repair pass for a detail-page slice: erase unwanted elements, reuse a
clean glyph/motif from another area, draw dimension lines/labels, and reflow
a caption so it does not collide with the next page's title.

All geometry is in slice pixel coordinates. Edit CONFIG for each repair.

Usage:
    python repair_slide.py
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
import os

# ----------------------------- CONFIG -----------------------------
CONFIG = {
    'image': './06_尺寸图.png',
    'output': './06_尺寸图.repaired.png',
    # rectangles to erase; background is rebuilt per row from the left/right
    # plain edges of the same row, so no hard patch color is introduced
    'erase_boxes': [],  # e.g. [(290, 590, 455, 725)]

    # reuse an existing clean glyph/motif instead of redrawing it
    'stamps': [
        # {'source': './04.png', 'src_box': (55, 40, 180, 175),
        #  'dst_box': (78, 48, 198, 168), 'feather': 8}
    ],

    # dimension lines: kind 'v' (vertical) or 'h' (horizontal)
    'lines': [
        # {'kind': 'v', 'x': 635, 'y0': 330, 'y1': 710, 'tick': 14},
        # {'kind': 'h', 'y': 725, 'x0': 470, 'x1': 615, 'tick': 12},
    ],
    'line_color': (122, 92, 66),
    'line_width': 2,

    # labels: anchor 'center' at (x, y) or 'left' at (x, y)
    'labels': [
        # {'text': '10mm', 'anchor': 'center', 'xy': (542, 742), 'size': 22},
    ],
    'label_color': (107, 68, 38),

    # optional reflowed caption (moved up off the seam band)
    'caption': None,  # {'text': '...', 'y': 846, 'size': 22}
    'caption_color': (96, 72, 58),

    'font_path': r'C:\Windows\Fonts\msyh.ttc',
}
# -------------------------------------------------------------------


def _font(size):
    try:
        return ImageFont.truetype(CONFIG['font_path'], size)
    except OSError:
        return ImageFont.load_default()


def erase_boxes(arr, base, boxes):
    H, W = arr.shape[:2]
    for x0, y0, x1, y1 in boxes:
        for y in range(y0, y1):
            arr[y, x0:x1] = (base[y, 12] + base[y, W - 13]) / 2
    return arr


def apply_stamps(im, stamps):
    for s in stamps:
        src = Image.open(s['source']).convert('RGB')
        patch = src.crop(s['src_box'])
        mask = Image.new('L', patch.size, 255).filter(
            ImageFilter.GaussianBlur(s.get('feather', 8) / 2))
        im.paste(patch, (s['dst_box'][0], s['dst_box'][1]), mask)


def draw_lines(d, lines):
    for ln in lines:
        if ln['kind'] == 'v':
            x, y0, y1, tick = ln['x'], ln['y0'], ln['y1'], ln['tick']
            d.line([(x, y0), (x, y1)], fill=CONFIG['line_color'], width=CONFIG['line_width'])
            d.line([(x - tick, y0), (x, y0)], fill=CONFIG['line_color'], width=CONFIG['line_width'])
            d.line([(x - tick, y1), (x, y1)], fill=CONFIG['line_color'], width=CONFIG['line_width'])
        else:
            y, x0, x1, tick = ln['y'], ln['x0'], ln['x1'], ln['tick']
            d.line([(x0, y), (x1, y)], fill=CONFIG['line_color'], width=CONFIG['line_width'])
            d.line([(x0, y), (x0, y - tick)], fill=CONFIG['line_color'], width=CONFIG['line_width'])
            d.line([(x1, y), (x1, y - tick)], fill=CONFIG['line_color'], width=CONFIG['line_width'])


def draw_labels(d, labels):
    for lab in labels:
        f = _font(lab.get('size', 22))
        text = lab['text']
        if lab['anchor'] == 'center':
            tw = d.textlength(text, font=f)
            x, y = lab['xy'][0] - tw / 2, lab['xy'][1]
        else:
            x, y = lab['xy']
        d.text((x, y), text, font=f, fill=CONFIG['label_color'])


def main():
    cfg = CONFIG
    im = Image.open(cfg['image']).convert('RGB')
    arr = np.asarray(im).astype(np.float32)
    base = arr.copy()

    arr = erase_boxes(arr, base, cfg['erase_boxes'])
    im = Image.fromarray(arr.clip(0, 255).astype(np.uint8))

    apply_stamps(im, cfg['stamps'])

    d = ImageDraw.Draw(im)
    draw_lines(d, cfg['lines'])
    draw_labels(d, cfg['labels'])

    if cfg['caption']:
        cap = cfg['caption']
        f = _font(cap.get('size', 22))
        tw = d.textlength(cap['text'], font=f)
        d.text(((im.width - tw) / 2, cap['y']), cap['text'],
               font=f, fill=cfg['caption_color'])

    im.save(cfg['output'])
    print('saved:', cfg['output'])


if __name__ == '__main__':
    main()
