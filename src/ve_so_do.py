from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import FancyBboxPatch

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "report" / "hinh"


def hop(ax, x, y, chu, mau, w=None, h=None, co=9, dam=False, chu_mau="black"):
    t = ax.text(x, y, chu, ha="center", va="center", fontsize=co, color=chu_mau,
                weight="bold" if dam else "normal", zorder=3, linespacing=1.3)
    if w is None:
        ax.figure.canvas.draw()
        bb = t.get_window_extent().transformed(ax.transData.inverted())
        w, h = bb.width + 0.25, bb.height + 0.2
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.02,rounding_size=0.12",
                                fc=mau, ec="#444", lw=0.8, zorder=2))
    return w, h


NHANH = [
    ("Khái niệm nền tảng", "#cfe2f3", [
        "Dự án: tạm thời, duy nhất",
        "Rủi ro = xác suất × tác động",
        "Thành công: thời gian,\nchi phí, chất lượng"]),
    ("Khung quản lý rủi ro", "#d9ead3", [
        "PMBOK 6: 7 quy trình",
        "PMBOK 7: miền Uncertainty",
        "ISO 31000:2018"]),
    ("Phương pháp của bài báo", "#fff2cc", [
        "Khảo sát 314 phiếu, Likert 1–5",
        "Cronbach's α",
        "RII: xếp hạng rủi ro",
        "Ma trận xác suất – tác động",
        "PLS-SEM (SmartPLS 3)"]),
    ("Mô hình nghiên cứu", "#fce5cd", [
        "51 yếu tố → 13 nhóm",
        "Nội bộ (7) / Bên ngoài (6)",
        "5 hậu quả: trễ, vượt chi,\nchất lượng, mục tiêu, dừng"]),
    ("Kết quả chính", "#ead1dc", [
        "R² = 0,72, GoF = 0,638",
        "Bên ngoài β 0,673 > nội bộ 0,200",
        "Top: chính phủ bất ổn,\nước tính chi phí sai"]),
    ("Tái hiện & phản biện", "#f4cccc", [
        "Tính lại RII, AVE, CR, Q²: khớp",
        "Fornell–Larcker: RM không đạt",
        "AVE biến kết quả, GoF: lệch",
        "Mô phỏng + dữ liệu thật Aceh"]),
    ("Liên hệ thực tế", "#d0e0e3", [
        "Nhiệt điện Thái Bình 2",
        "Lọc hóa dầu Nghi Sơn",
        "Kế hoạch ứng phó (PMBOK)"]),
]


VI_TRI = [(3.3, 4.7), (3.3, 1.75), (3.3, -1.5), (3.3, -4.75), (-4.3, -3.6), (-4.3, 0.0), (-4.3, 3.6)]


def ve_so_do_tu_duy():
    fig, ax = plt.subplots(figsize=(16, 11))
    ax.set_xlim(-10.8, 10)
    ax.set_ylim(-6.3, 6.3)
    ax.axis("off")

    hop(ax, 0, 0, "QUẢN LÝ RỦI RO\nDỰ ÁN XÂY DỰNG DẦU KHÍ\nBẰNG PLS-SEM", "#3d5a80",
        co=12, dam=True, chu_mau="white")

    buoc = 0.6
    for (ten, mau, la), (cx, cy) in zip(NHANH, VI_TRI):
        huong = 1 if cx > 0 else -1
        ax.plot([0, cx], [0, cy], color="#888", lw=2, zorder=1)
        bw, _ = hop(ax, cx, cy, ten, mau, co=10.5, dam=True)

        lx = cx + huong * 4.1
        y0 = cy + buoc * (len(la) - 1) / 2
        for i, chu in enumerate(la):
            ly = y0 - i * buoc
            lw, _ = hop(ax, lx, ly, chu, "white", co=8.5)
            ax.plot([cx + huong * bw / 2, lx - huong * lw / 2], [cy, ly], color="#aaa", lw=0.8, zorder=1)

    fig.tight_layout()
    fig.savefig(OUT / "so_do_tu_duy.png", dpi=200, bbox_inches="tight")
    plt.close(fig)


NOI_BO = [("CL", "Chủ đầu tư"), ("CO", "Nhà thầu"), ("CN", "Tư vấn"), ("FD", "Khả thi và thiết kế"),
          ("TC", "Đấu thầu và hợp đồng"), ("RM", "Nguồn lực và vật tư"), ("MR", "Quản lý dự án")]
BEN_NGOAI = [("EC", "Kinh tế quốc gia"), ("PO", "Chính trị"), ("LP", "Người dân địa phương"),
             ("EN", "Môi trường và an toàn"), ("SE", "An ninh"), ("FM", "Bất khả kháng")]


def so(x, k=3):
    return f"{x:.{k}f}".replace(".", ",")


def mui_ten(ax, x0, y0, x1, y1, mau="#555", lw=1.4, dau=True):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle="-|>" if dau else "-", color=mau, lw=lw, shrinkA=0, shrinkB=0))


def ve_mo_hinh():
    beta = pd.read_csv(ROOT / "data" / "published" / "bang11_duong_dan.csv").set_index("tu").beta

    fig, ax = plt.subplots(figsize=(11, 10))
    ax.set_xlim(0, 11)
    ax.set_ylim(0.2, 10.3)
    ax.axis("off")

    x_nhom, w_nhom, h_nhom = 1.85, 3.5, 0.5
    noi_bo, ben_ngoai, ket_qua = (5.75, 7.35), (5.75, 2.8), (9.2, 5.6)
    w2, h2 = 2.2, 1.35

    def cot_nhom(ds, y_tren, dich, mau):
        for k, (ma, ten) in enumerate(ds):
            y = y_tren - k * 0.64
            hop(ax, x_nhom, y, "", mau, w=w_nhom, h=h_nhom, co=11)
            ax.text(x_nhom - w_nhom / 2 + 0.12, y, f"{ma} – {ten}", ha="left", va="center", fontsize=10.5, zorder=4)
            ax.text(x_nhom + w_nhom / 2 - 0.1, y, f"β = {so(beta[ma])}", ha="right", va="center",
                    fontsize=9.5, color="#444", zorder=4)
            mui_ten(ax, x_nhom + w_nhom / 2, y, dich[0] - w2 / 2, dich[1], mau="#8a8a8a", lw=0.9)

    ax.text(0.1, 10.1, "Rủi ro nội bộ (H1–H7)", fontsize=12, weight="bold", color="#2e75b6")
    cot_nhom(NOI_BO, 9.55, noi_bo, "#dbe9f6")
    ax.text(0.1, 5.05, "Rủi ro bên ngoài (H8–H13)", fontsize=12, weight="bold", color="#c55a11")
    cot_nhom(BEN_NGOAI, 4.5, ben_ngoai, "#fde9d9")

    hop(ax, *noi_bo, "RỦI RO NỘI BỘ\n(bậc 2)\nAVE 0,570 · CR 0,976", "#9fc5e8", w=w2, h=h2, co=11.5, dam=True)
    hop(ax, *ben_ngoai, "RỦI RO BÊN NGOÀI\n(bậc 2)\nAVE 0,638 · CR 0,972", "#f9cb9c", w=w2, h=h2, co=11.5, dam=True)
    hop(ax, *ket_qua, "ẢNH HƯỞNG TỚI\nTHÀNH CÔNG\nDỰ ÁN (EF)\n\nR² = 0,720", "#b6d7a8", w=2.6, h=2.1, co=12.5, dam=True)

    for (x0, y0), b, f2, lech in [(noi_bo, 0.200, 0.042, 0.55), (ben_ngoai, 0.673, 0.471, -0.55)]:
        x1, y1 = ket_qua[0] - 1.3, ket_qua[1] + lech
        mui_ten(ax, x0 + w2 / 2, y0, x1, y1, mau="#333", lw=2.6)
        ax.text((x0 + w2 / 2 + x1) / 2, (y0 + y1) / 2, f"β = {so(b)}\nf² = {so(f2)}", ha="center", va="center",
                fontsize=11.5, weight="bold", zorder=5,
                bbox=dict(fc="white", ec="#333", lw=0.8, boxstyle="round,pad=0.3"))

    do_bang = ("Đo bằng 5 hậu quả:\nEF1 Trễ tiến độ\nEF2 Vượt chi phí\nEF3 Chất lượng kém (*)\n"
               "EF4 Không đạt mục tiêu\nEF5 Dự án bị dừng")
    hop(ax, ket_qua[0], 2.55, do_bang, "#f3f9ef", w=2.6, h=2.05, co=10.5)
    mui_ten(ax, ket_qua[0], ket_qua[1] - 1.05, ket_qua[0], 3.6, mau="#555", lw=1.4)

    ax.text(10.95, 0.75, "(*) tác giả nói đã loại EF3", ha="right", fontsize=9.5, style="italic")
    ax.text(10.95, 0.35, "β của từng nhóm: hệ số nhóm → EF (Bảng 11); AVE, CR, R², f²: Bảng 8, 12, 13",
            ha="right", fontsize=9, color="#555")

    fig.tight_layout()
    fig.savefig(OUT / "mo_hinh_nghien_cuu.png", dpi=200, bbox_inches="tight")
    plt.close(fig)


def ve_quy_trinh():
    fig, ax = plt.subplots(figsize=(11, 10))
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 10.2)
    ax.axis("off")

    w, h = 3.3, 1.15
    hop(ax, 5.5, 9.55, "Bài báo Kassem (2022)\nkhông công bố dữ liệu gốc", "#3d5a80", w=5.2, h=1.0, co=13,
        dam=True, chu_mau="white")
    cot = [
        (1.8, "HƯỚNG 1\nSố liệu đã công bố", "#cfe2f3",
         ["Gõ lại 9 bảng\n(Bảng 5–9, 11–14)",
          "Tính lại RII, PIM, AVE,\nCR, Q², GoF, SE = β/t",
          "Đối chiếu với\nsố in trong bài"]),
        (5.5, "HƯỚNG 2\nDữ liệu mô phỏng", "#fce5cd",
         ["Sinh 314 phiếu theo\ntham số bài báo công bố",
          "α → RII → PIM →\nPLS-SEM bậc 2",
          "Bootstrap 5000 lần, HTMT,\nđổi seed, đổi cỡ mẫu"]),
        (9.2, "HƯỚNG 3\nDữ liệu thật Aceh", "#d9d2e9",
         ["68 nhà thầu, 60 yếu tố\n(Rauzana, 2021)",
          "Mô tả, α, RII,\nloại câu yếu (Hình 6)",
          "PLS-SEM bậc 2, bootstrap\n5000 lần, kiểm định H1–H10"]),
    ]
    y_bus_tren, y_bus_duoi = 8.55, 1.65
    mui_ten(ax, 5.5, 9.05, 5.5, y_bus_tren, dau=False)
    mui_ten(ax, cot[0][0], y_bus_tren, cot[-1][0], y_bus_tren, dau=False)
    for x, tieu_de, mau, buoc in cot:
        mui_ten(ax, x, y_bus_tren, x, 8.1)
        hop(ax, x, 7.5, tieu_de, mau, w=w, h=h, co=13, dam=True)
        y_truoc = 7.5 - h / 2
        for k, chu in enumerate(buoc):
            y = 5.95 - k * 1.55
            mui_ten(ax, x, y_truoc, x, y + h / 2)
            hop(ax, x, y, chu, "white", w=w, h=h, co=11.5)
            y_truoc = y - h / 2
        mui_ten(ax, x, y_truoc, x, y_bus_duoi, dau=False)
    mui_ten(ax, cot[0][0], y_bus_duoi, cot[-1][0], y_bus_duoi, dau=False)
    mui_ten(ax, 5.5, y_bus_duoi, 5.5, 1.1)
    hop(ax, 5.5, 0.6, "So sánh với bài báo: chỗ khớp, chỗ lệch, nguyên nhân (Mục 3.6)", "#d9ead3",
        w=8.6, h=0.9, co=13, dam=True)

    fig.tight_layout()
    fig.savefig(OUT / "quy_trinh_tai_hien.png", dpi=200, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    ve_so_do_tu_duy()
    ve_mo_hinh()
    ve_quy_trinh()
    print("Đã vẽ:", *sorted(p.name for p in OUT.glob("*.png")))
