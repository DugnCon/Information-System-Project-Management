"""Vẽ lại Hình 1 và Hình 2 của bài báo Kassem (2022) bằng tiếng Việt cho slide."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "slides" / "hinh"

NEN = "#dae3f3"
VIEN = "#5b8fd1"
MUI = "#3f6fb5"
TL = {"co": 1.0}


def hop(ax, x, y, w, h, chu="", co=11, dam=False, nen=NEN):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.02,rounding_size=0.18",
                                fc=nen, ec=VIEN, lw=1.0, zorder=2))
    if chu:
        ax.text(x, y, chu, ha="center", va="center", fontsize=co * TL["co"], weight="bold" if dam else "normal",
                zorder=3, linespacing=1.2)


def ten(ax, x0, y0, x1, y1, dau=True):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle="-|>" if dau else "-", color=MUI, lw=1.0, shrinkA=0, shrinkB=0,
                                mutation_scale=9))


def ve_hinh1():
    TL["co"] = 0.78
    fig, ax = plt.subplots(figsize=(6.6, 4.9))
    ax.set_xlim(0, 13.7)
    ax.set_ylim(-0.75, 9.4)
    ax.axis("off")

    xt, xg, xp = 1.95, 5.75, 10.35
    wt, wg, wp = 3.5, 2.9, 3.0
    h = 0.95

    # hàng tiêu đề
    hop(ax, xt, 8.75, wt, 0.85, "Nguồn và tiêu chí", 12.5, True)
    hop(ax, xg, 8.75, wg, 0.85, "Các giai đoạn\ntổng quan", 12.5, True)
    hop(ax, xp, 8.75, wp, 0.85, "Kết quả", 12.5, True)
    ten(ax, xt + wt / 2, 8.75, xg - wg / 2, 8.75)
    ten(ax, xg + wg / 2, 8.75, xp - wp / 2, 8.75)

    # cột trái
    hop(ax, xt, 7.45, wt, h, "CSDL tạp chí khoa học\nvà báo cáo dầu khí", 11)
    hop(ax, xt, 6.2, wt, h, "Tìm theo từ khóa", 11)
    hop(ax, xt, 4.95, wt, h, "Giới hạn năm\n2000–2018", 11)
    ten(ax, xt, 8.75 - 0.425, xt, 7.45 + h / 2)
    xn = xt + wt / 2 + 0.35
    ten(ax, xn, 7.45, xn, 4.95, dau=False)
    ten(ax, xn, 7.45, xt + wt / 2, 7.45)
    ten(ax, xn, 4.95, xt + wt / 2, 4.95)
    hop(ax, xt, 3.4, wt, 1.15, "Có từ khóa trong\ntiêu đề, tóm tắt\nvà kết luận", 11)
    hop(ax, xt, 1.7, wt, h, "Nội dung bài liên quan\nđến nghiên cứu", 11)

    # cột giữa
    gd = [(6.2, "(Giai đoạn 1)\nTổng quan ban đầu"), (3.4, "(Giai đoạn 2)\nSàng lọc"),
          (1.7, "(Giai đoạn 3)\nĐối chiếu nội dung")]
    ten(ax, xg, 8.75 - 0.425, xg, 6.2 + 0.55)
    for y, chu in gd:
        hop(ax, xg, y, wg, 1.1, chu, 11.5)
    ten(ax, xg, 6.2 - 0.55, xg, 3.4 + 0.55)
    ten(ax, xg, 3.4 - 0.55, xg, 1.7 + 0.55)
    x4, y4 = 4.55, 0.15
    ten(ax, xg - 0.6, 1.7 - 0.55, xg - 0.6, y4 + 0.48)
    hop(ax, x4, y4, 3.9, 0.95, "(Giai đoạn 4)\nXây dựng khung nghiên cứu", 11.5)

    # từ cột trái sang cột giữa
    ten(ax, xt + wt / 2, 6.2, xg - wg / 2, 6.2)
    ten(ax, xt + wt / 2, 3.4, xg - wg / 2, 3.4)
    ten(ax, xt + wt / 2, 1.7, xg - wg / 2, 1.7)

    # cột phải
    kq = [(6.2, "Tìm được ban đầu\n256 bài"), (3.4, "Còn lại\n192 bài"), (1.7, "Cuối cùng chọn\n106 bài")]
    ten(ax, xp, 8.75 - 0.425, xp, 6.2 + h / 2)
    for y, chu in kq:
        hop(ax, xp, y, wp, h, chu, 11.5)
        ten(ax, xg + wg / 2, y, xp - wp / 2, y)
    ten(ax, xp, 6.2 - h / 2, xp, 3.4 + h / 2)
    ten(ax, xp, 3.4 - h / 2, xp, 1.7 + h / 2)

    # ba nhóm bài
    y_bus = 0.9
    nhom = [(8.15, "8 bài\nxây dựng\nở Yemen"), (10.35, "92 bài\nxây dựng\nnói chung"), (12.55, "6 bài\nxây dựng\ndầu khí")]
    ten(ax, xp, 1.7 - h / 2, xp, y_bus, dau=False)
    ten(ax, nhom[0][0], y_bus, nhom[-1][0], y_bus, dau=False)
    for x, chu in nhom:
        ten(ax, x, y_bus, x, 0.62)
        hop(ax, x, 0.05, 1.95, 1.15, chu, 10.5)

    fig.tight_layout()
    fig.savefig(OUT / "bb_hinh1_vi.png", dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def khoi(ax, x, y, w, h, tieu_de, dong, co=12):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.02,rounding_size=0.35",
                                fc="white", ec=VIEN, lw=1.2, zorder=2))
    trai, tren = x - w / 2 + 0.3, y + h / 2 - 0.3
    ax.text(trai, tren, tieu_de, ha="left", va="top", fontsize=(co + 0.5) * TL["co"], weight="bold", zorder=3)
    for i, d in enumerate(dong):
        ax.text(trai + 0.35, tren - 0.5 - i * 0.36, "•  " + d, ha="left", va="top", fontsize=co * TL["co"], zorder=3)


def ve_hinh2():
    TL["co"] = 0.72
    fig, ax = plt.subplots(figsize=(6.8, 5.2))
    ax.set_xlim(0, 12.9)
    ax.set_ylim(0, 9.8)
    ax.axis("off")

    xl, xr, w = 3.05, 9.45, 5.8
    khoi(ax, xl, 7.95, w, 2.1, "Xác định dữ liệu và định nghĩa",
         ["Tra cứu cơ sở dữ liệu trực tuyến", "Tra cứu cơ sở dữ liệu tạp chí", "Phỏng vấn khám phá với chuyên gia"])
    khoi(ax, xl, 5.25, w, 1.6, "Xác định phương pháp khảo sát", ["Quyết định cách thu thập dữ liệu"])
    khoi(ax, xl, 2.3, w, 2.1, "Xây dựng thang đo", ["Thang định danh", "Thang thứ bậc", "Thang khoảng"])
    ten(ax, xl, 7.95 - 1.05, xl, 5.25 + 0.8)
    ten(ax, xl, 5.25 - 0.8, xl, 2.3 + 1.05)

    # nối cột trái sang cột phải
    xm = 6.25
    ten(ax, xl, 2.3 - 1.05, xl, 0.85, dau=False)
    ten(ax, xl, 0.85, xm, 0.85, dau=False)
    ten(ax, xm, 0.85, xm, 9.6, dau=False)
    ten(ax, xm, 9.6, xr, 9.6, dau=False)

    khoi(ax, xr, 8.0, w, 2.0, "Bản nháp bảng hỏi",
         ["Xác định mục tiêu nghiên cứu", "Đối tượng trả lời", "Cấu trúc và cách sắp xếp bảng hỏi"])
    ten(ax, xr, 9.6, xr, 9.0)
    khoi(ax, xr, 5.0, w, 2.85, "Khảo sát thử",
         ["Thử nghiệm qua khảo sát thử", "Mức độ phản hồi", "Tính giá trị", "Độ tin cậy", "Giá trị ngoại lai"])
    khoi(ax, xr, 2.3, w, 1.65, "Thẩm định bảng hỏi", ["Lấy ý kiến chuyên gia", "Chỉnh sửa bảng hỏi"])
    ten(ax, xr, 8.0 - 1.0, xr, 5.0 + 1.425)
    ten(ax, xr, 5.0 - 1.425, xr, 2.3 + 0.825)
    ten(ax, xr, 2.3 - 0.825, xr, 0.98)
    ax.add_patch(FancyBboxPatch((xr - 2.15, 0.25), 4.3, 0.7, boxstyle="round,pad=0.02,rounding_size=0.12",
                                fc="white", ec=VIEN, lw=1.2, zorder=2))
    ax.text(xr, 0.6, "Bảng hỏi chính thức", ha="center", va="center", fontsize=13 * TL["co"], weight="bold", zorder=3)

    fig.tight_layout()
    fig.savefig(OUT / "bb_hinh2_vi.png", dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# Hình 8: cùng thứ tự cột như bài báo
HINH8 = [
    ("Chủ đầu tư (CL)", 0.169),
    ("Tư vấn (CN)", 0.097),
    ("Nhà thầu (CO)", 0.114),
    ("Kinh tế (EC)", 0.231),
    ("Môi trường, an toàn (EN)", 0.154),
    ("KHỐI BÊN NGOÀI → EF", 0.673),
    ("Khả thi, thiết kế (FD)", 0.197),
    ("Bất khả kháng (FM)", 0.152),
    ("KHỐI NỘI BỘ → EF", 0.200),
    ("Người dân địa phương (LP)", 0.152),
    ("Chính trị (PO)", 0.236),
    ("Quản lý dự án (MR)", 0.213),
    ("Nguồn lực, vật tư (RM)", 0.186),
    ("An ninh (SE)", 0.180),
    ("Đấu thầu, hợp đồng (TC)", 0.143),
]


def ve_hinh8():
    fig, ax = plt.subplots(figsize=(7.2, 5.6))
    ten_cot = [t for t, _ in HINH8]
    gia_tri = [v for _, v in HINH8]
    x = range(len(HINH8))
    ax.bar(x, gia_tri, width=0.55, color="#4472c4", zorder=2)
    for i, v in enumerate(gia_tri):
        ax.text(i, v + 0.012, f"{v:.3f}".replace(".", ","), ha="center", va="bottom", fontsize=8)
    ax.set_title("Hệ số đường dẫn\n(nhóm → khối bậc 2; khối → hiệu quả dự án EF)", fontsize=11)
    ax.set_ylim(0, 0.8)
    ax.set_yticks([i / 10 for i in range(9)])
    ax.set_yticklabels([f"{i / 10:.1f}".replace(".", ",") for i in range(9)], fontsize=8.5)
    ax.set_xticks(list(x))
    ax.set_xticklabels(ten_cot, rotation=45, ha="right", rotation_mode="anchor", fontsize=8.5)
    ax.grid(axis="y", color="#e3e3e3", zorder=0)
    for c in ("top", "right", "left"):
        ax.spines[c].set_visible(False)
    ax.tick_params(axis="y", length=0)
    fig.tight_layout()
    fig.savefig(OUT / "bb_hinh8_vi.png", dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    ve_hinh1()
    ve_hinh2()
    ve_hinh8()
    print("ok")
