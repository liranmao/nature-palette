"""Nature 顶刊配色：16 组色卡 + 上色和检查工具。

色号从 Nature 开放获取论文（CC BY 4.0）的图面板中取色，出处见每组的 source / doi。
"""
from __future__ import annotations

import colorsys
import os

PALETTES = {
    # key: name, field, base1, base2, accent, source, doi, mood
    "G": dict(field="结构生物学", base1=("银灰", "#C1C3C4"), base2=("钢蓝", "#70A6BB"), accent=("玫红", "#BE4D83"),
              source="Abramson et al., Nature (2024) Fig. 1a,b", doi="10.1038/s41586-024-07487-w", mood="冷静"),
    "P": dict(field="结构预测 · 柱状图", base1=("中灰", "#C3C3C3"), base2=("浅灰", "#E7E8E8"), accent=("晴空蓝", "#9CDCFF"),
              source="Abramson et al., Nature (2024) Fig. 1c", doi="10.1038/s41586-024-07487-w", mood="清爽",
              accent_strong="#1E93D2"),
    "H": dict(field="演化生物学", base1=("青绿", "#2F9783"), base2=("沙金", "#DACBA7"), accent=("酒红", "#6A0C11"),
              source="Stiller et al., Nature (2024) Fig. 1b", doi="10.1038/s41586-024-07323-1", mood="自然"),
    "I": dict(field="植物基因组", base1=("湖蓝", "#509ACE"), base2=("麦黄", "#ECBF59"), accent=("橘红", "#E67A57"),
              source="Zhou et al., Nature (2022) Fig. 1a", doi="10.1038/s41586-022-04808-9", mood="自然"),
    "J": dict(field="生态学 · 地图", base1=("浅灰", "#CBCDCB"), base2=("嫩绿", "#A7D3A3"), accent=("森林绿", "#166A35"),
              source="Mo et al., Nature (2023) Fig. 1b", doi="10.1038/s41586-023-06723-z", mood="自然"),
    "K": dict(field="神经连接组", base1=("纯白", "#FFFFFF"), base2=("翡翠绿", "#4EB68B"), accent=("莓红", "#A41D6B"),
              source="Dorkenwald et al., Nature (2024) Fig. 3b", doi="10.1038/s41586-024-07558-y", mood="清爽"),
    "L": dict(field="神经科学 · 树/网络", base1=("浅灰", "#EAEAEA"), base2=("炭黑", "#454545"), accent=("朱红", "#F04741"),
              source="Schlegel et al., Nature (2024) Fig. 1a", doi="10.1038/s41586-024-07686-5", mood="冷静"),
    "M": dict(field="海洋微生物 · 环形树", base1=("墨黑", "#1A1A1A"), base2=("浅天蓝", "#B0DDF2"), accent=("玫红", "#D94577"),
              source="Paoli et al., Nature (2022) Fig. 3a", doi="10.1038/s41586-022-04862-3", mood="冷静"),
    "N": dict(field="体细胞突变", base1=("青蓝", "#438CA2"), base2=("浅湖青", "#6BC3D0"), accent=("深紫", "#5E3972"),
              source="Cagan et al., Nature (2022) Fig. 1b", doi="10.1038/s41586-022-04618-z", mood="冷静"),
    "O": dict(field="病毒学", base1=("亮蓝", "#1E90FF"), base2=("琥珀黄", "#E59F02"), accent=("正红", "#FF3131"),
              source="Wang et al., Nature (2022) Fig. 1a", doi="10.1038/s41586-022-05053-w", mood="鲜明"),
    "E": dict(field="肿瘤", base1=("雾灰粉", "#DCD5DD"), base2=("深茄紫", "#4F2E6E"), accent=("玫红", "#DE5295"),
              source="Nature (2026) Fig. 2g", doi="10.1038/s41586-026-10469-9", mood="鲜明"),
    "B": dict(field="肿瘤微生物", base1=("石板灰", "#78767E"), base2=("淡雾紫", "#D4D0E4"), accent=("靛紫", "#5D569B"),
              source="Galeano Niño et al., Nature (2022) Fig. 1a", doi="10.1038/s41586-022-05435-0", mood="冷静"),
    "D": dict(field="心脏细胞图谱 · 热图", base1=("长春花蓝", "#7E9FF0"), base2=("蜜桃米", "#F3DBCB"), accent=("珊瑚红", "#E36E5A"),
              source="Kanemaru et al., Nature (2023) Fig. 4b,c", doi="10.1038/s41586-023-06311-1", mood="温柔"),
    "C": dict(field="心脏细胞图谱", base1=("雾粉", "#F3DDE4"), base2=("灰藕紫", "#C5BCC5"), accent=("深梅紫", "#79177D"),
              source="Kanemaru et al., Nature (2023) Fig. 2c–g", doi="10.1038/s41586-023-06311-1", mood="温柔"),
    "A": dict(field="肿瘤微生物 · 散点", base1=("纯白", "#FFFFFF"), base2=("冷雾灰", "#D2D3E6"), accent=("孔雀绿", "#35AEBB"),
              source="Galeano Niño et al., Nature (2022) Fig. 1c", doi="10.1038/s41586-022-05435-0", mood="清爽"),
    "F": dict(field="肾脏细胞图谱", base1=("燕麦米", "#E8E6DF"), base2=("靛紫", "#6053A1"), accent=("陶土红", "#CA6A60"),
              source="Lake et al., Nature (2023) Fig. 3e,f", doi="10.1038/s41586-023-05769-3", mood="温柔"),
}

BY_CHART = {"bar": "P", "heatmap": "D", "tree": "L", "network": "L", "map": "J", "scatter": "A", "umap": "A"}


# ---------- 基础 ----------
def _rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def _hex(rgb):
    return "#" + "".join(f"{round(max(0, min(1, c)) * 255):02X}" for c in rgb)


def get(key):
    """返回 (底色1, 底色2, 强调色) 三个 hex。key 可以是色卡字母或图类型（bar/heatmap/tree/map/scatter）。"""
    p = PALETTES[BY_CHART.get(key, key)]
    return p["base1"][1], p["base2"][1], p["accent"][1]


def _visible_base(key):
    """散点/柱子用的底色：纯白底色画不出来，换成更深的那个底色或浅灰。"""
    b1, b2, _ = get(key)
    def lum(h):
        r, g, b = _rgb(h); return 0.299 * r + 0.587 * g + 0.114 * b
    cands = [c for c in (b1, b2) if lum(c) < 0.93]
    return cands[0] if cands else "#C8C8C8"


def highlight(labels, focus, key="P", other=None):
    """重点类别用强调色，其余用同一个底色。focus 可以是单个标签或列表。"""
    focus = {focus} if isinstance(focus, str) else set(focus)
    p = PALETTES[BY_CHART.get(key, key)]
    ac = p.get("accent_strong", p["accent"][1])
    base = other or _visible_base(key)
    return [ac if l in focus else base for l in labels]


def ramp(key="J", n=256, light="#F2F2F2"):
    """单色相渐变：从浅灰到强调色（或指定色相最深处），用于地图、密度、计数。"""
    from matplotlib.colors import LinearSegmentedColormap
    b1, b2, ac = get(key)
    return LinearSegmentedColormap.from_list(f"ramp_{key}", [light, b2, ac], N=n)


def diverging(key="D", n=256):
    """冷 - 浅 - 暖 发散色阶，用于 z-score 热图。中间用底色2（浅色）。"""
    from matplotlib.colors import LinearSegmentedColormap
    b1, b2, ac = get(key)
    return LinearSegmentedColormap.from_list(f"div_{key}", [b1, b2, ac], N=n)


def shades(hex_color, n=5, lightest=0.82):
    """同一色相的 n 个深浅：从原色向白色混合（不会变艳），类别多又不想加色相时用。"""
    c = _rgb(hex_color)
    if n == 1:
        return [hex_color]
    out = []
    for i in range(n):
        t = lightest * i / (n - 1)
        out.append(_hex(tuple(x + (1 - x) * t for x in c)))
    return out


# ---------- 检查 ----------
def grayscale_check(png, out=None):
    """生成灰度版并和原图并排保存，返回预览图路径。重点在灰度里也要一眼可见。"""
    from PIL import Image
    im = Image.open(png).convert("RGB")
    g = im.convert("L").convert("RGB")
    w, h = im.size
    side = Image.new("RGB", (w * 2 + 20, h), "white")
    side.paste(im, (0, 0)); side.paste(g, (w + 20, 0))
    out = out or os.path.splitext(png)[0] + "_gray_check.png"
    side.save(out)
    return out


def accent_share(png, key=None, hex_color=None, tol=0.12):
    """强调色像素占非白像素的比例（RGB 距离 < tol 视为强调色）。目标 < 5%。"""
    import numpy as np
    from PIL import Image
    if hex_color is None:
        p = PALETTES[BY_CHART.get(key, key)]
        hex_color = p.get("accent_strong", p["accent"][1])
    a = np.asarray(Image.open(png).convert("RGB"), dtype=float) / 255
    ink = (a.min(axis=2) < 0.94)
    d = np.sqrt(((a - np.array(_rgb(hex_color))) ** 2).sum(axis=2))
    hit = (d < tol) & ink
    return float(hit.sum() / max(ink.sum(), 1))


def show_all(out="nature_palettes.png"):
    """16 组色卡总览图。"""
    import matplotlib.pyplot as plt
    plt.rcParams["font.sans-serif"] = ["PingFang SC", "Heiti SC", "Arial Unicode MS", "DejaVu Sans"]
    keys = list(PALETTES)
    fig, axes = plt.subplots(4, 4, figsize=(12, 9))
    for ax, k in zip(axes.flat, keys):
        p = PALETTES[k]
        widths = [0.45, 0.4, 0.15]
        x = 0
        for (nm, hx), w in zip([p["base1"], p["base2"], p["accent"]], widths):
            ax.add_patch(plt.Rectangle((x, 0.3), w, 0.7, color=hx, ec="#00000022", lw=0.5))
            ax.text(x + 0.01, 0.2, f"{nm}\n{hx}", fontsize=7, va="top")
            x += w
        ax.set_title(f"{k} · {p['field']}", fontsize=9, loc="left")
        ax.set_xlim(0, 1); ax.set_ylim(-0.25, 1); ax.axis("off")
    fig.suptitle("Nature 顶刊配色 · 两底色 + 一强调色", fontsize=13)
    fig.tight_layout()
    fig.savefig(out, dpi=200)
    plt.close(fig)
    return out


if __name__ == "__main__":
    for k, p in PALETTES.items():
        print(k, p["field"], *(f"{n} {h}" for n, h in (p["base1"], p["base2"], p["accent"])), sep="  ")
