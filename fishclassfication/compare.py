# -*- coding: utf-8 -*-

import pandas as pd
import matplotlib.pyplot as plt

# 三个模型的 results.csv 路径（按你的实际情况修改）
files = {
    "YOLOv8-Baseline": r"D:\xianyu\fishclassfication\runs\detect\train4/results.csv",
    "YOLOv8-SmallOB": r"D:\xianyu\fishclassfication\runs\detect\train5/results.csv",
    "YOLOv8-C2f_DWR": r"D:\xianyu\fishclassfication\runs\detect\train6/results.csv"
}

# 想要对比的指标
metrics = {
    "metrics/mAP50(B)": "mAP@50",
    "metrics/precision(B)": "Precision",
    "metrics/recall(B)": "Recall"
}

for key, name in metrics.items():
    plt.figure(figsize=(8,5))
    for model_name, file in files.items():
        df = pd.read_csv(file)
        plt.plot(df["epoch"], df[key], label=model_name, linewidth=2)
    plt.xlabel("Epoch", fontsize=12)
    plt.ylabel(name, fontsize=12)
    plt.title(f"{name} Comparison", fontsize=14)
    plt.legend(loc="lower right", fontsize=10)  # 图例
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.show()
