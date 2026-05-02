import matplotlib


matplotlib.use("Agg")
import matplotlib.pyplot as plt


plt.rcParams["font.sans-serif"] = ["SimHei"]  # 使用黑体
plt.rcParams["axes.unicode_minus"] = False  # 解决负号显示问题
import numpy as np
from pandas import DatetimeIndex, Series


def __plot_perc(
    pe_series: Series, name: str = "", series_type: str = "pe", show_fig=True
):
    if type(pe_series.index) is not DatetimeIndex:
        raise ValueError("index must DatetimeIndex")

    # 创建图形，设置大小
    fig, ax = plt.subplots(figsize=(12, 6))

    # 绘制原始数据
    ax.plot(pe_series, linewidth=1, color="#2E86AB", label="PE Ratio")

    # 计算Y轴的范围
    y_min, y_max = ax.get_ylim()
    # 如果没有数据，设置默认范围，或者从数据中获取
    if y_min == y_max:
        y_min, y_max = 0, 100

    # 定义5个区域的边界（百分比）
    regions = [
        (0, 0.2, "#FFE5E5", "0-20%"),
        (0.2, 0.4, "#FFE5B4", "20-40%"),
        (0.4, 0.6, "#E5FFE5", "40-60%"),
        (0.6, 0.8, "#E5F0FF", "60-80%"),
        (0.8, 1.0, "#F0E5FF", "80-100%"),
    ]

    # 添加5个彩色区域背景
    for low, high, color, label in regions:
        y_low = y_min + low * (y_max - y_min)
        y_high = y_min + high * (y_max - y_min)
        ax.axhspan(y_low, y_high, alpha=0.3, color=color, label=label)

    # 添加水平分隔线（区域边界）
    percentages = [0.2, 0.4, 0.6, 0.8]
    for p in percentages:
        y_line = y_min + p * (y_max - y_min)
        ax.axhline(y=y_line, color="gray", linestyle="--", linewidth=1, alpha=0.5)

    # 美化图表
    ax.set_xlabel("time", fontsize=12, fontweight="bold")
    ax.set_ylabel("PE Ratio", fontsize=12, fontweight="bold")
    ax.set_title(
        f"{name} {series_type} Ratio Trend", fontsize=14, fontweight="bold", pad=20
    )

    # 添加网格
    ax.grid(True, alpha=0.3, linestyle="--", linewidth=0.5)

    # 添加Y轴百分比标签
    # yticks = ax.get_yticks()
    # ytick_labels = [f"{y:.2f}" for y in yticks]
    # ax.set_yticklabels(ytick_labels)

    # 设置X轴标签旋转（如果索引太多）
    plt.xticks(rotation=45, ha="right")

    # 紧凑布局，防止标签被截断
    plt.tight_layout()

    # 显示图形
    if show_fig:
        plt.show()

    return fig, ax


def plot_pe_perc(pe_series: Series, name: str = "", show_fig=True):
    return __plot_perc(pe_series, name, show_fig=show_fig, series_type="pe")


def plot_pb_perc(pe_series: Series, name: str = "", show_fig=True):
    return __plot_perc(pe_series, name, series_type="pb", show_fig=show_fig)
