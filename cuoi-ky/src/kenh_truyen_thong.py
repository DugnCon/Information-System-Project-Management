"""Số kênh truyền thông n(n-1)/2 (Schwalbe 2019, tr. 396) trước và sau khi có đơn vị tích hợp QSSI (24/10/2013).

Số đầu mối lấy từ nguồn: 51 người + 60 người điều thêm (OIG tr. 25); 6 đơn vị CMS tham gia CCIIO, OIS, OAGM, OFM, OC,
CMCS (OIG tr. 7-8, 67); 6 hợp đồng chính (OIG tr. 42); 60 hợp đồng của Federal Marketplace (OIG tr. 13);
3 đầu mối chỉ đạo hợp đồng GTL, CO, COR (OIG tr. 14). Cách nối mạng (lưới đầy đủ, hub-and-spoke) là mô hình của báo cáo (G19).
Chạy: python src/kenh_truyen_thong.py
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from chung import MAU, luu_bang, luu_hinh, so_vn


def kenh(n):
    return n * (n - 1) // 2


def main():
    dong = [
        # nhom, mo ta, n, truoc, sau, mo hinh sau, nguon
        ("Đội dự án CMS", "51 người -> 111 người sau khi điều thêm 60 người (7-8/2013)", "51 -> 111",
         kenh(51), kenh(111), "Lưới đầy đủ (chỉ đổi n)", "OIG tr. 25"),
        ("Chỉ đạo một hợp đồng", "Nhà thầu + GTL, CO, COR -> nhà thầu + một COR chỉ định bằng văn bản", "4 -> 2",
         kenh(4), kenh(2), "Một đầu mối", "OIG tr. 14"),
        ("Đầu mối tổ chức", "6 đơn vị CMS + 6 hợp đồng chính", "12",
         kenh(12), 12, "Hub-and-spoke qua đơn vị tích hợp", "OIG tr. 7-8, 42, 67"),
        ("Đầu mối tổ chức (hỗn hợp)", "6 đơn vị CMS vẫn nối lưới; 6 hợp đồng nối qua đơn vị tích hợp; 1 kênh tích hợp - CMS",
         "12", kenh(12), kenh(6) + 6 + 1, "Hỗn hợp", "OIG tr. 7-8, 42, 55"),
        ("Toàn bộ hợp đồng", "6 đơn vị CMS + 60 hợp đồng (cận trên)", "66",
         kenh(66), 66, "Hub-and-spoke qua đơn vị tích hợp", "OIG tr. 13"),
    ]
    df = pd.DataFrame(dong, columns=["nhom", "mo_ta", "n", "kenh_truoc", "kenh_sau", "mo_hinh_sau", "nguon"])
    df["thay_doi_pct"] = ((df.kenh_sau - df.kenh_truoc) / df.kenh_truoc * 100).round(1)
    luu_bang(df, "kenh_truyen_thong")

    fig, axs = plt.subplots(1, 3, figsize=(10, 3.3), gridspec_kw=dict(width_ratios=[1.3, 1, 1]))
    ax = axs[0]
    n = np.arange(2, 121)
    ax.plot(n, n * (n - 1) / 2, color=MAU["xanh"], lw=1.6, label="Lưới đầy đủ n(n-1)/2")
    ax.plot(n, n, color=MAU["luc"], lw=1.4, ls="--", label="Hub-and-spoke: n")
    for x, nhan, dy in [(12, "12 đầu mối", 500), (51, "51 người", 600), (66, "66 đầu mối", 700),
                        (111, "111 người", -900)]:
        y = kenh(x)
        ax.plot(x, y, "o", color=MAU["cam"], ms=4)
        ax.annotate(f"{nhan}: {so_vn(y)}", (x, y), xytext=(x - 3, y + dy), fontsize=7, ha="right",
                    arrowprops=dict(arrowstyle="-", color=MAU["xam"], lw=0.5))
    ax.set_xlabel("Số đầu mối n")
    ax.set_ylabel("Số kênh")
    ax.legend(frameon=False, fontsize=7, loc="upper left")
    ax.set_title("Số kênh theo số đầu mối")

    goc = np.linspace(0, 2 * np.pi, 13)[:-1]
    xy = np.column_stack([np.cos(goc), np.sin(goc)])
    mau_nut = [MAU["xanh"]] * 6 + [MAU["cam"]] * 6
    for ax, tieu_de, hub in [(axs[1], f"Trước 24/10/2013: {kenh(12)} kênh", False),
                             (axs[2], "Có đơn vị tích hợp: 12 kênh", True)]:
        ax.axis("off")
        ax.set_aspect("equal")
        if hub:
            for p in xy:
                ax.plot([0, p[0]], [0, p[1]], color=MAU["xam"], lw=0.8)
            ax.plot(0, 0, "s", color=MAU["luc"], ms=11)
            ax.text(0, -0.22, "tích hợp", ha="center", va="top", fontsize=6.5)
        else:
            for i in range(12):
                for j in range(i + 1, 12):
                    ax.plot(xy[[i, j], 0], xy[[i, j], 1], color=MAU["xam"], lw=0.4)
        ax.scatter(xy[:, 0], xy[:, 1], c=mau_nut, s=45, zorder=3)
        ax.set_title(tieu_de, fontsize=9)
    axs[1].text(0, -1.35, "xanh: 6 đơn vị CMS; cam: 6 hợp đồng chính", ha="center", fontsize=6.5)
    fig.tight_layout()
    luu_hinh(fig, "kenh_truyen_thong")
    print(df.to_string())


if __name__ == "__main__":
    main()
