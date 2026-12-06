from PIL import Image
import numpy as np
import os

BASE_DIR = r'C:\Users\36092\DoubaoWork\chats\2026-12-06\new-chat'
OLD = os.path.join(BASE_DIR, 'deliverables')
NEW = os.path.join(BASE_DIR, 'output_v2')
OUT = os.path.join(BASE_DIR, 'deliverables')
os.makedirs(OUT, exist_ok=True)

W, H = 750, 1000
BASE = (246, 238, 219)
TOP_BAND, BOT_BAND = 64, 72
SIDE_BAND = 16
VEIL_TOP, VEIL_BOT = 0.8, 0.85
BLEND = 70

# (source path, deliverable page name)
sources = [
    (os.path.join(OLD, '01_首页_一只小鹿.png'), '01_首页_一只小鹿.png'),
    (os.path.join(OLD, '02_卖点_三步拼装.png'), '02_卖点_三步拼装.png'),
    (os.path.join(NEW, '03_front_v2.png'),       '03_正面_FRONT.png'),
    (os.path.join(NEW, '04_back_v2.png'),       '04_背面_BACK.png'),
    (os.path.join(NEW, '05_side_v2b.png'),       '05_侧面_SIDE.png'),
    (os.path.join(OLD, '06_尺寸图.png'),          '06_尺寸图.png'),
    (os.path.join(OLD, '07_产品信息.png'),        '07_产品信息.png'),
]

def edge_veil(im):
    a = np.asarray(im).astype(np.float32)
    alpha = np.zeros((H, W), dtype=np.float32)
    for y in range(TOP_BAND):
        alpha[y, :] = VEIL_TOP * (1 - y / TOP_BAND)
    for y in range(BOT_BAND):
        alpha[H-1-y, :] = VEIL_BOT * (1 - y / BOT_BAND)
    for x in range(SIDE_BAND):
        alpha[:, :x] = np.maximum(alpha[:, :x], 0.5 * (1 - x / SIDE_BAND))
        alpha[:, W-1-x] = np.maximum(alpha[:, W-1-x], 0.5 * (1 - x / SIDE_BAND))
    alpha = alpha[:, :, None]
    base = np.array(BASE, dtype=np.float32)
    out = a * (1 - alpha) + base * alpha
    return Image.fromarray(out.clip(0, 255).astype(np.uint8))

pages = []
for src, name in sources:
    im = Image.open(src).convert('RGB').resize((W, H), Image.LANCZOS)
    im = edge_veil(im)
    im.save(os.path.join(OUT, name))
    pages.append(np.asarray(im).astype(np.float32))
    print('page', name, im.size)

# stitch with crossfaded seam bands
long_h = H * len(pages) - BLEND * (len(pages) - 1)
canvas = pages[0].copy()
for i in range(1, len(pages)):
    prev = canvas
    nxt = pages[i]
    tail = prev[-BLEND:]
    head = nxt[:BLEND]
    t = np.linspace(0, 1, BLEND)[:, None, None]
    band = tail * (1 - t) + head * t
    # replace tail, append rest of next
    canvas = np.vstack([canvas[:-BLEND], band, nxt[BLEND:]])

long_img = Image.fromarray(canvas.clip(0, 255).astype(np.uint8))
long_img.save(os.path.join(OUT, '小鹿人系列详情长图.png'), quality=92)
print('long size', long_img.size)

# edge color report
for (src, name), p in zip(sources, pages):
    top = p[:18].reshape(-1,3).mean(axis=0)
    bot = p[-18:].reshape(-1,3).mean(axis=0)
    f = lambda v: '(%3.0f,%3.0f,%3.0f)' % (v[0], v[1], v[2])
    print(name, 'top', f(top), 'bot', f(bot))
