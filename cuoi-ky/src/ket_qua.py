"""Kết quả dự án: số người chọn gói theo thời gian so với mục tiêu CBO, tốc độ trước/sau mốc sửa 1/12/2013,
FFM so với SBM, và dashboard tổng hợp (tiến độ, chi phí, rủi ro, chất lượng, đăng ký).

Số từ nguồn: data/dang_ky.csv (ASPE), mục tiêu CBO 7 triệu (ASPE-11 tr. 2; ASPE-01 tr. 7), 6 triệu (ASPE-05 tr. 6),
số người dùng đồng thời và thời gian hoạt động (OIG tr. 32, 39, 40, 52, 75).
Giả định G8: tỷ lệ FFM/SBM cuối kỳ 1 (31/3/2014) dùng làm mức "bình thường" để ước lượng số người FFM bị hụt
khi website lỗi (ước lượng thô, chỉ để minh họa).
Chạy sau tien_do.py, mo_phong_tien_do.py, chi_phi.py, rui_ro.py: python src/ket_qua.py
"""
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from chung import BANG, DATA, MAU, D, luu_bang, luu_hinh, so_vn

MUC_TIEU_CBO = 7_000_000
MUC_TIEU_CBO_SUA = 6_000_000
BAT_DAU = pd.Timestamp("2013-10-01")
MOC_SUA = pd.Timestamp("2013-11-30")      # số liệu gần mốc 1/12/2013 nhất

# Năng lực hệ thống (OIG): ngày, chỉ số, giá trị, nguồn
NANG_LUC = [
    ("2013-10-01", "Người dùng đồng thời ngày ra mắt (gấp 5 lần dự kiến, sập trong 2 giờ)", 250000, "OIG tr. 32"),
    ("2013-12-01", "Năng lực sau đợt sửa", 35000, "OIG tr. 39"),
    ("2013-12-23", "Đỉnh 23-24/12/2013", 49156, "OIG tr. 40"),
    ("2014-03-31", "Cuối kỳ 1 (thư CMS)", 125000, "OIG tr. 75"),
    ("2014-11-15", "Kỳ 2: tối đa không sập", 250000, "OIG tr. 52"),
]


NHAN_NGAN = {"3.1": "Chốt yêu cầu, chính sách", "3.2": "Bang chốt mô hình sàn", "4.3": "Hoàn thành xây FFM",
             "4.4": "Account Lite", "5.4": "ATO đầy đủ cho FFM", "6.1": "Ra mắt HealthCare.gov",
             "6.2": "Website hoạt động ổn định", "6.3": "Bản tiếng Tây Ban Nha", "6.4": "Hạn đăng ký cho 1/1/2014",
             "6.5": "Kết thúc kỳ đăng ký 1", "6.6": "Website SHOP"}


def dang_ky():
    dk = pd.read_csv(DATA / "dang_ky.csv", parse_dates=["den_ngay"])
    dk = dk.rename(columns={"so_nguoi_chon_goi_luy_ke": "tong"})
    dk["so_ngay_tu_1_10"] = (dk.den_ngay - BAT_DAU).dt.days + 1
    truoc = pd.concat([pd.DataFrame({"den_ngay": [BAT_DAU - pd.Timedelta(days=1)], "tong": [0], "ffm": [0],
                                     "sbm": [0]}), dk[["den_ngay", "tong", "ffm", "sbm"]]]).reset_index(drop=True)
    for c in ["tong", "ffm", "sbm"]:
        dk[f"{c}_moi_ngay"] = (truoc[c].diff().iloc[1:].values /
                               truoc.den_ngay.diff().dt.days.iloc[1:].values)
    dk["ty_le_ffm_phan_tram"] = 100 * dk.ffm / dk.tong
    dk["ffm_tren_sbm"] = dk.ffm / dk.sbm
    dk["phan_tram_muc_tieu_7tr"] = 100 * dk.tong / MUC_TIEU_CBO
    # G8: FFM "bình thường" = SBM × tỷ lệ FFM/SBM tại 31/3/2014
    ty_le = dk.loc[dk.den_ngay == "2014-03-31", "ffm_tren_sbm"].iloc[0]
    dk["ffm_uoc_luong_neu_khong_loi"] = dk.sbm * ty_le
    dk["ffm_hut_uoc_luong"] = (dk.ffm_uoc_luong_neu_khong_loi - dk.ffm).clip(lower=0)
    return dk, ty_le


def toc_do(dk):
    """Tốc độ trung bình mỗi ngày trước và sau mốc 1/12/2013 (đến 31/3/2014)."""
    a = dk[dk.den_ngay == MOC_SUA].iloc[0]
    b = dk[dk.den_ngay == "2014-03-31"].iloc[0]
    n1 = (MOC_SUA - BAT_DAU).days + 1
    n2 = (b.den_ngay - MOC_SUA).days
    dong = []
    for c, ten in [("tong", "Tổng"), ("ffm", "FFM (HealthCare.gov)"), ("sbm", "SBM (sàn bang)")]:
        v1, v2 = a[c] / n1, (b[c] - a[c]) / n2
        dong.append({"nhom": ten, "truoc_1_12_nguoi_ngay": v1, "sau_1_12_nguoi_ngay": v2, "boi_so": v2 / v1,
                     "so_ngay_truoc": n1, "so_ngay_sau": n2})
    return pd.DataFrame(dong)


def ve_dang_ky(dk):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4))
    x = pd.concat([pd.Series([BAT_DAU]), dk.den_ngay])
    for c, ten, mau in [("tong", "Tổng", "#333333"), ("ffm", "FFM (HealthCare.gov)", MAU["xanh"]),
                        ("sbm", "SBM (sàn bang)", MAU["cam"])]:
        y = np.r_[0, dk[c].values] / 1e6
        ax1.plot(x, y, marker="o", ms=3.5, color=mau, label=ten)
    ax1.axhline(7, color=MAU["do"], ls="--", lw=1)
    ax1.axhline(6, color=MAU["do"], ls=":", lw=1)
    ax1.text(pd.Timestamp("2014-01-05"), 7.1, "Dự báo CBO 5/2013: 7 triệu", fontsize=7.5, color=MAU["do"])
    ax1.text(pd.Timestamp("2014-01-05"), 6.1, "CBO sửa 2/2014: 6 triệu", fontsize=7.5, color=MAU["do"])
    ax1.axvline(pd.Timestamp("2013-12-01"), color=MAU["xam"], lw=0.8)
    ax1.text(pd.Timestamp("2013-12-03"), 3.0, "1/12/2013\nwebsite được sửa", fontsize=7, color="#555")
    ax1.plot(dk.den_ngay, dk.ffm_uoc_luong_neu_khong_loi / 1e6, ls="--", color=MAU["xanh"], lw=0.9, alpha=0.7,
             label="FFM ước lượng nếu không lỗi (G8)")
    ax1.set_ylabel("Triệu người chọn gói (lũy kế)")
    ax1.xaxis.set_major_locator(mdates.MonthLocator())
    ax1.xaxis.set_major_formatter(mdates.DateFormatter("%m/%y"))
    ax1.tick_params(axis="x", labelsize=7.5)
    ax1.set_ylim(0, 8.6)
    ax1.legend(fontsize=7, loc="upper left", bbox_to_anchor=(0, 0.85))
    ax1.set_title("Số người chọn gói lũy kế kỳ đăng ký 1")
    # tốc độ mỗi ngày theo kỳ báo cáo
    nhan = [f"đến {d:%d/%m}" for d in dk.den_ngay]
    xx = np.arange(len(dk))
    ax2.bar(xx - 0.2, dk.ffm_moi_ngay / 1e3, 0.4, color=MAU["xanh"], label="FFM")
    ax2.bar(xx + 0.2, dk.sbm_moi_ngay / 1e3, 0.4, color=MAU["cam"], label="SBM")
    ax2b = ax2.twinx()
    ax2b.plot(xx, dk.ty_le_ffm_phan_tram, color="#333", marker="o", ms=3.5, label="Tỷ trọng FFM (%)")
    ax2b.set_ylim(0, 100)
    ax2b.set_ylabel("Tỷ trọng FFM trong tổng lũy kế (%)")
    ax2b.spines["right"].set_visible(True)
    ax2.set_xticks(xx, nhan, fontsize=7, rotation=20)
    ax2.set_ylabel("Nghìn người chọn gói mỗi ngày (bình quân kỳ)")
    ax2.set_title("Tốc độ đăng ký theo kỳ báo cáo")
    h1, l1 = ax2.get_legend_handles_labels()
    h2, l2 = ax2b.get_legend_handles_labels()
    ax2.legend(h1 + h2, l1 + l2, fontsize=7, loc="upper left")
    luu_hinh(fig, "dang_ky_theo_thoi_gian")


def dashboard(dk, td):
    tre = pd.read_csv(BANG / "do_tre_moc.csv")
    hd = pd.read_csv(BANG / "chi_phi_hop_dong.csv")
    rr = pd.read_csv(BANG / "risk_register.csv")
    mc = pd.read_csv(BANG / "mc_ket_qua.csv").set_index("phuong_an")
    es = pd.read_csv(BANG / "spi_t_earned_schedule.csv")

    fig = plt.figure(figsize=(13, 8.2))
    gs = fig.add_gridspec(3, 4, height_ratios=[0.42, 1, 1], hspace=0.5, wspace=0.45, top=0.93)
    # KPI
    kpi = [("SPI(t) mốc website ổn định", f"{es.SPI_t.iloc[0]:.2f}", "trễ 61 ngày so với 1/10/2013", MAU["cam"]),
           ("CPI hàm ý 6 hợp đồng", f"{464 / 824:.2f}", "464 → 824 triệu USD (+78%)", MAU["do"]),
           ("Rủi ro mức cao", f"{(rr.muc == 'Cao').sum()}/{len(rr)}", "đều đã xảy ra trong thực tế", MAU["do"]),
           ("Chọn gói đến 31/3/2014", f"{dk.tong.iloc[-2] / 1e6:.2f} tr".replace(".", ","),
            f"{dk.phan_tram_muc_tieu_7tr.iloc[-2]:.0f}% dự báo CBO 7 triệu", MAU["luc"])]
    for k, (ten, gt, phu, mau) in enumerate(kpi):
        ax = fig.add_subplot(gs[0, k])
        ax.axis("off")
        ax.add_patch(plt.Rectangle((0, 0), 1, 1, transform=ax.transAxes, color="#f5f5f5"))
        ax.text(0.05, 0.78, ten, fontsize=9, color="#444", transform=ax.transAxes)
        ax.text(0.05, 0.3, gt.replace(".", ",") if "tr" not in gt else gt, fontsize=20, weight="bold", color=mau,
                transform=ax.transAxes)
        ax.text(0.05, 0.06, phu, fontsize=7.5, color="#666", transform=ax.transAxes)
    # Tiến độ
    ax = fig.add_subplot(gs[1, 0:2])
    t = tre[tre.tre_ngay.notna() & (tre.baseline.str.startswith("BL1"))].sort_values("tre_ngay")
    mau = [MAU["xam"] if "giả định" in str(l) else (MAU["do"] if d > 0 else MAU["luc"])
           for d, l in zip(t.tre_ngay, t.loai_ke_hoach)]
    ax.barh([f"{w} {NHAN_NGAN.get(str(w), m[:30])}" for w, m in zip(t.wbs, t.moc)], t.tre_ngay, color=mau)
    ax.tick_params(axis="y", labelsize=7)
    ax.set_xlabel("Ngày trễ so với kế hoạch (xám: kế hoạch giả định)")
    ax.set_title("Tiến độ: độ trễ các mốc")
    # Chi phí
    ax = fig.add_subplot(gs[1, 2])
    h = hd.iloc[:3]
    ax.bar(np.arange(3) - 0.2, h.BAC_trieu_usd, 0.4, color=MAU["nhat"], label="Ban đầu")
    ax.bar(np.arange(3) + 0.2, h.EAC_dau_2014_trieu_usd, 0.4, color=MAU["xanh"], label="Đầu 2014")
    for i, p in enumerate(h.tang_phan_tram):
        ax.text(i + 0.2, h.EAC_dau_2014_trieu_usd.iloc[i] + 8, f"+{p:.0f}%", ha="center", fontsize=7.5)
    ax.set_xticks(range(3), ["FFM\n(CGI)", "Hub\n(QSSI)", "4 HĐ\ncòn lại"], fontsize=7.5)
    ax.set_ylabel("Triệu USD")
    ax.legend(fontsize=7)
    ax.set_title("Chi phí hợp đồng")
    # Rủi ro
    ax = fig.add_subplot(gs[1, 3])
    m = np.zeros((5, 5))
    for p, i in zip(rr.P, rr.I):
        m[p - 1, i - 1] += 1
    nen = np.array([[(p + 1) * (i + 1) for i in range(5)] for p in range(5)])
    ax.imshow(np.where(nen >= 15, 2, np.where(nen >= 8, 1, 0)), cmap=plt.matplotlib.colors.ListedColormap(
        ["#b8e0b0", "#ffe08a", "#f4a6a6"]), origin="lower")
    for p in range(5):
        for i in range(5):
            if m[p, i]:
                ax.text(i, p, int(m[p, i]), ha="center", va="center", fontsize=9, weight="bold")
    ax.set_xticks(range(5), range(1, 6))
    ax.set_yticks(range(5), range(1, 6))
    ax.set_xlabel("Tác động")
    ax.set_ylabel("Xác suất")
    ax.set_title("Rủi ro (số rủi ro mỗi ô)")
    # Chất lượng: năng lực đồng thời
    ax = fig.add_subplot(gs[2, 0])
    nl = pd.DataFrame(NANG_LUC, columns=["ngay", "chi_so", "gia_tri", "nguon"])
    ax.bar(range(len(nl)), nl.gia_tri / 1e3, color=[MAU["do"], MAU["cam"], MAU["cam"], MAU["luc"], MAU["luc"]])
    ax.set_xticks(range(len(nl)), ["1/10\n2013\n(nhu cầu,\nsập)", "1/12\n2013", "23/12\n2013", "cuối\nkỳ 1", "kỳ 2"],
                  fontsize=7)
    ax.set_ylabel("Nghìn người dùng đồng thời")
    ax.set_title("Chất lượng: tải đồng thời")
    # Monte Carlo
    ax = fig.add_subplot(gs[2, 1])
    ten = ["Kế hoạch gốc", "Cải tiến C1-C5", "Kế hoạch cải tiến (C1-C6)"]
    gt = [mc.loc[k, "p_kip_1_10_2013"] for k in ten]
    ax.bar(["Gốc", "C1-C5", "C1-C6"], gt, color=[MAU["do"], MAU["nhat"], MAU["xanh"]])
    for i, v in enumerate(gt):
        ax.text(i, v + 0.02, f"{v:.0%}" if v >= 0.0001 else "<0,01%", ha="center", fontsize=8)
    ax.set_ylim(0, 1)
    ax.set_ylabel("P(sẵn sàng trước 1/10/2013)")
    ax.set_title("Monte Carlo: khả năng kịp hạn")
    # Đăng ký
    ax = fig.add_subplot(gs[2, 2:4])
    x = pd.concat([pd.Series([BAT_DAU]), dk.den_ngay])
    ax.plot(x, np.r_[0, dk.tong] / 1e6, marker="o", ms=3, color="#333", label="Tổng")
    ax.plot(x, np.r_[0, dk.ffm] / 1e6, marker="o", ms=3, color=MAU["xanh"], label="FFM")
    ax.plot(x, np.r_[0, dk.sbm] / 1e6, marker="o", ms=3, color=MAU["cam"], label="SBM")
    ax.axhline(7, color=MAU["do"], ls="--", lw=1, label="Dự báo CBO 7 triệu")
    ax.xaxis.set_major_locator(mdates.MonthLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%m/%y"))
    ax.set_ylabel("Triệu người (lũy kế)")
    ax.legend(fontsize=7, loc="upper left")
    ax.set_title(f"Kết quả: chọn gói; FFM tăng {td.boi_so.iloc[1]:.0f} lần tốc độ sau 1/12/2013")
    fig.suptitle("Dashboard dự án HealthCare.gov (2011-2014)", fontsize=13, weight="bold")
    luu_hinh(fig, "dashboard")
    return nl


def main():
    dk, ty_le = dang_ky()
    luu_bang(dk.round(3), "dang_ky_phan_tich")
    td = luu_bang(toc_do(dk).round(2), "toc_do_dang_ky")
    print(dk[["den_ngay", "tong", "ffm", "sbm", "ffm_moi_ngay", "sbm_moi_ngay", "ty_le_ffm_phan_tram",
              "phan_tram_muc_tieu_7tr", "ffm_hut_uoc_luong"]].round(1).to_string(index=False))
    print("ty le FFM/SBM 31/3:", round(ty_le, 3))
    print(td.to_string(index=False))
    ve_dang_ky(dk)
    nl = dashboard(dk, td)
    luu_bang(nl, "nang_luc_he_thong")
    print("8.019.763 / 7 tr =", so_vn(100 * 8019763 / MUC_TIEU_CBO, 1), "%")


if __name__ == "__main__":
    main()
