import pandas as pd
import matplotlib.pyplot as plt
import yaml
import os
import numpy as np

# ============================================
# config読み込み
# ============================================

with open("config.yaml", "r", encoding="utf-8") as f:
    config = yaml.safe_load(f)

# ============================================
# データ読み込み
# ============================================

df = pd.read_csv(config["data"]["file"])

x_col = config["data"]["columns"]["x"]
y_cols = config["data"]["columns"]["y"]
y_labels = config["data"]["labels"]["y"]

x = df[x_col]

# ============================================
# グラフ設定
# ============================================

graph = config["graph"]

fs = graph["fontsize"]

plt.rcParams["font.family"] = graph["fontfamily"]

# ============================================
# Figure
# ============================================

fig, ax = plt.subplots(
    figsize=config["figure"]["size"],
    dpi=config["figure"]["dpi"]
)

# ============================================
# 描画
# ============================================

common = config["line_common"]

for i, y_col in enumerate(y_cols):

    if y_col not in df.columns:
        print(f"Warning: {y_col} not found")
        continue

    style = config["lines"][i]

    ax.plot(
        x,
        df[y_col],

        label=y_labels[i],

        color=style.get("color"),
        linestyle=style.get("linestyle", "-"),
        marker=style.get("marker", "") or None,

        linewidth=common["linewidth"],
        markersize=common["markersize"],
        markevery=common["markevery"]
    )

# ============================================
# タイトル
# ============================================

title = graph.get("title")

if title:
    ax.set_title(
        title,
        fontsize=fs["title"]
    )

# ============================================
# 軸
# ============================================

ax.set_xlim(graph["xlim"])
ax.set_ylim(graph["ylim"])

ax.set_xlabel(
    graph["xlabel"],
    fontsize=fs["label"]
)

ax.set_ylabel(
    graph["ylabel"],
    fontsize=fs["label"]
)

# ============================================
# 目盛り
# ============================================

ticks = config["ticks"]

xmin, xmax = graph["xlim"]
ymin, ymax = graph["ylim"]

ax.set_xticks(
    np.arange(
        xmin,
        xmax + 1e-9,
        ticks["x_interval"]
    )
)

ax.set_yticks(
    np.arange(
        ymin,
        ymax + 1e-9,
        ticks["y_interval"]
    )
)

ax.tick_params(
    direction=ticks["direction"],
    length=ticks["length"],
    width=ticks["width"],
    labelsize=fs["tick"]
)

# ============================================
# グリッド
# ============================================

grid = config["grid"]

if grid["enable"]:

    ax.grid(
        True,

        axis=grid["axis"],

        linestyle=grid["linestyle"],
        linewidth=grid["linewidth"],

        color=grid["color"],
        alpha=grid["alpha"]
    )

# ============================================
# 凡例
# ============================================

legend = config["legend"]

if legend["show"]:

    ax.legend(
        loc=legend["loc"],

        bbox_to_anchor=tuple(
            legend["bbox_to_anchor"]
        ),

        ncol=legend["ncol"],

        frameon=legend["frameon"],

        fontsize=fs["legend"]
    )

# ============================================
# レイアウト
# ============================================

layout = config["layout"]

if layout["tight"]:

    plt.tight_layout(
        rect=layout["rect"],
        pad=layout["pad"]
    )

# ============================================
# 保存
# ============================================

save = config["save"]

if save["enable"]:

    os.makedirs(
        save["directory"],
        exist_ok=True
    )

    path = os.path.join(
        save["directory"],
        save["filename"]
    )

    plt.savefig(path)

    print(f"Saved: {path}")

# ============================================
# 表示
# ============================================

plt.show()