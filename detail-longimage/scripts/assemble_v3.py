from PIL import Image
import numpy as np, os

D = r'C:\Users\36092\DoubaoWork\chats\2026-12-06\new-chat\deliverables'
pages_names = [
    '01_首页_一只小鹿.png', '02_卖点_三步拼装.png', '03_正面_FRONT.png',
    '04_背面_BACK.png', '05_侧面_SIDE.png', '06_尺寸图.png', '07_产品信息.png',
]
W, H = 750, 1000
pages = [np.asarray(Image.open(os.path.join(D, n)).convert('RGB').resize((W, H), Image.LANCZOS)).astype(np.float32) for n in pages_names]

def stitch(pages, blend, special=None):
    # special: dict seam_index -> blend band
    canvas = pages[0].copy()
    for i in range(1, len(pages)):
        b = special.get(i-1, blend) if special else blend
        prev = canvas
        nxt = pages[i]
        tail = prev[-b:]
        head = nxt[:b]
        t = np.linspace(0, 1, b)[:, None, None]
        band = tail*(1-t) + head*t
        canvas = np.vstack([canvas[:-b], band, nxt[b:]])
    return canvas

# seam 5 = 06->07: deeper blend
long_arr = stitch(pages, 70, special={5: 130})
long_img = Image.fromarray(long_arr.clip(0, 255).astype(np.uint8))
long_img.save(os.path.join(D, '小鹿人系列详情长图.png'), quality=92)
print('long size', long_img.size)
