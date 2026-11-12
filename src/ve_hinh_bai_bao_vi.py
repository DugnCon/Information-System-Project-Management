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


def o_chu(ax, x, y, w, h, chu, nen, co=9, dam=False):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.01,rounding_size=0.08",
                                fc=nen, ec="#8fa3cf", lw=0.8, zorder=2))
    ax.text(x, y, chu, ha="center", va="center", fontsize=co, weight="bold" if dam else "normal",
            zorder=3, linespacing=1.2)


def ve_hinh6():
    fig, ax = plt.subplots(figsize=(6.6, 3.5))
    ax.set_xlim(0, 13)
    ax.set_ylim(0, 6.9)
    ax.axis("off")
    d1, d2, d3 = "#aebde3", "#c7d2ee", "#dfe5f5"
    o_chu(ax, 6.5, 6.4, 12.9, 0.7, "Kiểm tra mức phù hợp của hệ số tải ngoài (outer loading)", d1, 10, True)
    o_chu(ax, 1.25, 5.25, 2.4, 1.3, "Hệ số tải\n< 0,40", d2, 9.5)
    o_chu(ax, 6.5, 5.25, 7.8, 1.3, "Hệ số tải > 0,40\nnhưng < 0,70", d2, 9.5)
    o_chu(ax, 11.75, 5.25, 2.4, 1.3, "Hệ số tải\n> 0,70", d2, 9.5)
    o_chu(ax, 1.25, 3.85, 2.4, 1.3, "Loại\ncâu hỏi", d2, 9.5)
    o_chu(ax, 6.5, 3.85, 7.8, 1.3, "Phân tích ảnh hưởng của việc loại câu hỏi\ntới AVE và độ tin cậy tổng hợp (CR)", d2, 9.5)
    o_chu(ax, 11.75, 3.85, 2.4, 1.3, "Giữ\ncâu hỏi", d2, 9.5)
    o_chu(ax, 4.55, 2.45, 3.85, 1.3, "Loại câu hỏi làm\nchỉ số vượt ngưỡng", d3, 9.5)
    o_chu(ax, 8.45, 2.45, 3.85, 1.3, "Loại câu hỏi không làm\nchỉ số vượt ngưỡng", d3, 9.5)
    o_chu(ax, 4.55, 1.0, 2.9, 1.2, "Loại\ncâu hỏi", d3, 9.5)
    o_chu(ax, 8.45, 1.0, 2.9, 1.2, "Giữ\ncâu hỏi", d3, 9.5)
    fig.tight_layout()
    fig.savefig(OUT / "bb_hinh6_vi.png", dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def ve_hinh3():
    xanh_nhat, xanh, vang, do, do_sam = "#92d050", "#00b050", "#ffff00", "#ff0000", "#a5192a"
    mau = {  # hàng: xác suất 5 → 1; cột: tác động 1 → 5
        5: [xanh, vang, do, do_sam, do_sam],
        4: [xanh, vang, do, do, do_sam],
        3: [xanh, xanh, vang, do, do],
        2: [xanh_nhat, xanh, vang, vang, do],
        1: [xanh_nhat, xanh_nhat, xanh, vang, do],
    }
    viet = ["RT", "T", "TB", "C", "RC"]
    ten = ["Rất thấp", "Thấp", "Trung bình", "Cao", "Rất cao"]
    fig, ax = plt.subplots(figsize=(7.6, 3.3))
    ax.set_xlim(-3.3, 5.05)
    ax.set_ylim(-1.75, 5.75)
    ax.axis("off")
    ax.text(2.5, 5.4, "Ma trận rủi ro", ha="center", va="center", fontsize=10.5, weight="bold")
    for p in range(1, 6):
        y = p - 1
        ax.text(-0.15, y + 0.5, f"{p} – {ten[p - 1]}", ha="right", va="center", fontsize=9, weight="bold")
        for i in range(5):
            m = mau[p][i]
            ax.add_patch(plt.Rectangle((i, y), 1, 1, fc=m, ec="black", lw=0.8))
            ax.text(i + 0.5, y + 0.5, f"{viet[i]}, {viet[p - 1]}", ha="center", va="center", fontsize=9,
                    weight="bold", color="white" if m in (do, do_sam) else "black")
    for i in range(5):
        ax.text(i + 0.5, -0.3, f"{i + 1}\n{ten[i]}", ha="center", va="top", fontsize=9, weight="bold")
    ax.text(2.5, -1.45, "Mức tác động", ha="center", va="center", fontsize=9.5, weight="bold")
    ax.text(-2.55, 2.5, "Mức\nxác suất", ha="center", va="center", fontsize=9.5, weight="bold")
    ax.text(-3.25, -1.45, "Ô ghi (tác động, xác suất)\nRT rất thấp · T thấp · TB trung bình\nC cao · RC rất cao",
            ha="left", va="center", fontsize=7, color="#444")
    fig.tight_layout()
    fig.savefig(OUT / "bb_hinh3_vi.png", dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def ve_hinh4():
    fig, ax = plt.subplots(figsize=(7.8, 6.6))
    ax.set_xlim(0, 13)
    ax.set_ylim(-0.1, 11.1)
    ax.axis("off")
    ax.set_aspect("equal")
    r = 0.5

    def tron(x, y, nhan, duoi=True, dam=False):
        ax.add_patch(plt.Circle((x, y), r, fc="white", ec="black", lw=1.2, zorder=3))
        if nhan:
            ax.text(x, y - r - 0.12 if duoi else y + r + 0.12, nhan, ha="center", va="top" if duoi else "bottom",
                    fontsize=7.5, weight="bold", zorder=4, linespacing=1.1, bbox=dict(fc="white", ec="none", pad=0.5))

    def o(x, y, chu, w=0.95, h=0.42, co=7):
        ax.add_patch(plt.Rectangle((x - w / 2, y - h / 2), w, h, fc="white", ec="black", lw=0.8, zorder=3))
        ax.text(x, y, chu, ha="center", va="center", fontsize=co, zorder=4)

    def mui(x0, y0, x1, y1, lw=0.8):
        ax.annotate("", xy=(x1, y1), xytext=(x0, y0), zorder=2,
                    arrowprops=dict(arrowstyle="-|>", color="black", lw=lw, shrinkA=0, shrinkB=0, mutation_scale=7))

    def toi_tron(x0, y0, x1, y1, lw=0.8):
        dx, dy = x1 - x0, y1 - y0
        L = (dx * dx + dy * dy) ** 0.5
        mui(x0 + dx / L * r, y0 + dy / L * r, x1 - dx / L * r, y1 - dy / L * r, lw)

    ef, ext, inn = (6.5, 8.6), (4.75, 5.6), (8.25, 5.6)
    tron(*ef, "Ảnh hưởng của rủi ro\ntới thành công dự án")
    tron(*ext, "Rủi ro\nbên ngoài")
    tron(*inn, "Rủi ro\nnội bộ")
    for c in (ext, inn):
        ax.text(c[0], c[1], "[+]", ha="center", va="center", fontsize=6.5, color="#7030a0", zorder=4)
        toi_tron(c[0], c[1], ef[0], ef[1], lw=1.0)

    kq = [(1.95, "Vượt chi phí", 1.7), (4.35, "Không đạt mục tiêu", 2.3), (6.6, "Chất lượng", 1.4),
          (8.75, "Dừng dự án", 1.5), (10.95, "Trễ tiến độ", 1.5)]
    for x, chu, w in kq:
        o(x, 10.55, chu, w=w, h=0.48, co=7.5)
        dx, dy = x - ef[0], 10.31 - ef[1]
        L = (dx * dx + dy * dy) ** 0.5
        mui(ef[0] + dx / L * r, ef[1] + dy / L * r, x, 10.31)

    def nhom(x, y, ma, ten):
        tron(x, y, None)
        ax.text(x, y, ma, ha="center", va="center", fontsize=8, weight="bold", zorder=4)
        ax.text(x, y - r - 0.08, ten, ha="center", va="top", fontsize=7, zorder=4, bbox=dict(fc="white", ec="none", pad=0.5))

    ngoai = [("EC", "Kinh tế quốc gia", 4, 9.3), ("PO", "Chính trị", 4, 7.55), ("LP", "Người dân địa phương", 3, 5.95),
             ("EN", "Môi trường, an toàn", 3, 4.4), ("SE", "An ninh", 3, 2.85), ("FM", "Bất khả kháng", 3, 1.3)]
    for ma, ten, n, y in ngoai:
        x = 2.45
        nhom(x, y, ma, ten)
        toi_tron(x, y, *ext)
        for k in range(n):
            yb = y + (n - 1) / 2 * 0.4 - k * 0.4
            o(0.6, yb, f"{ma}{k + 1}", w=0.8, h=0.34)
            mui(x - r, y, 1.0, yb)

    noi = [("CL", "Chủ đầu tư", 6, 9.0), ("CO", "Nhà thầu", 3, 7.1), ("CN", "Tư vấn", 3, 5.55),
           ("FD", "Khả thi, thiết kế", 5, 3.85), ("TC", "Đấu thầu, hợp đồng", 4, 2.0)]
    for ma, ten, n, y in noi:
        x = 10.55
        nhom(x, y, ma, ten)
        toi_tron(x, y, *inn)
        for k in range(n):
            yb = y + (n - 1) / 2 * 0.42 - k * 0.42
            o(12.4, yb, f"{ma}{k + 1}", w=0.8, h=0.34)
            mui(x + r, y, 12.0, yb)

    duoi = [("MR", "Quản lý\ndự án", 4.8, 3.0, -1), ("RM", "Nguồn lực,\nvật tư", 8.05, 7.5, 1)]
    for ma, ten, x, xs, phia in duoi:
        y = 2.0
        tron(x, y, None)
        ax.text(x, y, ma, ha="center", va="center", fontsize=8, weight="bold", zorder=4)
        ax.text(x + phia * (r + 0.1), y + 0.2, ten, ha="left" if phia > 0 else "right", va="center",
                fontsize=7, zorder=4)
        toi_tron(x, y, *inn)
        for k in range(5):
            xb = xs + k * 0.9
            o(xb, 0.2, f"{ma}{k + 1}", w=0.8, h=0.36)
            mui(x, y - r, xb, 0.38)

    fig.tight_layout()
    fig.savefig(OUT / "bb_hinh4_vi.png", dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def ve_hinh5():
    """Hình 5 bài báo: AVE (trong vòng tròn) và loading (trong ô), dịch sang tiếng Việt."""
    import pandas as pd
    pub = OUT.parents[1] / "data" / "published"
    ld = pd.read_csv(pub / "bang8_loading.csv").set_index("cau").loading
    ave = pd.read_csv(pub / "bang8_chi_so_nhom.csv").set_index("nhom").ave
    so = lambda v: f"{v:.3f}".replace(".", ",")

    fig, ax = plt.subplots(figsize=(8.4, 7.0))
    ax.set_xlim(0, 13)
    ax.set_ylim(-0.35, 11.3)
    ax.axis("off")
    ax.set_aspect("equal")
    r = 0.52

    def tron(x, y, tren, duoi_chu=None, co=7.5):
        ax.add_patch(plt.Circle((x, y), r, fc="white", ec="black", lw=1.2, zorder=3))
        ax.text(x, y, tren, ha="center", va="center", fontsize=co, weight="bold", zorder=4, linespacing=1.15)
        if duoi_chu:
            ax.text(x, y - r - 0.08, duoi_chu, ha="center", va="top", fontsize=7, zorder=4, linespacing=1.1, bbox=dict(fc="white", ec="none", pad=0.5))

    def o(x, y, chu, w, h, co=6.5):
        ax.add_patch(plt.Rectangle((x - w / 2, y - h / 2), w, h, fc="white", ec="black", lw=0.7, zorder=3))
        ax.text(x, y, chu, ha="center", va="center", fontsize=co, zorder=4, linespacing=1.1)

    def mui(x0, y0, x1, y1, lw=0.7):
        ax.annotate("", xy=(x1, y1), xytext=(x0, y0), zorder=2,
                    arrowprops=dict(arrowstyle="-|>", color="black", lw=lw, shrinkA=0, shrinkB=0, mutation_scale=7))

    def toi_tron(x0, y0, x1, y1, lw=0.8):
        dx, dy = x1 - x0, y1 - y0
        L = (dx * dx + dy * dy) ** 0.5
        mui(x0 + dx / L * r, y0 + dy / L * r, x1 - dx / L * r, y1 - dy / L * r, lw)

    ef, ext, inn = (6.5, 8.75), (4.75, 5.7), (8.25, 5.7)
    tron(*ef, "EF\n" + so(ave["EF"]), "Ảnh hưởng của rủi ro\ntới thành công dự án")
    tron(*ext, "[+]\n" + so(ave["EXT"]), "Rủi ro bên ngoài")
    tron(*inn, "[+]\n" + so(ave["INT"]), "Rủi ro nội bộ")
    for c in (ext, inn):
        toi_tron(c[0], c[1], ef[0], ef[1], lw=1.0)

    # Hình 5 của bài báo: EF còn 4 hậu quả (đã bỏ EF3), loading lấy đúng theo hình
    kq = [(1.9, "Vượt chi phí\n0,549", 1.6), (4.6, "Không đạt mục tiêu\n0,803", 2.1),
          (8.4, "Dừng dự án\n0,737", 1.6), (11.1, "Trễ tiến độ\n0,840", 1.6)]
    for x, chu, w in kq:
        o(x, 10.75, chu, w, 0.62, co=7.5)
        dx, dy = x - ef[0], 10.44 - ef[1]
        L = (dx * dx + dy * dy) ** 0.5
        mui(ef[0] + dx / L * r, ef[1] + dy / L * r, x, 10.44)

    ngoai = [("EC", "Kinh tế quốc gia", 9.35), ("PO", "Chính trị", 7.6), ("LP", "Người dân địa phương", 6.0),
             ("EN", "Môi trường, an toàn", 4.45), ("SE", "An ninh", 2.9), ("FM", "Bất khả kháng", 1.35)]
    for ma, ten, y in ngoai:
        x = 2.55
        cau = [c for c in ld.index if c.rstrip("0123456789") == ma]
        tron(x, y, f"{ma}\n{so(ave[ma])}", ten)
        toi_tron(x, y, *ext)
        n = len(cau)
        for k, c in enumerate(cau):
            yb = y + (n - 1) / 2 * 0.4 - k * 0.4
            o(0.72, yb, f"{c}  {so(ld[c])}", 1.3, 0.34)
            mui(x - r, y, 1.37, yb)

    noi = [("CL", "Chủ đầu tư", 9.05), ("CO", "Nhà thầu", 7.15), ("CN", "Tư vấn", 5.6),
           ("FD", "Khả thi, thiết kế", 3.9), ("TC", "Đấu thầu, hợp đồng", 2.05)]
    for ma, ten, y in noi:
        x = 10.45
        cau = [c for c in ld.index if c.rstrip("0123456789") == ma]
        tron(x, y, f"{ma}\n{so(ave[ma])}", ten)
        toi_tron(x, y, *inn)
        n = len(cau)
        for k, c in enumerate(cau):
            yb = y + (n - 1) / 2 * 0.41 - k * 0.41
            o(12.28, yb, f"{c}  {so(ld[c])}", 1.3, 0.34)
            mui(x + r, y, 11.63, yb)

    duoi = [("MR", "Quản lý\ndự án", 4.75, 2.95, -1), ("RM", "Nguồn lực,\nvật tư", 8.1, 7.45, 1)]
    for ma, ten, x, xs, phia in duoi:
        y = 2.05
        cau = [c for c in ld.index if c.rstrip("0123456789") == ma]
        tron(x, y, f"{ma}\n{so(ave[ma])}")
        ax.text(x + phia * (r + 0.1), y + 0.25, ten, ha="left" if phia > 0 else "right", va="center",
                fontsize=7, zorder=4)
        toi_tron(x, y, *inn)
        for k, c in enumerate(cau):
            xb = xs + k * 0.9
            o(xb, 0.15, f"{c}\n{so(ld[c])}", 0.82, 0.55)
            mui(x, y - r, xb, 0.43)

    ax.text(0.0, 11.25, "Số trong vòng tròn: AVE.  Số trong ô: loading (hệ số tải).", fontsize=7.5,
            style="italic", color="#444", va="top")
    fig.tight_layout()
    fig.savefig(OUT / "bb_hinh5_vi.png", dpi=220, bbox_inches="tight", facecolor="white")
    plt.close(fig)



def ve_hinh7():
    """Hình 7 bài báo: kết quả phân tích đường dẫn, β (t) trên mũi tên, loading trong ô; dịch sang tiếng Việt."""
    # β (t) đọc từ Hình 7 của bài báo
    BT = {"EC": (0.231, 43.616), "PO": (0.236, 42.708), "LP": (0.152, 33.490), "EN": (0.154, 29.703),
          "SE": (0.180, 40.638), "FM": (0.152, 36.679), "CL": (0.169, 26.999), "CO": (0.114, 32.185),
          "CN": (0.097, 31.135), "FD": (0.197, 35.779), "TC": (0.143, 44.154), "MR": (0.213, 36.588),
          "RM": (0.186, 41.034), "EXT": (0.673, 10.568), "INT": (0.200, 3.147)}
    import pandas as pd
    pub = OUT.parents[1] / "data" / "published"
    ld = pd.read_csv(pub / "bang8_loading.csv").set_index("cau").loading
    ave = pd.read_csv(pub / "bang8_chi_so_nhom.csv").set_index("nhom").ave
    so = lambda v: f"{v:.3f}".replace(".", ",")
    so2 = lambda v: f"{v:.3f}".replace(".", ",")

    fig, ax = plt.subplots(figsize=(8.4, 7.0))
    ax.set_xlim(0, 13)
    ax.set_ylim(-0.35, 11.3)
    ax.axis("off")
    ax.set_aspect("equal")
    r = 0.52

    def tron(x, y, tren, duoi_chu=None, co=7.5):
        ax.add_patch(plt.Circle((x, y), r, fc="white", ec="black", lw=1.2, zorder=3))
        ax.text(x, y, tren, ha="center", va="center", fontsize=co, weight="bold", zorder=4, linespacing=1.15)
        if duoi_chu:
            ax.text(x, y - r - 0.08, duoi_chu, ha="center", va="top", fontsize=7, zorder=4, linespacing=1.1, bbox=dict(fc="white", ec="none", pad=0.5))

    def o(x, y, chu, w, h, co=6.5):
        ax.add_patch(plt.Rectangle((x - w / 2, y - h / 2), w, h, fc="white", ec="black", lw=0.7, zorder=3))
        ax.text(x, y, chu, ha="center", va="center", fontsize=co, zorder=4, linespacing=1.1)

    def mui(x0, y0, x1, y1, lw=0.7):
        ax.annotate("", xy=(x1, y1), xytext=(x0, y0), zorder=2,
                    arrowprops=dict(arrowstyle="-|>", color="black", lw=lw, shrinkA=0, shrinkB=0, mutation_scale=7))

    def toi_tron(x0, y0, x1, y1, lw=0.8, ma=None, t=0.5):
        dx, dy = x1 - x0, y1 - y0
        L = (dx * dx + dy * dy) ** 0.5
        mui(x0 + dx / L * r, y0 + dy / L * r, x1 - dx / L * r, y1 - dy / L * r, lw)
        if ma:
            b_, t_ = BT[ma]
            ax.text(x0 + dx * t, y0 + dy * t, f"{so(b_)} ({so2(t_)})", ha="center", va="center", fontsize=6.3,
                    zorder=5, bbox=dict(fc="white", ec="none", pad=0.6))

    ef, ext, inn = (6.5, 8.75), (5.15, 5.7), (7.85, 5.7)
    tron(*ef, "EF")
    ax.text(ef[0] + r + 0.15, ef[1] - 0.05, "Ảnh hưởng của rủi ro\ntới thành công dự án", ha="left", va="center", fontsize=7, weight="bold", zorder=5, bbox=dict(fc="white", ec="none", pad=0.5))
    tron(*ext, "[+]")
    ax.text(ext[0], ext[1] - r - 0.1, "Rủi ro\nbên ngoài", ha="center", va="top", fontsize=7, weight="bold", zorder=5, bbox=dict(fc="white", ec="none", pad=0.5))
    tron(*inn, "[+]")
    ax.text(inn[0], inn[1] - r - 0.1, "Rủi ro\nnội bộ", ha="center", va="top", fontsize=7, weight="bold", zorder=5, bbox=dict(fc="white", ec="none", pad=0.5))
    toi_tron(ext[0], ext[1], ef[0], ef[1], lw=2.2, ma="EXT")
    toi_tron(inn[0], inn[1], ef[0], ef[1], lw=1.0, ma="INT")

    # EF còn 4 hậu quả, loading (p) đúng theo Hình 7
    kq = [(1.9, "Vượt chi phí\n0,549", 1.6), (4.6, "Không đạt mục tiêu\n0,803", 2.1),
          (8.4, "Dừng dự án\n0,737", 1.6), (11.1, "Trễ tiến độ\n0,840", 1.6)]
    for x, chu, w in kq:
        o(x, 10.75, chu, w, 0.62, co=7.5)
        dx, dy = x - ef[0], 10.44 - ef[1]
        L = (dx * dx + dy * dy) ** 0.5
        mui(ef[0] + dx / L * r, ef[1] + dy / L * r, x, 10.44)

    ngoai = [("EC", "Kinh tế quốc gia", 9.35), ("PO", "Chính trị", 7.6), ("LP", "Người dân địa phương", 6.0),
             ("EN", "Môi trường, an toàn", 4.45), ("SE", "An ninh", 2.9), ("FM", "Bất khả kháng", 1.35)]
    for ma, ten, y in ngoai:
        x = 2.55
        cau = [c for c in ld.index if c.rstrip("0123456789") == ma]
        tron(x, y, ma, ten)
        toi_tron(x, y, *ext, ma=ma, t=0.56)
        n = len(cau)
        for k, c in enumerate(cau):
            yb = y + (n - 1) / 2 * 0.4 - k * 0.4
            o(0.72, yb, f"{c}  {so(ld[c])}", 1.3, 0.34)
            mui(x - r, y, 1.37, yb)

    noi = [("CL", "Chủ đầu tư", 9.05), ("CO", "Nhà thầu", 7.15), ("CN", "Tư vấn", 5.6),
           ("FD", "Khả thi, thiết kế", 3.9), ("TC", "Đấu thầu, hợp đồng", 2.05)]
    for ma, ten, y in noi:
        x = 10.45
        cau = [c for c in ld.index if c.rstrip("0123456789") == ma]
        tron(x, y, ma, ten)
        toi_tron(x, y, *inn, ma=ma, t=0.56)
        n = len(cau)
        for k, c in enumerate(cau):
            yb = y + (n - 1) / 2 * 0.41 - k * 0.41
            o(12.28, yb, f"{c}  {so(ld[c])}", 1.3, 0.34)
            mui(x + r, y, 11.63, yb)

    duoi = [("MR", "Quản lý\ndự án", 4.75, 2.95, -1), ("RM", "Nguồn lực,\nvật tư", 8.1, 7.45, 1)]
    for ma, ten, x, xs, phia in duoi:
        y = 2.05
        cau = [c for c in ld.index if c.rstrip("0123456789") == ma]
        tron(x, y, ma)
        ax.text(x + phia * (r + 0.1), y + 0.25, ten, ha="left" if phia > 0 else "right", va="center",
                fontsize=7, zorder=4)
        toi_tron(x, y, *inn, ma=ma, t=0.5)
        for k, c in enumerate(cau):
            xb = xs + k * 0.9
            o(xb, 0.15, f"{c}\n{so(ld[c])}", 0.82, 0.55)
            mui(x, y - r, xb, 0.43)

    ax.text(0.0, 11.25, "Trên mũi tên: hệ số đường dẫn β (giá trị t).  Trong ô: loading; mọi loading có p = 0,000.", fontsize=7.5,
            style="italic", color="#444", va="top")
    fig.tight_layout()
    fig.savefig(OUT / "bb_hinh7_vi.png", dpi=220, bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    ve_hinh1()
    ve_hinh2()
    ve_hinh3()
    ve_hinh4()
    ve_hinh5()
    ve_hinh7()
    ve_hinh6()
    ve_hinh8()
    print("ok")
