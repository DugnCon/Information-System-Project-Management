"""Tổng hợp mức đóng góp của từng miền tri thức vào thất bại khi ra mắt.

Ba chỉ số nguyên nhân, đều đã tính ở các script khác:
  (1) số phát hiện OIG theo miền chính (nguyen_nhan_goc.py, mã hóa G19);
  (2) tổng điểm S = P x I của các rủi ro theo miền (rui_ro.py, G12);
  (3) mức giảm P(kịp 1/10/2013) khi bỏ biện pháp thuộc miền khỏi kế hoạch cải tiến (mo_phong_tien_do.py, G11).
Mỗi chỉ số chuẩn hóa về [0, 1] bằng cách chia cho giá trị lớn nhất; điểm tổng hợp là trung bình cộng (trọng số
bằng nhau, G20). Kiểm tra độ vững: xếp hạng theo trung bình thứ hạng (Borda) và bỏ lần lượt từng chỉ số.
Chạy sau các script trên: python src/tong_hop_mien.py
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from chung import BANG, MAU, luu_bang, luu_hinh, so_vn

MIEN = ["Tích hợp", "Phạm vi", "Tiến độ", "Chi phí", "Chất lượng", "Nguồn lực", "Truyền thông", "Rủi ro",
        "Mua sắm", "Các bên liên quan"]
# Biện pháp -> miền, như Bảng so sánh kế hoạch gốc và cải tiến (chương 3)
BP_MIEN = {"C1": "Tích hợp", "C2": "Tích hợp", "C3": "Chất lượng", "C4": "Phạm vi", "C5": "Mua sắm",
           "C6": "Mua sắm"}
# Bằng chứng định lượng khác (từ các phân tích của báo cáo)
KHAC = {
    "Tích hợp": "Không có đơn vị tích hợp: 66 kênh thay vì 12 (kênh truyền thông)",
    "Phạm vi": "Cắt phạm vi 5-42 ngày trước ra mắt; SHOP trễ 410 ngày",
    "Tiến độ": "SPI(t) 0,63-0,92; P(kịp hạn) < 0,01%; nén tối đa vẫn trễ (nén tiến độ)",
    "Chi phí": "CPI hàm ý 0,56; EVM CPI 0,35-0,66",
    "Chất lượng": "Kiểm thử tải 5 ngày trước ra mắt; chỉ số găng của G lớn nhất (rho = 0,70)",
    "Nguồn lực": "Thêm 60 người (117%) ở tháng 22: kênh 1.275 -> 6.105; vẫn trễ 58 ngày (Brooks)",
    "Truyền thông": "18 cảnh báo không đến người quyết định",
    "Rủi ro": "EMV: ra mắt đầy đủ kém nhất khi P(sập) > 7%",
    "Mua sắm": "FFM tăng 256,9%; vượt chi 28 triệu USD; hạ tầng ký muộn làm F găng",
    "Các bên liên quan": "Hướng dẫn bang chậm; 62% dân không biết sàn mở",
}


def main():
    pa = pd.read_csv(BANG / "pareto_theo_mien.csv").set_index("mien")["so_phat_hien"]
    rr = pd.read_csv(BANG / "risk_register.csv").groupby("mien_tri_thuc")["diem"].sum()
    mc = pd.read_csv(BANG / "mc_ket_qua.csv").set_index("phuong_an")["p_kip_1_10_2013"]
    p_ct = mc["Kế hoạch cải tiến (C1-C6)"]
    giam = pd.Series(0.0, index=MIEN)
    for c, m in BP_MIEN.items():
        giam[m] += (p_ct - mc[f"Cải tiến bỏ {c}"]) * 100

    df = pd.DataFrame(index=MIEN)
    df["so_phat_hien_oig"] = pa.reindex(MIEN).fillna(0)
    df["diem_rui_ro_pim"] = rr.reindex(MIEN).fillna(0)
    df["giam_p_kip_han_dpt"] = giam.round(1)
    chi_so = ["so_phat_hien_oig", "diem_rui_ro_pim", "giam_p_kip_han_dpt"]
    chuan = df[chi_so] / df[chi_so].max()
    df["diem_tong_hop"] = chuan.mean(axis=1).round(3)
    df["hang"] = df.diem_tong_hop.rank(ascending=False, method="min").astype(int)
    df["hang_borda"] = df[chi_so].rank(ascending=False, method="average").mean(axis=1).rank(method="min").astype(int)
    for c in chi_so:
        con = [x for x in chi_so if x != c]
        df[f"hang_bo_{c}"] = chuan[con].mean(axis=1).rank(ascending=False, method="min").astype(int)
    df["bang_chung_khac"] = pd.Series(KHAC)
    df = df.sort_values("diem_tong_hop", ascending=False)
    df.index.name = "mien"
    luu_bang(df.reset_index(), "tong_hop_mien")

    # Hình: bản đồ nhiệt các chỉ số chuẩn hóa
    ve = chuan.loc[df.index].copy()
    ve["Điểm tổng hợp"] = df.diem_tong_hop
    ve.columns = ["Phát hiện OIG\n(Pareto)", "Điểm rủi ro\n(PIM)", "Giảm P(kịp hạn)\n(Monte Carlo)",
                  "Điểm tổng hợp"]
    goc = df[chi_so + ["diem_tong_hop"]]
    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    ax.imshow(ve.values, cmap="Blues", vmin=0, vmax=1.15, aspect="auto")
    for i in range(ve.shape[0]):
        for j in range(ve.shape[1]):
            v = goc.iloc[i, j]
            txt = so_vn(v, 2) if j == 3 else so_vn(v, 1 if j == 2 else 0)
            ax.text(j, i, txt, ha="center", va="center", fontsize=8,
                    color="white" if ve.values[i, j] > 0.6 else "black")
    ax.set_xticks(range(ve.shape[1]))
    ax.set_xticklabels(ve.columns, fontsize=8)
    ax.set_yticks(range(ve.shape[0]))
    ax.set_yticklabels([f"{h}. {m}" for m, h in zip(df.index, df.hang)])
    ax.xaxis.tick_top()
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_title("Đóng góp của các miền tri thức vào thất bại khi ra mắt", pad=34)
    luu_hinh(fig, "tong_hop_mien")
    print(df.drop(columns="bang_chung_khac").to_string())


if __name__ == "__main__":
    main()
