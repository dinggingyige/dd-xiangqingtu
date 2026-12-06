from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
import os

base = r'C:\Users\36092\DoubaoWork\chats\2026-12-06\new-chat\output'
src = os.path.join(base, '06_size.png')
im = Image.open(src).convert('RGB')
W, H = im.size

def font(size, bold=False):
    p = r'C:\Windows\Fonts\msyhbd.ttc' if bold else r'C:\Windows\Fonts\msyh.ttc'
    if not os.path.exists(p):
        p = r'C:\Windows\Fonts\msyh.ttc'
    return ImageFont.truetype(p, size) if os.path.exists(p) else ImageFont.load_default()

# ---------- right label: 70mm -> 7mm ----------
rb = (int(W*0.62), int(H*0.68), int(W*0.86), int(H*0.75))
arr = np.asarray(im.crop(rb)).astype(np.int16)
dark = (arr.sum(axis=2) < 360)
rows = dark.sum(axis=1)
arrow_y_rel = int(np.argmax(rows)) if rows.max() > 25 else None
mask_text = dark.copy()
if arrow_y_rel is not None:
    mask_text[:arrow_y_rel+3, :] = False
ys, xs = np.where(mask_text)
if len(xs):
    tx0 = rb[0]+int(xs.min()); tx1 = rb[0]+int(xs.max())+1
    ty0 = rb[1]+int(ys.min()); ty1 = rb[1]+int(ys.max())+1
    pad = 12
    tx0, ty0 = max(0, tx0-pad), max(0, ty0-pad)
    tx1, ty1 = min(W, tx1+pad), min(H, ty1+pad)
    # per-row background from clean side columns
    src_arr = np.asarray(im).astype(np.int16)
    patch_arr = np.zeros((ty1-ty0, tx1-tx0, 3), dtype=np.uint8)
    for ry in range(ty0, ty1):
        left = src_arr[ry, rb[0]:max(rb[0],tx0-24)]
        right = src_arr[ry, min(rb[1],tx1+24):rb[2]]
        side = np.concatenate([left.reshape(-1,3), right.reshape(-1,3)])
        light = side[side.sum(axis=1) > 330]
        col = np.median(light if len(light) else side, axis=0)
        patch_arr[ry-ty0, :] = col.astype(np.uint8)
    patch = Image.fromarray(patch_arr)
    m = Image.new('L', (tx1-tx0, ty1-ty0), 255).filter(ImageFilter.GaussianBlur(6))
    im.paste(patch, (tx0, ty0), m)
    draw = ImageDraw.Draw(im)
    f = font(70, bold=True)
    txt = '7mm'
    tb = draw.textbbox((0, 0), txt, font=f)
    tw, th = tb[2]-tb[0], tb[3]-tb[1]
    cx, cy = (tx0+tx1)/2, (ty0+ty1)/2
    draw.text((cx-tw/2-tb[0], cy-th/2-tb[1]), txt, font=f, fill=(90, 66, 50))

# ---------- bottom note ----------
bb2_box = (int(W*0.12), int(H*0.88), int(W*0.90), int(H*0.94))
arr2 = np.asarray(im.crop(bb2_box)).astype(np.int16)
dark2 = (arr2.sum(axis=2) < 450)
ys2, xs2 = np.where(dark2)
if len(xs2):
    x0 = bb2_box[0]+int(xs2.min()); x1 = bb2_box[0]+int(xs2.max())+1
    y0 = bb2_box[1]+int(ys2.min()); y1 = bb2_box[1]+int(ys2.max())+1
    pad = 12
    x0, y0 = max(0, x0-pad), max(0, y0-pad)
    x1, y1 = min(W, x1+pad), min(H, y1+pad)
    strip = im.crop((x0, max(0, y0-42), x1, max(0, y0-12)))
    band = strip.resize((x1-x0, y1-y0))
    mm = Image.new('L', (x1-x0, y1-y0), 255).filter(ImageFilter.GaussianBlur(5))
    im.paste(band, (x0, y0), mm)
    draw = ImageDraw.Draw(im)
    f = font(54)
    line = '高23mm × 宽10mm × 深7mm（手工测量略有误差）'
    tb = draw.textbbox((0, 0), line, font=f)
    tw, th = tb[2]-tb[0], tb[3]-tb[1]
    draw.text((W/2-tw/2-tb[0], (y0+y1)/2-th/2-tb[1]), line, font=f, fill=(70, 52, 42))

im.save(os.path.join(base, '06_size_patched.png'))
im.crop((int(W*0.55), int(H*0.62), W, int(H*0.78))).save(r'C:\Users\36092\DoubaoWork\chats\2026-12-06\new-chat\refs\crop_right_fix.png')
im.crop((0, int(H*0.86), W, H)).save(r'C:\Users\36092\DoubaoWork\chats\2026-12-06\new-chat\refs\crop_bottom_fix.png')
print('saved')
