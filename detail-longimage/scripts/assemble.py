from PIL import Image
import numpy as np
import os

out = r'C:\Users\36092\DoubaoWork\chats\2026-12-06\new-chat\output'
final = r'C:\Users\36092\DoubaoWork\chats\2026-12-06\new-chat\deliverables'
os.makedirs(final, exist_ok=True)

sources = [
    ('01_home.png', '01_首页_一只小鹿.png'),
    ('02_steps_v2.png', '02_卖点_三步拼装.png'),
    ('03_front.png', '03_正面_FRONT.png'),
    ('04_back.png', '04_背面_BACK.png'),
    ('05_side.png', '05_侧面_SIDE.png'),
    ('06_size_patched.png', '06_尺寸图.png'),
    ('07_info.png', '07_产品信息.png'),
]

W, H = 750, 1000
BASE = (246, 238, 219)
TOP_BAND, BOT_BAND = 56, 72
VEIL = 0.86

def edge_veil(im):
    a = np.asarray(im).astype(np.float32)
    alpha = np.zeros((H, W), dtype=np.float32)
    for y in range(TOP_BAND):
        alpha[y, :] = VEIL * (1 - y / TOP_BAND)
    for y in range(BOT_BAND):
        alpha[H-1-y, :] = VEIL * (1 - y / BOT_BAND)
    alpha = alpha[:, :, None]
    base = np.array(BASE, dtype=np.float32)
    out = a * (1 - alpha) + base * alpha
    return Image.fromarray(out.clip(0, 255).astype(np.uint8))

resized = []
for src, dst in sources:
    im = Image.open(os.path.join(out, src)).convert('RGB').resize((W, H), Image.LANCZOS)
    im = edge_veil(im)
    im.save(os.path.join(final, dst), quality=92)
    resized.append((dst, im))

# edge color report
print('slice, topRGB, bottomRGB, leftRGB, rightRGB')
for name, im in resized:
    a = np.asarray(im).astype(np.int16)
    top = a[:18].reshape(-1,3).mean(axis=0)
    bot = a[-18:].reshape(-1,3).mean(axis=0)
    lef = a[:, :18].reshape(-1,3).mean(axis=0)
    rig = a[:, -18:].reshape(-1,3).mean(axis=0)
    fmt = lambda v: '(%3.0f,%3.0f,%3.0f)' % (v[0], v[1], v[2])
    print(f'{name}  top {fmt(top)}  bot {fmt(bot)}  left {fmt(lef)}  right {fmt(rig)}')

# stitch long image
long = Image.new('RGB', (W, H*len(resized)))
for i, (_, im) in enumerate(resized):
    long.paste(im, (0, i*H))
long.save(os.path.join(final, '小鹿人系列详情长图.png'), quality=92)
print('long size', long.size)
