from PIL import Image, ImageFilter
import numpy as np, os

D = r'C:\Users\36092\DoubaoWork\chats\2026-12-06\new-chat\deliverables'
im = Image.open(os.path.join(D, '06_尺寸图.png')).convert('RGB')
arr = np.asarray(im).astype(np.float32)
H, W = arr.shape[:2]
base = arr.copy()

boxes = [(290, 690, 415, 725), (500, 708, 535, 740), (260, 800, 500, 842)]
for (x0,y0,x1,y1) in boxes:
    for y in range(y0,y1):
        arr[y, x0:x1] = (base[y,12]+base[y,W-13])/2

mask = np.zeros((H,W), np.float32)
for (x0,y0,x1,y1) in boxes:
    mask[y0:y1, x0:x1] = 1
ma = np.asarray(Image.fromarray((mask*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(8))).astype(np.float32)/255
arr = base*(1-ma[:,:,None]) + arr*ma[:,:,None]
Image.fromarray(arr.clip(0,255).astype(np.uint8)).save(os.path.join(D,'06_尺寸图.png'))
chk = np.asarray(Image.open(os.path.join(D,'06_尺寸图.png')).convert('RGB')).astype(int)
print('remnant 7 zone dark:', (chk[740:758,500:590].sum(2)<560).sum())
print('label ghost dark:', (chk[800:842,260:500].sum(2)<560).sum())
