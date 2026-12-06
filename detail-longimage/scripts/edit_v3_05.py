from PIL import Image, ImageDraw, ImageFilter
import numpy as np, os

D = r'C:\Users\36092\DoubaoWork\chats\2026-12-06\new-chat\deliverables'
im04 = Image.open(os.path.join(D, '04_背面_BACK.png')).convert('RGB')
im05 = Image.open(os.path.join(D, '05_侧面_SIDE.png')).convert('RGB')
W, H = im05.size
BASE = (246, 238, 219)

# sample 05 bg near a plain area
bg_sample = np.asarray(im05)[120, 30].astype(int)
print('bg sample', bg_sample)

def stamp_motif(dst, src_box, dst_box):
    patch = im04.crop(src_box).resize((dst_box[2]-dst_box[0], dst_box[3]-dst_box[1]), Image.LANCZOS)
    pa = np.asarray(patch).astype(np.float32)
    lum = pa.mean(axis=2)
    alpha = np.clip((215 - lum) / 70, 0, 1) * 255
    # soft edges
    am = Image.fromarray(alpha.astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
    dst.paste(patch, (dst_box[0], dst_box[1]), am)

def erase_box(dst, box):
    d = ImageDraw.Draw(dst)
    d.rectangle(box, fill=tuple(bg_sample))

# erase old plain heads, then stamp hooded deer line art
erase_box(im05, (70, 42, 205, 175))
erase_box(im05, (545, 42, 680, 175))
stamp_motif(im05, (55, 40, 180, 175),  (78, 48, 198, 168))
stamp_motif(im05, (570, 40, 695, 175), (552, 48, 672, 168))

# round top corners of scene block
arr = np.asarray(im05).astype(np.float32)
panel_top = 205
R = 50
keep = np.ones((H, W), dtype=np.float32)
yy, xx = np.mgrid[0:H, 0:W]
d_tl = np.sqrt((xx-R)**2 + (yy-(panel_top+R))**2)
keep[(xx < R) & (yy < panel_top+R) & (d_tl > R)] = 0
d_tr = np.sqrt((xx-(W-R))**2 + (yy-(panel_top+R))**2)
keep[(xx > W-R) & (yy < panel_top+R) & (d_tr > R)] = 0
keep_img = Image.fromarray((keep*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10))
keep_a = np.asarray(keep_img).astype(np.float32)/255
base = np.array(BASE, dtype=np.float32)
out = arr*keep_a[:,:,None] + base*(1-keep_a[:,:,None])
im05 = Image.fromarray(out.clip(0,255).astype(np.uint8))
im05.save(os.path.join(D, '05_侧面_SIDE.png'))
print('saved 05')
