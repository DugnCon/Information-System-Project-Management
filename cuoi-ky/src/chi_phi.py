"""Chi phí: đường cơ sở chi phí, mức tăng từng hợp đồng, CPI hàm ý, EVM tại ngày ra mắt và phân tích độ nhạy.

Số từ nguồn: data/hop_dong.csv (OIG tr. 42-43, EN 57, 97-99).
Giả định (xem bảng gia_dinh trong chương 3):
  G5  Ngân sách 464 triệu USD được kế hoạch chi trong 30 tháng 10/2011-3/2014 (hết kỳ đăng ký 1),
      dạng đường S (Beta(2,2) tích lũy); độ nhạy: phân bổ tuyến tính.
  G6  Đến 1/10/2013 khối lượng hoàn thành (EV) = 60% phạm vi ban đầu; độ nhạy 50-70%.
  G7  Đến 1/10/2013 đã chi (AC) 70% của 824 triệu USD; độ nhạy 60-80%.
Chạy: python src/chi_phi.py
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import beta

from chung import DATA, MAU, D, HAN_GOC, HAN_RA_MAT, luu_bang, luu_hinh, ngay_tu_thang, so_vn, thang_tu_ky

BAC = 464.0
EAC_BAO_CAO = 824.0
THANG_KH = 30.0                    # 10/2011-3/2014
T_RA_MAT = 24.0                    # 1/10/2013
EV_PHAN_TRAM = 0.60
AC_PHAN_TRAM = 0.70


def pv(t, kieu="S"):
    x = np.clip(np.asarray(t, float) / THANG_KH, 0, 1)
    return BAC * (beta.cdf(x, 2, 2) if kieu == "S" else x)


def hop_dong():
    hd = pd.read_csv(DATA / "hop_dong.csv")
    ffm, hub, tong = hd.iloc[0], hd.iloc[1], hd.iloc[2]
    dong = [("FFM", "CGI Federal", ffm.gia_tri_ban_dau_trieu_usd, ffm.gia_tri_cap_nhat_trieu_usd, "nguồn"),
            ("Data Services Hub", "QSSI", hub.gia_tri_ban_dau_trieu_usd, hub.gia_tri_cap_nhat_trieu_usd, "nguồn"),
            ("4 hợp đồng còn lại", "không nêu tên",
             tong.gia_tri_ban_dau_trieu_usd - ffm.gia_tri_ban_dau_trieu_usd - hub.gia_tri_ban_dau_trieu_usd,
             tong.gia_tri_cap_nhat_trieu_usd - ffm.gia_tri_cap_nhat_trieu_usd - hub.gia_tri_cap_nhat_trieu_usd,
             "tính hiệu từ nguồn"),
            ("Tổng 6 hợp đồng chính", "nhiều nhà thầu", tong.gia_tri_ban_dau_trieu_usd,
             tong.gia_tri_cap_nhat_trieu_usd, "nguồn")]
    df = pd.DataFrame(dong, columns=["hop_dong", "nha_thau", "BAC_trieu_usd", "EAC_dau_2014_trieu_usd", "loai_so"])
    df["tang_trieu_usd"] = df.EAC_dau_2014_trieu_usd - df.BAC_trieu_usd
    df["tang_phan_tram"] = 100 * df.tang_trieu_usd / df.BAC_trieu_usd
    df["boi_so"] = df.EAC_dau_2014_trieu_usd / df.BAC_trieu_usd
    df["CPI_ham_y"] = df.BAC_trieu_usd / df.EAC_dau_2014_trieu_usd    # công thức (3.x): EAC = BAC/CPI
    df["VAC_trieu_usd"] = df.BAC_trieu_usd - df.EAC_dau_2014_trieu_usd
    df["ty_trong_BAC_phan_tram"] = 100 * df.BAC_trieu_usd / BAC
    df["ty_trong_tang_phan_tram"] = 100 * df.tang_trieu_usd / (EAC_BAO_CAO - BAC)
    return df


def evm(ev_pt=EV_PHAN_TRAM, ac_pt=AC_PHAN_TRAM, kieu="S", t=T_RA_MAT):
    PV = float(pv(t, kieu))
    EV = ev_pt * BAC
    AC = ac_pt * EAC_BAO_CAO
    CPI, SPI = EV / AC, EV / PV
    return {"PV": PV, "EV": EV, "AC": AC, "CV": EV - AC, "SV": EV - PV, "CPI": CPI, "SPI": SPI,
            "EAC_BAC_chia_CPI": BAC / CPI, "EAC_AC_cong_con_lai": AC + (BAC - EV),
            "EAC_CPI_x_SPI": AC + (BAC - EV) / (CPI * SPI), "VAC": BAC - BAC / CPI,
            "TCPI": (BAC - EV) / (BAC - AC) if BAC > AC else np.nan}


def lich_lam_viec_kiem_duoc():
    """SPI(t) theo Earned Schedule cho các mốc có ngày kế hoạch/thực tế từ nguồn (công thức SPI(t) = ES/AT)."""
    goc = D("2011-09-30")
    m = lambda d: thang_tu_ky(d)
    dong = [
        ("Website hoạt động ổn định so với kế hoạch ra mắt 1/10/2013", D("2013-10-01"), D("2013-12-01"), "nguồn"),
        ("Website hoạt động ổn định so với kế hoạch ban đầu 1/7/2013", D("2013-07-01"), D("2013-12-01"), "nguồn"),
        ("ATO đầy đủ FFM so với kế hoạch trước ra mắt", D("2013-09-27"), D("2014-03-12"), "giả định G4"),
        ("Đủ phạm vi (SHOP) so với kế hoạch 1/10/2013", D("2013-10-01"), D("2014-11-15"), "nguồn"),
        ("Kiểm thử end-to-end FFM so với kế hoạch trước ra mắt", D("2013-09-20"), D("2014-11-14"), "giả định G3"),
    ]
    return pd.DataFrame([{"moc": t, "ES_thang": m(kh), "AT_thang": m(tt), "SPI_t": m(kh) / m(tt),
                          "loai_ke_hoach": l} for t, kh, tt, l in dong])


def main():
    hd = luu_bang(hop_dong(), "chi_phi_hop_dong")
    print(hd.round(3).to_string(index=False))

    # Đường cơ sở chi phí theo quý
    quy = np.arange(0, THANG_KH + 0.01, 3)
    cb = pd.DataFrame({"thang_tu_10_2011": quy, "ngay": [ngay_tu_thang(q) for q in quy],
                       "PV_luy_ke_S": pv(quy), "PV_luy_ke_tuyen_tinh": pv(quy, "tt")})
    cb["PV_trong_quy_S"] = cb.PV_luy_ke_S.diff().fillna(0)
    luu_bang(cb.round(1), "cost_baseline_quy")

    co_so = evm()
    bang_evm = pd.DataFrame([{"chi_so": k, "gia_tri": v} for k, v in co_so.items()])
    luu_bang(bang_evm.round(3), "evm_ra_mat")
    print(bang_evm.round(3).to_string(index=False))

    # Độ nhạy EVM
    dong = []
    for kieu in ["S", "tt"]:
        for ev in [0.5, 0.6, 0.7]:
            for ac in [0.6, 0.7, 0.8]:
                r = evm(ev, ac, kieu)
                dong.append({"duong_PV": "chữ S" if kieu == "S" else "tuyến tính", "EV_phan_tram": ev * 100,
                             "AC_phan_tram_cua_824": ac * 100, **{k: r[k] for k in
                             ["PV", "EV", "AC", "CPI", "SPI", "EAC_BAC_chia_CPI", "EAC_AC_cong_con_lai",
                              "EAC_CPI_x_SPI"]}})
    dn = luu_bang(pd.DataFrame(dong).round(3), "evm_do_nhay")
    print(dn[["duong_PV", "EV_phan_tram", "AC_phan_tram_cua_824", "CPI", "SPI", "EAC_BAC_chia_CPI"]]
          .to_string(index=False))
    print("CPI range", dn.CPI.min(), dn.CPI.max(), "SPI range", dn.SPI.min(), dn.SPI.max())

    es = luu_bang(lich_lam_viec_kiem_duoc(), "spi_t_earned_schedule")
    print(es.round(3).to_string(index=False))

    # Hình 1: mức tăng hợp đồng
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 3.8), gridspec_kw={"width_ratios": [1.4, 1]})
    h = hd.iloc[:3]
    y = np.arange(len(h))
    ax1.barh(y + 0.2, h.BAC_trieu_usd, 0.38, color=MAU["nhat"], label="Ước tính ban đầu (BAC)")
    ax1.barh(y - 0.2, h.EAC_dau_2014_trieu_usd, 0.38, color=MAU["xanh"], label="Cập nhật đầu 2014")
    for i, r in enumerate(h.itertuples()):
        ax1.text(r.EAC_dau_2014_trieu_usd + 5, i - 0.2, f"+{r.tang_phan_tram:.0f}% (×{r.boi_so:.2f})".replace(".", ","),
                 va="center", fontsize=8)
    ax1.set_yticks(y, [f"{a}\n({b})" for a, b in zip(h.hop_dong, h.nha_thau)], fontsize=8)
    ax1.invert_yaxis()
    ax1.set_xlabel("Triệu USD")
    ax1.set_xlim(0, 520)
    ax1.legend(fontsize=7.5, loc="lower right")
    ax1.set_title("Giá trị hợp đồng: ban đầu và đầu 2014 (tổng 464 → 824)")
    ax2.pie(h.tang_trieu_usd, labels=[f"{a}\n{b:.0f} tr ({c:.0f}%)" for a, b, c in
                                       zip(h.hop_dong, h.tang_trieu_usd, h.ty_trong_tang_phan_tram)],
            colors=[MAU["do"], MAU["cam"], MAU["xam"]], startangle=90, textprops={"fontsize": 7.5},
            wedgeprops={"width": 0.45})
    ax2.set_title("Đóng góp vào khoản tăng 360 triệu USD")
    luu_hinh(fig, "chi_phi_hop_dong")

    # Hình 2: đường cơ sở chi phí và EVM tại ngày ra mắt
    t = np.linspace(0, THANG_KH, 200)
    fig, ax = plt.subplots(figsize=(8.5, 4))
    ax.plot(t, pv(t), color=MAU["xanh"], lw=2, label="PV: đường cơ sở chi phí (chữ S, giả định G5)")
    ax.plot(t, pv(t, "tt"), color=MAU["xanh"], lw=1, ls=":", label="PV tuyến tính (độ nhạy)")
    ax.axhline(BAC, color=MAU["xanh"], lw=0.8, ls="--")
    ax.axhline(EAC_BAO_CAO, color=MAU["do"], lw=0.8, ls="--")
    ax.text(0.3, BAC + 12, "BAC = 464", fontsize=8, color=MAU["xanh"])
    ax.text(0.3, EAC_BAO_CAO + 12, "EAC báo cáo đầu 2014 = 824", fontsize=8, color=MAU["do"])
    ax.plot([T_RA_MAT], [co_so["PV"]], "o", color=MAU["xanh"])
    ax.plot([T_RA_MAT], [co_so["EV"]], "s", color=MAU["luc"], label=f"EV tại 1/10/2013 = {co_so['EV']:.0f} (G6)")
    ax.plot([T_RA_MAT], [co_so["AC"]], "^", color=MAU["do"], label=f"AC tại 1/10/2013 = {co_so['AC']:.0f} (G7)")
    ax.annotate(f"CPI = {co_so['CPI']:.2f}\nSPI = {co_so['SPI']:.2f}".replace(".", ","),
                (T_RA_MAT, co_so["EV"]), xytext=(T_RA_MAT - 9, co_so["EV"] + 220), fontsize=8,
                arrowprops=dict(arrowstyle="->", color="#555"))
    ax.axvline(T_RA_MAT, color="#333", lw=0.7, ls=":")
    ax.set_xticks(range(0, 31, 3), [ngay_tu_thang(x).strftime("%m/%Y") for x in range(0, 31, 3)], fontsize=7.5)
    ax.set_ylabel("Triệu USD (lũy kế)")
    ax.set_ylim(0, 900)
    ax.legend(fontsize=7.5, loc="upper left", bbox_to_anchor=(0, 0.93))
    ax.set_title("Đường cơ sở chi phí 6 hợp đồng chính và EVM tại ngày ra mắt")
    luu_hinh(fig, "evm_duong_s")

    # Hình 3: độ nhạy CPI/SPI
    fig, axs = plt.subplots(1, 2, figsize=(9, 3.2))
    s = dn[dn.duong_PV == "chữ S"]
    for ax, cot, ten in [(axs[0], "CPI", "CPI"), (axs[1], "EAC_BAC_chia_CPI", "EAC = BAC/CPI (triệu USD)")]:
        bang = s.pivot(index="EV_phan_tram", columns="AC_phan_tram_cua_824", values=cot)
        im = ax.imshow(bang.values, cmap="RdYlGn" if cot == "CPI" else "RdYlGn_r", aspect="auto")
        for i in range(bang.shape[0]):
            for j in range(bang.shape[1]):
                v = bang.values[i, j]
                ax.text(j, i, f"{v:.2f}".replace(".", ",") if cot == "CPI" else so_vn(v), ha="center",
                        va="center", fontsize=8)
        ax.set_xticks(range(3), [f"{int(c)}%" for c in bang.columns])
        ax.set_yticks(range(3), [f"{int(c)}%" for c in bang.index])
        ax.set_xlabel("AC đến 1/10/2013 (% của 824)")
        ax.set_ylabel("EV (% phạm vi ban đầu)")
        ax.set_title(ten)
    luu_hinh(fig, "evm_do_nhay")


if __name__ == "__main__":
    main()
