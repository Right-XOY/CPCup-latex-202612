# 座椅形状词云：同一份网络评论词频表，词排进一把剧场座椅的轮廓里（呼应“C位”）
# 运行：在项目根目录 python src/visualize/make_wordcloud_seat.py
import math
import random

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from PIL import Image, ImageDraw

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei']
SRC = r'D:\项目\CPCup-pipeline-202612\data\creep\词频统计_全部来源.csv'
N = 220
palette = ['#7A5208', '#9C6B12', '#C88A1A', '#E0A526', '#B8860B', '#D9A93A']

# ---- 座椅轮廓掩码（像素坐标，原点左上） ----
W = H = 1000
mask_img = Image.new('L', (W, H), 0)
g = ImageDraw.Draw(mask_img)
g.rounded_rectangle([250, 60, 750, 520], radius=110, fill=255)    # 椅背
g.rounded_rectangle([190, 540, 810, 700], radius=60, fill=255)    # 坐垫
g.rounded_rectangle([110, 380, 210, 720], radius=40, fill=255)    # 左扶手
g.rounded_rectangle([790, 380, 890, 720], radius=40, fill=255)    # 右扶手
g.rectangle([250, 700, 330, 930], fill=255)                       # 左腿
g.rectangle([670, 700, 750, 930], fill=255)                       # 右腿
g.rectangle([250, 860, 750, 930], fill=255)                       # 底座横梁
mask = np.asarray(mask_img) > 0
inside = np.argwhere(mask)

df = pd.read_csv(SRC, encoding='utf-8-sig').head(N)
words = list(zip(df['词语'], df['词频']))
mx, mn = words[0][1], words[-1][1]

fig = plt.figure(figsize=(10, 10), dpi=100)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis('off')
fig.canvas.draw()
r = fig.canvas.get_renderer()
occ = np.zeros_like(mask)
rnd = random.Random(11)
placed = 0
for i, (w, c) in enumerate(words):
    size = 7 + 43 * math.sqrt((c - mn) / (mx - mn))
    color = palette[min(i // 10, 5)] if i < 50 else palette[i % 6]
    for _ in range(1500):
        py, px = inside[rnd.randrange(len(inside))]
        rot = 90 if (i > 30 and rnd.random() < 0.2) else 0
        t = ax.text(px, py, w, fontsize=size, ha='center', va='center', color=color,
                    fontweight='bold', rotation=rot)
        bb = t.get_window_extent(renderer=r)
        x0, x1 = int(bb.x0) - 1, int(math.ceil(bb.x1)) + 1
        y0, y1 = H - int(math.ceil(bb.y1)) - 1, H - int(bb.y0) + 1
        if x0 >= 0 and y0 >= 0 and x1 < W and y1 < H \
                and mask[y0:y1, x0:x1].all() and not occ[y0:y1, x0:x1].any():
            occ[y0:y1, x0:x1] = True
            placed += 1
            break
        t.remove()
    if size < 9 and placed > 180:
        break
fig.savefig('figures/fig_wordcloud_seat.png', dpi=300)
fig.savefig('figures/fig_wordcloud_seat.pdf')
print('placed', placed, 'of', len(words))
