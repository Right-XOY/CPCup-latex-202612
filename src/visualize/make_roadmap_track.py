import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Polygon
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei']
plt.rcParams['axes.unicode_minus'] = False

OUT = r'D:\项目\CPCup-latex-202612\figures\fig_roadmap_track'
DARK, MID, GOLD, PALE, CREAM = '#7A5208', '#B07A12', '#E2A62A', '#F6DFA0', '#FFF8E3'
fig, ax = plt.subplots(figsize=(16, 11))
ax.set_xlim(0, 16); ax.set_ylim(0, 11); ax.axis('off'); ax.set_aspect('equal')

def box(x, y, w, h, fc, ec=None, lw=1.5, r=0.12, z=4):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0,rounding_size={r}',
                                fc=fc, ec=ec or fc, lw=lw, zorder=z))

def txt(x, y, s, size=12, color=DARK, weight='bold', z=6, **kw):
    ax.text(x, y, s, ha='center', va='center', fontsize=size, color=color, weight=weight, zorder=z, **kw)

# 标题条
box(1.2, 10.05, 13.6, 0.7, DARK, r=0.05)
txt(8, 10.4, '“C位”值多少：余票压力下选座溢价接受度研究技术路线', 17, 'white')

# 跑道（左右两段弧）
CY, R = 5.35, 3.55
for cx, a0, a1 in [(4.3, 95, 265), (11.7, -85, 85)]:
    t = np.radians(np.linspace(a0, a1, 300))
    ax.plot(cx + R*np.cos(t), CY + R*np.sin(t), color=PALE, lw=44, solid_capstyle='butt', zorder=1)
    ax.plot(cx + (R-0.33)*np.cos(t), CY + (R-0.33)*np.sin(t), color=GOLD, lw=1.2, ls=(0, (4, 4)), zorder=2)
nodes_l = [(118, '座位'), (148, '余票'), (212, '价梯'), (242, '样本')]
nodes_r = [(62, 'AFT'), (32, '交互'), (-32, '分位'), (-62, '曲面')]
for cx, nodes in [(4.3, nodes_l), (11.7, nodes_r)]:
    for a, s in nodes:
        p = (cx + R*np.cos(np.radians(a)), CY + R*np.sin(np.radians(a)))
        ax.add_patch(Circle(p, 0.42, fc='white', ec=GOLD, lw=2, zorder=3))
        txt(p[0], p[1], s, 11.5, MID)

# 左右胶囊标签
for x, s in [(0.85, '测量\n与\n刻画'), (15.15, '解释\n与\n决策')]:
    box(x-0.75, CY-1.0, 1.5, 2.0, DARK, r=0.5)
    txt(x, CY, s, 16, 'white', linespacing=1.2)

# 顶部与底部的箭头块
def chevron(x, y, w, h, s, right=True, fc=PALE):
    d = 0.3
    pts = [(x, y), (x+w, y), (x+w+d, y+h/2), (x+w, y+h), (x, y+h), (x+d, y+h/2)] if right else \
          [(x+d, y), (x+w+d, y), (x+w, y+h/2), (x+w+d, y+h), (x+d, y+h), (x, y+h/2)]
    ax.add_patch(Polygon(pts, fc=fc, ec=GOLD, lw=1.2, zorder=4))
    txt(x+w/2+d/2, y+h/2, s, 11.5)
chevron(4.15, 8.6, 1.35, 0.72, '可视化\n座位图', False)
chevron(5.75, 8.6, 1.35, 0.72, '三档\n余票压力', False)
txt(5.6, 8.96, '+', 15, GOLD)
chevron(8.9, 8.6, 1.35, 0.72, '680元\n基准价')
chevron(10.5, 8.6, 1.35, 0.72, '双向\n价格阶梯')
txt(10.4, 8.96, '+', 15, GOLD)
chevron(4.6, 1.38, 2.4, 0.72, '1500份有效样本\n操纵检验', False)
chevron(9.0, 1.38, 2.4, 0.72, '需求库存比约束下\n的最优溢价')

# 中央上下箭头
def vbar(y0, y1, s):
    w, hd = 0.95, 0.55
    down = y1 < y0
    tip = y1; base = y1 + hd if down else y1 - hd
    pts = [(8-w/2, y0), (8+w/2, y0), (8+w/2, base), (8+w/2+0.3, base), (8, tip), (8-w/2-0.3, base), (8-w/2, base)]
    ax.add_patch(Polygon(pts, fc='#F3C86A', ec='none', alpha=0.9, zorder=2))
    ym = (y0 + base) / 2
    txt(8, ym, '\n'.join(s), 12, DARK, linespacing=1.05)
vbar(9.75, 5.95, '余票压力情景')
vbar(1.0, 4.75, '消费者特征')

# 核心
box(6.75, CY-0.42, 2.5, 0.84, GOLD, DARK, 2, r=0.08, z=5)
txt(8, CY, 'MAPR 溢价阈值', 16, 'white')

# 上方卡片
def card(x, y, tag, body):
    box(x, y, 1.55, 1.4, 'white', PALE, 1.3)
    box(x+0.18, y+0.88, 1.19, 0.38, MID, r=0.06, z=5)
    txt(x+0.775, y+1.07, tag, 11.5, 'white')
    txt(x+0.775, y+0.42, body, 9.8, '#4A3306', 'normal', linespacing=1.3)
card(4.2, 6.55, '情景实验', '座位图嵌入问卷\n随机分配情景')
card(5.85, 6.55, '数据质控', '筛查无效问卷\n均衡性检验')
card(8.6, 6.55, '区间删失', 'lognormal / Weibull\nAFT一阶段模型')
card(10.25, 6.55, '边际效应', '余票×价格敏感\n交互与异质性')

# 中部横条与小标签
box(2.2, CY-0.3, 3.0, 0.6, CREAM, PALE, 1.2)
txt(3.7, CY, '购买C位 / 购买次位 / 放弃', 10.5, '#4A3306', 'normal')
box(10.8, CY-0.3, 3.0, 0.6, CREAM, PALE, 1.2)
txt(12.3, CY, 'P25 / P50 / P75 + 95%CI', 10.5, '#4A3306', 'normal')
for x, s in [(5.9, 'Turnbull\n曲线'), (10.1, '稳健性\n检验')]:
    box(x-0.55, CY-0.42, 1.1, 0.84, 'white', GOLD, 1.3)
    txt(x, CY, s, 10.5, MID, linespacing=1.1)

# 下方条带
for y, l, r in [(4.05, '删失结构（左 / 区间 / 右）', 'MAPR分位数与置信区间'),
                (3.45, '分位点与右删失比例', '三维阈值曲面（三张）')]:
    box(3.0, y, 3.7, 0.46, 'white', '#C9A24A', 1.1)
    txt(4.85, y+0.23, l, 10.8, '#4A3306', 'normal')
    box(9.3, y, 3.7, 0.46, 'white', '#C9A24A', 1.1)
    txt(11.15, y+0.23, r, 10.8, '#4A3306', 'normal')
txt(4.85, 2.85, '第二至四章：测量 · 刻画', 12, MID, 'bold')
txt(11.15, 2.85, '第五至七章：解释 · 决策', 12, MID, 'bold')
ax.plot([3.2, 6.5], [2.62, 2.62], color=PALE, lw=4); ax.plot([9.5, 12.8], [2.62, 2.62], color=PALE, lw=4)

# 底部结论条
box(1.2, 0.12, 13.6, 0.62, GOLD, DARK, 1.8, r=0.08)
txt(8, 0.43, '第八章  结论与定价建议：平台分层溢价规则 · 行业治理启示 · 研究局限与展望', 13.5, '#3A2A08')

fig.savefig(OUT + '.png', dpi=220, bbox_inches='tight', facecolor='white')
fig.savefig(OUT + '.pdf', bbox_inches='tight', facecolor='white')
print('ok')

