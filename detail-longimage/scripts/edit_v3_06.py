from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, os

D = r'C:\Users\36092\DoubaoWork\chats\2026-12-06\new-chat\deliverables'
im = Image.open(os.path.join(D, '06_尺寸图.png')).convert('RGB')
arr = np.asarray(im).astype(np.float32)
H, W = arr.shape[:2]
base = arr.copy()

def erase(box, feather=12):
    x0, y0, x1, y1 = box
    for y in range(y0, y1):
        c = (base[y, 12] + base[y, W-13]) / 2
        arr[y, x0:x1] = c

erase((285, 585, 460, 730))   # coin
erase((360, 725, 390, 800))   # stem
erase((260, 790, 500, 845))  # 约1元硬币大小
erase((525, 710, 630, 755))  # old 7mm
erase((400, 590, 480, 710))  # stray fragment

# feather the erased edges
mask = np.zeros((H, W), dtype=np.float32)
for (x0, y0, x1, y1) in [(285,585,460,730),(360,725,390,800),(260,790,500,845),(525,710,630,755),(400,590,480,710)]:
    mask[y0:y1, x0:x1] = 1
mask_img = Image.fromarray((mask*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(feather if False else 10))
ma = np.asarray(mask_img).astype(np.float32)/255
arr = base*(1-ma[:,:,None]) + arr*ma[:,:,None]

im = Image.fromarray(arr.clip(0,255).astype(np.uint8))
d = ImageDraw.Draw(im)
LINE = (122, 92, 66)
vx = 635
d.line([(vx, 330),(vx, 710)], fill=LINE, width=2)
d.line([(vx-14, 330),(vx, 330)], fill=LINE, width=2)
d.line([(vx-14, 710),(vx, 710)], fill=LINE, width=2)
hy = 725
d.line([(470, hy),(615, hy)], fill=LINE, width=2)
d.line([(470, hy),(470, hy-12)], fill=LINE, width=2)
d.line([(615, hy),(615, hy-12)], fill=LINE, width=2)

FONT = ImageFont.truetype(r'C:\Windows\Fonts\msyh.ttc', 22)
TXT = (107, 68, 38)
d.text((648, 505), '23mm', font=FONT, fill=TXT)
tw = d.textlength('10mm', font=FONT)
d.text(((470+615)/2 - tw/2, 742), '10mm', font=FONT, fill=TXT)

im.save(os.path.join(D, '06_尺寸图.png'))

# verify residual dark pixels
chk = np.asarray(im).astype(int)
dark = chk.sum(2) < 560
print('label zone dark:', dark[805:840,280:475].sum())
print('saved 06')
