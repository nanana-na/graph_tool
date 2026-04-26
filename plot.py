import pandas as pd
import matplotlib.pyplot as plt
import yaml
import os
import numpy as np

# ===== config読み込み =====
with open("config.yaml", "r", encoding="utf-8") as f:
    config = yaml.safe_load(f)

# ===== データ読み込み =====
csv_file = config["data"]["file"]
df = pd.read_csv(csv_file)

x_col = config["data"]["x_column"]
x = df[x_col]

# ===== フォント =====
plt.rcParams["font.family"] = config["font"]["family"]

# ===== 描画 =====
fig, ax = plt.subplots(figsize=config["figure"]["size"])

for line in config["lines"]:
    y_col = line["column"]

    if y_col not in df.columns:
        print(f"Warning: {y_col} not found in CSV")
        continue

    ax.plot(
        x,
        df[y_col],
        label=line.get("label", y_col),
        color=line.get("color", None),
        linestyle=line.get("linestyle", "-"),
        marker=line.get("marker", "") or None,
        linewidth=line.get("linewidth", 2),
        markersize=line.get("markersize", 5),
        markevery=line.get("markevery", None)
    )

# ===== タイトル =====
if "title" in config["figure"]:
    ax.set_title(
        config["figure"]["title"],
        fontsize=config["figure"].get("title_fontsize", 16)
    )

# ===== 軸 =====
ax.set_xlim(config["axes"]["xlim"])
ax.set_ylim(config["axes"]["ylim"])

ax.set_xlabel(config["axes"]["xlabel"], fontsize=config["axes"]["xlabel_fontsize"])
ax.set_ylabel(config["axes"]["ylabel"], fontsize=config["axes"]["ylabel_fontsize"])

# ===== 目盛り =====
axes_cfg = config["axes"]

if "xticks_interval" in axes_cfg:
    xmin, xmax = axes_cfg["xlim"]
    ax.set_xticks(np.arange(xmin, xmax + 1e-9, axes_cfg["xticks_interval"]))

if "yticks_interval" in axes_cfg:
    ymin, ymax = axes_cfg["ylim"]
    ax.set_yticks(np.arange(ymin, ymax + 1e-9, axes_cfg["yticks_interval"]))

# ===== マージン =====
margin = axes_cfg.get("margin", {})
ax.margins(x=margin.get("x", 0), y=margin.get("y", 0))

# ===== 目盛り見た目 =====
tick_cfg = config["ticks"]
ax.tick_params(
    direction=tick_cfg["direction"],
    length=tick_cfg["length"],
    width=tick_cfg["width"],
    labelsize=tick_cfg["labelsize"]
)

# ===== グリッド =====
grid_cfg = config.get("grid", {})

if grid_cfg.get("enable", False):
    ax.grid(
        True,
        axis=grid_cfg.get("axis", "both"),
        linestyle=grid_cfg.get("linestyle", "-"),
        linewidth=grid_cfg.get("linewidth", 0.8),
        color=grid_cfg.get("color", "gray"),
        alpha=grid_cfg.get("alpha", 1.0)
    )

# ===== 凡例 =====
if config["legend"]["show"]:
    leg = config["legend"]
    ax.legend(
        loc=leg["loc"],
        bbox_to_anchor=tuple(leg["bbox_to_anchor"]),
        ncol=leg["ncol"],
        frameon=leg["frameon"],
        fontsize=leg["fontsize"]
    )

# ===== レイアウト =====
layout = config["layout"]
if layout["tight"]:
    plt.tight_layout(rect=layout["rect"], pad=layout.get("pad", 1.08))

# ===== 保存 =====
save_cfg = config["figure"].get("save", {})
if save_cfg.get("enable", False):
    os.makedirs(save_cfg["directory"], exist_ok=True)
    path = os.path.join(save_cfg["directory"], save_cfg["filename"])
    plt.savefig(path, dpi=config["figure"]["dpi"])
    print(f"Saved: {path}")

plt.show()