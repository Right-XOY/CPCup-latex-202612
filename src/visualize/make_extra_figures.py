# 补充三张图：技术路线图、开放题词云图、政策与市场背景图
# 运行：在项目根目录 python src/visualize/make_extra_figures.py
import collections
import math
import random

import jieba
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import FancyBboxPatch

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei']
plt.rcParams['axes.unicode_minus'] = False
GOLD, DARK, LIGHT, PALE, INK = '#E0A526', '#9C6B12', '#F6DB8F', '#FFF6DC', '#3A2A10'
OUT = 'figures/'


def save(fig, name):
    fig.savefig(OUT + name + '.png', dpi=300, bbox_inches='tight')
    fig.savefig(OUT + name + '.pdf', bbox_inches='tight')
    plt.close(fig)


def box(ax, x, y, w, h, text, fc, ec, fs=10, bold=False, color=INK):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.02,rounding_size=0.08',
                                fc=fc, ec=ec, lw=1.2))
    ax.text(x + w / 2, y + h / 2, text, ha='center', va='center', fontsize=fs,
            color=color, fontweight='bold' if bold else 'normal', linespacing=1.5)


# ---------- 1 技术路线图（内容照正文 1.4 节与图 fig:roadmap） ----------
stages = [
    ('测量', '第二、三章', ['情景实验与问卷设计', '数据收集、质控与均衡性检验'],
     ['可视化座位图、三档余票压力', '680元基准价、双向价格阶梯', '1500份有效样本、操纵检验']),
    ('刻画', '第四章', ['非参数分布刻画'],
     ['删失结构（左/区间/右）', 'Turnbull生存曲线', '分位点与右删失比例']),
    ('解释', '第五章', ['影响因素与异质性识别'],
     ['区间删失AFT模型', '交互效应与边际效应', '稳健性检验']),
    ('决策', '第六、七章', ['分场景分人群阈值输出', '接受概率与最优溢价模拟'],
     ['MAPR分位数与置信区间', '三维阈值曲面', '需求库存比约束下的最优溢价']),
]
fig, ax = plt.subplots(figsize=(12, 7.2))
ax.set_xlim(0, 12); ax.set_ylim(0, 7.2); ax.axis('off')
colw, gap, x0 = 2.7, 0.27, 0.25
heads = [LIGHT, GOLD, '#C88A1A', DARK]
for k, (st, ch, mains, details) in enumerate(stages):
    x = x0 + k * (colw + gap)
    box(ax, x, 6.15, colw, 0.75, f'{st}\n{ch}', heads[k], DARK, fs=11, bold=True,
        color=INK if k < 2 else 'white')
    for j, m in enumerate(mains):
        box(ax, x + 0.1, 5.2 - j * 0.85, colw - 0.2, 0.7, m, PALE, GOLD, fs=10, bold=True)
    top = 5.2 - (len(mains) - 1) * 0.85 - 0.35
    for j, dtxt in enumerate(details):
        y = top - 0.75 - j * 0.62
        box(ax, x + 0.2, y, colw - 0.4, 0.5, dtxt, 'white', LIGHT, fs=9)
    if k < 3:
        ax.annotate('', xy=(x + colw + gap - 0.02, 6.52), xytext=(x + colw + 0.02, 6.52),
                    arrowprops=dict(arrowstyle='-|>', color=DARK, lw=1.8))
box(ax, x0, 0.25, 4 * colw + 3 * gap, 0.75,
    '第八章  结论与定价建议：平台分层溢价规则 · 行业治理启示 · 研究局限与展望', GOLD, DARK,
    fs=11, bold=True)
ax.annotate('', xy=(6, 1.02), xytext=(6, 1.5), arrowprops=dict(arrowstyle='-|>', color=DARK, lw=1.8))
ax.text(6, 1.58, '研究问题：在什么时机、对什么人、加多少价，溢价才不会把消费者逼走', ha='center',
        fontsize=10, color=DARK)
save(fig, 'fig_roadmap')

# ---------- 2 开放题词云（只用问卷 Q20 放弃原因与 Q26 开放题的真实回答） ----------
d = pd.read_csv('data/raw/ETL分析后数据.csv')
texts = pd.concat([d['q26_text'].astype(str), d['q20_reason'].astype(str)])
texts = texts[~texts.isin(['(空)', 'nan', '', '无'])]
for w in ['C位', '次位', '溢价', '票价']:
    jieba.add_word(w)
stop = set('我 又 就 的 了 和 但 不 想 认为 整体 会 要 坐'.split()) | {'，', ','}
cnt = collections.Counter(w for t in texts for w in jieba.lcut(t) if w.strip() and w not in stop)
words = cnt.most_common(30)
fig, ax = plt.subplots(figsize=(10, 6))
ax.set_xlim(-1, 1); ax.set_ylim(-0.62, 0.62); ax.axis('off')
fig.patch.set_facecolor('white')
mx = words[0][1]
placed = []
rnd = random.Random(7)
palette = [DARK, GOLD, '#C88A1A', '#B8860B', '#D9A93A']
fig.canvas.draw()
r = fig.canvas.get_renderer()
for i, (w, c) in enumerate(words):
    size = 14 + 46 * math.sqrt(c / mx)
    for step in range(4000):
        ang = step * 0.35
        rad = 0.004 * step
        x, y = rad * math.cos(ang), 0.55 * rad * math.sin(ang)
        t = ax.text(x, y, w, fontsize=size, ha='center', va='center', color=palette[i % 5],
                    fontweight='bold')
        bb = t.get_window_extent(renderer=r).expanded(1.04, 1.08)
        axbb = ax.get_window_extent(renderer=r)
        if bb.x0 > axbb.x0 and bb.x1 < axbb.x1 and bb.y0 > axbb.y0 and bb.y1 < axbb.y1 \
                and not any(bb.overlaps(p) for p in placed):
            placed.append(bb)
            break
        t.remove()
save(fig, 'fig_wordcloud')
pd.DataFrame(words, columns=['词', '频次']).to_csv(OUT + 'fig_wordcloud_词频.csv', index=False, encoding='utf-8-sig')

# ---------- 3 政策与市场背景（只用正文 1.1 节已引用的文件与数字） ----------
fig, ax = plt.subplots(figsize=(11, 4.6))
ax.set_xlim(0, 11); ax.set_ylim(0, 4.6); ax.axis('off')
ax.plot([0.6, 10.4], [2.3, 2.3], color=GOLD, lw=4, solid_capstyle='round')
items = [
    (2.0, '2023年', '文化和旅游部、公安部', '《关于进一步加强大型营业性演出活动\n规范管理促进演出市场健康有序发展的通知》',
     '实名购票、实名入场\n建立梯次退票机制\n公开销售门票不低于核准观众数的85%', True),
    (5.5, '2024年8月', '国务院', '《关于促进服务消费高质量发展的意见》\n（国发〔2024〕18号）',
     '扩大文化演出市场供给\n提高审批效率、增加演出场次', False),
    (9.0, '2025年', '中国演出行业协会', '全国演出市场简报 / 现场音乐演出市场分析报告',
     '大型演唱会票房295.58亿元\n同比增长13.7%\n观演人次近3800万', True),
]
for x, yr, org, doc, pts, up in items:
    ax.scatter([x], [2.3], s=260, color=DARK, zorder=3, edgecolor='white', lw=2)
    ax.text(x, 2.3 + (-0.42 if up else 0.42), yr, ha='center', va='center', fontsize=11,
            fontweight='bold', color=DARK)
    yb = 2.85 if up else 0.15
    box(ax, x - 1.6, yb, 3.2, 1.6, f'{org}\n{doc}', PALE, GOLD, fs=8.5, bold=True)
    yc = 0.15 if up else 2.85
    box(ax, x - 1.45, yc + 0.15, 2.9, 1.3, pts, 'white', LIGHT, fs=9)
save(fig, 'fig_policy_timeline')
print('ok', words[:10])
