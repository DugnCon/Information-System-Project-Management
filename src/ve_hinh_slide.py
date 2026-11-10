"""Hình phụ cho slide: quy trình nghiên cứu của bài báo và so sánh giá trị t."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import FancyBboxPatch

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "slides" / "hinh"
TAB = ROOT / "results" / "tables"


def hop(ax, x, y, w, h, chu, nen, co=9.5, dam=False):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.02,rounding_size=0.12",
                                fc=nen, ec="#5b8fd1", lw=1.0, zorder=2))
    ax.text(x, y, chu, ha="center", va="center", fontsize=co, weight="bold" if dam else "normal",
            zorder=3, linespacing=1.2)


def mui(ax, x0, y0, x1, y1):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle="-|>", color="#3f6fb5", lw=1.2, shrinkA=0, shrinkB=0, mutation_scale=10))


def quy_trinh():
    fig, ax = plt.subplots(figsize=(7.2, 4.6))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 7.6)
    ax.axis("off")
    w, h = 3.7, 1.15
    xs = [2.0, 6.0, 10.0]
    hang1 = [("Tổng quan tài liệu\n106 bài → 61 yếu tố", "#dae3f3"),
             ("Khảo sát thử\n+ 4 chuyên gia → 51 yếu tố", "#dae3f3"),
             ("Khảo sát chính thức\n314 phiếu (3 bên)", "#dae3f3")]
    hang2 = [("Cronbach's α\nđộ tin cậy thang đo", "#fde9d9"),
             ("RII + ma trận PIM\nxếp hạng từng rủi ro", "#fde9d9"),
             ("PLS-SEM hai bậc\nquan hệ rủi ro → thành công", "#fde9d9")]
    ax.text(0.2, 7.3, "Giai đoạn 1: xây dựng khung rủi ro và thu dữ liệu", fontsize=10, weight="bold", color="#12357a")
    ax.text(0.2, 4.55, "Giai đoạn 2: phân tích", fontsize=10, weight="bold", color="#12357a")
    for i, (chu, nen) in enumerate(hang1):
        hop(ax, xs[i], 6.2, w, h, chu, nen)
        if i:
            mui(ax, xs[i - 1] + w / 2, 6.2, xs[i] - w / 2, 6.2)
    for i, (chu, nen) in enumerate(hang2):
        hop(ax, xs[i], 3.45, w, h, chu, nen)
        if i:
            mui(ax, xs[i - 1] + w / 2, 3.45, xs[i] - w / 2, 3.45)
    ax.annotate("", xy=(xs[0], 3.45 + h / 2), xytext=(xs[2], 6.2 - h / 2),
                arrowprops=dict(arrowstyle="-|>", color="#3f6fb5", lw=1.2, connectionstyle="arc3,rad=0.0",
                                mutation_scale=10))
    hop(ax, 6.0, 1.0, 8.6, 1.0, "Mô hình rủi ro → khuyến nghị cho chủ đầu tư, nhà thầu, tư vấn, chính phủ",
        "#e2efda", 9.5, True)
    mui(ax, xs[2], 3.45 - h / 2, 6.0 + 1.0, 1.5)
    fig.tight_layout()
    fig.savefig(OUT / "quy_trinh_bai_bao.png", dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def so_sanh_t():
    nhom = ["CL", "CO", "CN", "FD", "TC", "RM", "MR", "EC", "PO", "LP", "EN", "SE", "FM"]
    tt = pd.read_csv(TAB / "mp_tong_hieu_ung.csv").set_index("tu")
    hs = pd.read_csv(TAB / "mp_he_so_duong_dan.csv")
    hs = hs[hs.den.isin(["INT", "EXT"])].set_index("tu")
    bao = tt.loc[nhom, "t_bai_bao"]
    kh = hs.loc[nhom, "t"]
    th = tt.loc[nhom, "t"]
    fig, ax = plt.subplots(figsize=(8.6, 3.7))
    x = range(len(nhom))
    d = 0.27
    ax.bar([i - d for i in x], bao, d, label="Bài báo (Bảng 11)", color="#c55a11")
    ax.bar(list(x), kh, d, label="Mô phỏng 314 phiếu: nhóm → khối bậc 2", color="#4472c4")
    ax.bar([i + d for i in x], th, d, label="Mô phỏng 314 phiếu: tổng hiệu ứng nhóm → thành công", color="#a9c4eb")
    ax.axhline(1.96, color="#555", lw=0.8, ls="--")
    ax.text(-0.75, 2.6, "t = 1,96", fontsize=8, ha="left", color="#555")
    ax.set_xticks(list(x))
    ax.set_xticklabels(nhom, fontsize=9)
    ax.set_ylabel("Giá trị t", fontsize=9)
    ax.tick_params(axis="y", labelsize=8)
    for c in ("top", "right"):
        ax.spines[c].set_visible(False)
    ax.legend(fontsize=8, frameon=False, loc="upper left", ncol=1, bbox_to_anchor=(0, 1.22))
    fig.tight_layout()
    fig.savefig(OUT / "so_sanh_t.png", dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    quy_trinh()
    so_sanh_t()
    print("ok")
