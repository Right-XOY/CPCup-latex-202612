# 打call人形词云：同一份网络评论词频表，词排进一个双手举荧光棒打call的人形轮廓
# 运行：在项目根目录 python src/visualize/make_wordcloud_cheer.py
import math
import random

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from PIL import Image, ImageDraw

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei']
SRC = r'D:\项目\CPCup-pipeline-202612\data\creep\词频统计_全部来源.csv'
N = 300
palette = ['#7A5208', '#9C6B12', '#C88A1A', '#E0A526', '#B8860B', '#D9A93A']

# ---- 人形轮廓（像素坐标，原点左上）：头、躯干、上举的双臂、荧光棒、双腿 ----
W, H = 1000, 1200


def limb(g, p, q, w):
    g.line([p, q], fill=255, width=w)
    for c in (p, q):
        g.ellipse([c[0] - w / 2, c[1] - w / 2, c[0] + w / 2, c[1] + w / 2], fill=255)


body = Image.new('L', (W, H), 0)
g = ImageDraw.Draw(body)
g.ellipse([410, 250, 590, 440], fill=255)                          # 头
g.rounded_rectangle([360, 460, 640, 800], radius=70, fill=255)    # 躯干
limb(g, (390, 500), (250, 330), 95)                                # 左上臂
limb(g, (250, 330), (190, 150), 85)                                # 左前臂
limb(g, (610, 500), (750, 330), 95)                                # 右上臂
limb(g, (750, 330), (810, 150), 85)                                # 右前臂
limb(g, (420, 780), (360, 1130), 110)                              # 左腿
limb(g, (580, 780), (640, 1130), 110)                              # 右腿
stick = Image.new('L', (W, H), 0)
s = ImageDraw.Draw(stick)
limb(s, (180, 140), (110, 20), 46)                                 # 左荧光棒
limb(s, (820, 140), (890, 20), 46)                                 # 右荧光棒
body_m = np.asarray(body) > 0
stick_m = np.asarray(stick) > 0
mask = body_m | stick_m

df = pd.read_csv(SRC, encoding='utf-8-sig').head(N)
words = list(zip(df['词语'], df['词频']))
mx, mn = words[0][1], words[-1][1]

fig = plt.figure(figsize=(10, 12), dpi=100)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis('off')
# 淡金色人形底和描边，让轮廓一眼可辨；荧光棒用更亮的金色
ax.imshow(np.dstack([np.full((H, W), 1.0), np.full((H, W), 0.93), np.full((H, W), 0.74),
                     body_m * 0.45]), extent=(0, W, H, 0), zorder=0)
ax.imshow(np.dstack([np.full((H, W), 1.0), np.full((H, W), 0.78), np.full((H, W), 0.2),
                     stick_m * 0.85]), extent=(0, W, H, 0), zorder=0)
ax.contour(np.arange(W), np.arange(H), mask.astype(float), levels=[0.5], colors=['#C88A1A'],
           linewidths=1.4, zorder=1)
fig.canvas.draw()
r = fig.canvas.get_renderer()
occ = np.zeros_like(mask)
inside = np.argwhere(body_m)
rnd = random.Random(11)
placed = 0
for i, (w, c) in enumerate(words):
    size = 6 + 40 * math.sqrt((c - mn) / (mx - mn))
    color = palette[min(i // 10, 5)] if i < 50 else palette[i % 6]
    tries = 1500 if size > 10 else 600
    for _ in range(tries):
        py, px = inside[rnd.randrange(len(inside))]
        rot = 90 if (i > 25 and rnd.random() < 0.25) else 0
        t = ax.text(px, py, w, fontsize=size, ha='center', va='center', color=color,
                    fontweight='bold', rotation=rot, zorder=2)
        bb = t.get_window_extent(renderer=r)
        x0, x1 = int(bb.x0) - 1, int(math.ceil(bb.x1)) + 1
        y0, y1 = H - int(math.ceil(bb.y1)) - 1, H - int(bb.y0) + 1
        if x0 >= 0 and y0 >= 0 and x1 < W and y1 < H \
                and body_m[y0:y1, x0:x1].all() and not occ[y0:y1, x0:x1].any():
            occ[y0:y1, x0:x1] = True
            placed += 1
            break
        t.remove()
fig.savefig('figures/fig_wordcloud_cheer.png', dpi=300)
fig.savefig('figures/fig_wordcloud_cheer.pdf')
print('placed', placed, 'of', len(words))
