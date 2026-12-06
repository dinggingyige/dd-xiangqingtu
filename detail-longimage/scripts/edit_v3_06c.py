from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, os

D = r'C:\Users\36092\DoubaoWork\chats\2026-12-06\new-chat\deliverables'
im = Image.open(os.path.join(D, '06_尺寸图.png')).convert('RGB')
arr = np.asarray(im).astype(np.float32)
H, W = arr.shape[:2]
base = arr.copy()

# capture left 10mm patch before erasing
left_patch = im.crop((188, 716, 268, 746))

def row_fill(box):
    x0, y0, x1, y1 = box
    for y in range(y0, y1):
        arr[y, x0:x1] = (base[y, 12] + base[y, W-13]) / 2

row_fill((100, 888, 650, 948))   # old caption
row_fill((480, 732, 615, 778))  # garbled right label
row_fill((295, 700, 415, 725))  # center arc remnant

im = Image.fromarray(arr.clip(0, 255).astype(np.uint8))

# stamp clean left-style 10mm onto right, centered under right deer
mask = Image.new('L', left_patch.size, 255).filter(ImageFilter.GaussianBlur(3))
im.paste(left_patch, (502, 716), mask)

d = ImageDraw.Draw(im)
FONT = ImageFont.truetype(r'C:\Windows\Fonts\msyh.ttc', 22)
TXT = (96, 72, 58)
cap = '高23mm × 宽10mm × 深7mm（手工测量略有误差）'
tw = d.textlength(cap, font=FONT)
d.text(((W - tw) / 2, 846), cap, font=FONT, fill=TXT)

im.save(os.path.join(D, '06_尺寸图.png'))
print('saved 06')
