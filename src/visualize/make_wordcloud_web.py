# 网络公开评论词云：直接用 CPCup-pipeline 里整理好的词频表（B站、虎扑、黑猫投诉，共 802 条定价相关文本）
# 运行：在项目根目录 python src/visualize/make_wordcloud_web.py
import math

import matplotlib.pyplot as plt
import pandas as pd

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei']
SRC = r'D:\项目\CPCup-pipeline-202612\data\creep\词频统计_全部来源.csv'
N = 150
palette = ['#7A5208', '#9C6B12', '#C88A1A', '#E0A526', '#B8860B', '#D9A93A']

df = pd.read_csv(SRC, encoding='utf-8-sig').head(N)
words = list(zip(df['词语'], df['词频']))
mx, mn = words[0][1], words[-1][1]

fig, ax = plt.subplots(figsize=(12, 7.5))
ax.set_xlim(-1, 1); ax.set_ylim(-1, 1); ax.axis('off')
fig.canvas.draw()
r = fig.canvas.get_renderer()
axbb = ax.get_window_extent(renderer=r)
placed = []
for i, (w, c) in enumerate(words):
    size = 9 + 47 * math.sqrt((c - mn) / (mx - mn))
    rot = 90 if (i % 7 == 3 and size < 22) else 0
    color = palette[min(i // 8, 5)] if i < 40 else palette[i % 6]
    for step in range(9000):
        ang = step * 0.27
        rad = 0.0018 * step
        x, y = 0.95 * rad * math.cos(ang), 0.95 * rad * math.sin(ang)
        if abs(x) > 1 or abs(y) > 1:
            break
        t = ax.text(x, y, w, fontsize=size, ha='center', va='center', color=color,
                    fontweight='bold', rotation=rot)
        bb = t.get_window_extent(renderer=r).expanded(1.02, 1.04)
        if axbb.x0 < bb.x0 and bb.x1 < axbb.x1 and axbb.y0 < bb.y0 and bb.y1 < axbb.y1 \
                and not any(bb.overlaps(p) for p in placed):
            placed.append(bb)
            break
        t.remove()
fig.savefig('figures/fig_wordcloud_web.png', dpi=300, bbox_inches='tight')
fig.savefig('figures/fig_wordcloud_web.pdf', bbox_inches='tight')
print('placed', len(placed), 'of', len(words))
