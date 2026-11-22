"""Các phân tích bổ sung:
1. Bản đồ nhiệt các mốc theo miền tri thức và nửa năm (dòng thời gian OIG).
2. Kiểm tra hội tụ của mô phỏng Monte Carlo (sai số chuẩn của xác suất kịp hạn).
3. Thư mục học: tuổi tài liệu tham chiếu (chỉ số Price), luật Bradford cho nơi đăng
   của các bài trích dẫn, kiểm định chi bình phương giữa hướng nghiên cứu và giai đoạn.
"""
import runpy
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

from chung import BANG, DATA, HINH, MAU, HAN_RA_MAT, NGAY_KY, luu_bang, plt, so_vn, dau_phay

GOC = Path(__file__).resolve().parent

TEN_NHOM = {"pham_vi": "Phạm vi", "tien_do": "Tiến độ", "chi_phi": "Chi phí", "chat_luong": "Chất lượng",
            "nguon_luc": "Nguồn lực", "truyen_thong": "Truyền thông", "rui_ro": "Rủi ro",
            "mua_sam": "Mua sắm", "ben_lien_quan": "Các bên liên quan", "tich_hop": "Tích hợp"}


# ---------------------------------------------------------------- 1. dòng thời gian
def dong_thoi_gian():
    m = pd.read_csv(DATA / "moc_thoi_gian.csv")
    m["ngay"] = pd.to_datetime(m["ngay"])
    m["mien"] = m["nhom"].map(TEN_NHOM)
    m["nua_nam"] = m["ngay"].dt.year.astype(str) + "-H" + np.where(m["ngay"].dt.month <= 6, "1", "2")
    bang = pd.crosstab(m["mien"], m["nua_nam"])
    bang = bang.loc[bang.sum(axis=1).sort_values(ascending=False).index]
    luu_bang(bang, "moc_theo_mien_nua_nam", index=True)

    # tỷ lệ mốc nằm trong 12 tháng trước ngày ra mắt, theo miền
    han = pd.Timestamp(HAN_RA_MAT)
    truoc = m[m["ngay"] < han]
    cuoi = truoc["ngay"] >= han - pd.DateOffset(months=12)
    ty_le = (truoc.assign(cuoi=cuoi).groupby("mien")
             .agg(so_moc_truoc_ra_mat=("cuoi", "size"), trong_12_thang_cuoi=("cuoi", "sum")))
    ty_le["ty_le_pct"] = (100 * ty_le.trong_12_thang_cuoi / ty_le.so_moc_truoc_ra_mat).round(1)
    tong = pd.DataFrame({"so_moc_truoc_ra_mat": [len(truoc)], "trong_12_thang_cuoi": [int(cuoi.sum())],
                         "ty_le_pct": [round(100 * cuoi.mean(), 1)]}, index=["Tất cả"])
    ty_le = pd.concat([ty_le.sort_values("so_moc_truoc_ra_mat", ascending=False), tong])
    luu_bang(ty_le, "moc_12_thang_cuoi", index=True)

    fig, ax = plt.subplots(figsize=(8.5, 3.6))
    im = ax.imshow(bang.values, cmap="Blues", aspect="auto")
    ax.set_xticks(range(bang.shape[1]))
    ax.set_xticklabels([c.replace("-H", " nửa ") for c in bang.columns], rotation=45, ha="right")
    ax.set_yticks(range(bang.shape[0]))
    ax.set_yticklabels(bang.index)
    vmax = bang.values.max()
    for i in range(bang.shape[0]):
        for j in range(bang.shape[1]):
            v = bang.values[i, j]
            if v:
                ax.text(j, i, v, ha="center", va="center", fontsize=8,
                        color="white" if v > vmax / 2 else "black")
    vi_tri = list(bang.columns).index("2013-H2")
    ax.axvline(vi_tri - 0.5, color=MAU["do"], lw=1.2, ls="--")
    ax.text(vi_tri - 0.45, -0.7, "nửa năm có ngày ra mắt 1/10/2013 →", color=MAU["do"], fontsize=8, va="bottom")
    ax.set_xlabel("Nửa năm")
    for s in ax.spines.values():
        s.set_visible(False)
    fig.colorbar(im, ax=ax, label="Số mốc", shrink=0.8)
    fig.savefig(HINH / "moc_theo_mien_nua_nam.png")
    plt.close(fig)
    return bang, ty_le


# ---------------------------------------------------------------- 2. hội tụ Monte Carlo
def hoi_tu_mc():
    mp = runpy.run_path(str(GOC / "mo_phong_tien_do.py"))
    han = mp["HAN"]
    dong, duong = [], {}
    for nhan, bp in [("Kế hoạch cải tiến", ("C1", "C2", "C3", "C4", "C5", "C6")), ("Kế hoạch gốc", ())]:
        kq = mp["chay"](bien_phap=bp)[0]
        kip = (kq <= han).astype(float)
        n = np.arange(1, len(kip) + 1)
        p_chay = np.cumsum(kip) / n
        duong[nhan] = p_chay
        for k in [1000, 2000, 5000, 10000, 20000]:
            p = kip[:k].mean()
            se = np.sqrt(p * (1 - p) / k)
            p50 = np.median(kq[:k])
            # sai số chuẩn của trung vị qua bootstrap 500 lần
            rng = np.random.default_rng(1)
            boot = [np.median(rng.choice(kq[:k], k)) for _ in range(500)]
            dong.append({"phuong_an": nhan, "so_vong": k, "p_kip_han": round(p, 4), "se_p": round(se, 4),
                         "ci95_thap": round(max(p - 1.96 * se, 0), 4), "ci95_cao": round(min(p + 1.96 * se, 1), 4),
                         "p50_thang": round(p50, 3), "se_p50_ngay": round(np.std(boot) * 30.44, 1)})
    bang = luu_bang(pd.DataFrame(dong), "mc_hoi_tu")

    fig, ax = plt.subplots(figsize=(7.5, 3.2))
    p = duong["Kế hoạch cải tiến"]
    n = np.arange(1, len(p) + 1)
    se = np.sqrt(p * (1 - p) / n)
    ax.plot(n, p, color=MAU["xanh"], lw=1.2, label="Ước lượng tích lũy")
    ax.fill_between(n, p - 1.96 * se, p + 1.96 * se, color=MAU["nhat"], alpha=0.6, label="Khoảng tin cậy 95%")
    ax.axhline(p[-1], color=MAU["xam"], ls=":", lw=1)
    ax.set_xscale("log")
    ax.set_xlim(100, len(p))
    ax.set_ylim(0.6, 0.85)
    ax.set_xlabel("Số vòng lặp (thang log)")
    ax.set_ylabel("P(kịp 1/10/2013)")
    ax.legend(loc="lower right", frameon=False)
    dau_phay(fig)
    fig.savefig(HINH / "mc_hoi_tu.png")
    plt.close(fig)
    return bang


# ---------------------------------------------------------------- 3. thư mục học
def thu_muc_hoc():
    ket = []
    # 3a. tuổi tài liệu tham chiếu của bài trục (xuất bản 2016)
    t = pd.read_csv(DATA / "tai_lieu_tham_chieu.csv")
    nam = t["nam"].dropna()
    tuoi = 2016 - nam
    price = (tuoi <= 5).mean()
    ket += [("Số tài liệu tham chiếu có năm", len(nam)), ("Tuổi trung vị (năm)", float(tuoi.median())),
            ("Tuổi trung bình (năm)", round(float(tuoi.mean()), 1)),
            ("Chỉ số Price: tỷ lệ tuổi ≤ 5 năm (2011-2015)", round(100 * price, 1)),
            ("Tỷ lệ xuất bản sau 2010", round(100 * (nam > 2010).mean(), 1))]

    # 3b. luật Bradford trên nơi đăng của các bài trích dẫn
    c = pd.read_csv(DATA / "bai_trich_dan.csv")
    nd = c["noi_dang"].dropna().value_counts()
    tong = nd.sum()
    luy_ke = nd.cumsum()
    vung = np.where(luy_ke <= tong / 3 + 0.5, 1, np.where(luy_ke <= 2 * tong / 3 + 0.5, 2, 3))
    # nơi đăng làm vượt ngưỡng 1/3 vẫn thuộc vùng lõi
    vung = pd.Series(vung, index=nd.index)
    for v in (1, 2):
        dau_vung_sau = (vung > v).idxmax()
        if luy_ke[dau_vung_sau] - nd[dau_vung_sau] < v * tong / 3:
            vung[dau_vung_sau] = v
    bradford = pd.DataFrame({"so_bai": nd, "luy_ke": luy_ke, "vung": vung})
    luu_bang(bradford.rename_axis("noi_dang"), "bradford_noi_dang", index=True)
    tom = bradford.groupby("vung").agg(so_noi_dang=("so_bai", "size"), so_bai=("so_bai", "sum"))
    he_so = (tom.so_noi_dang.iloc[1] / tom.so_noi_dang.iloc[0], tom.so_noi_dang.iloc[2] / tom.so_noi_dang.iloc[1])
    tom["ty_le_so_noi_dang_voi_vung_truoc"] = [np.nan, round(he_so[0], 2), round(he_so[1], 2)]
    luu_bang(tom, "bradford_vung", index=True)
    ket += [("Số bài có nơi đăng", int(tong)), ("Số nơi đăng khác nhau", len(nd)),
            ("Nơi đăng chỉ có 1 bài (%)", round(100 * (nd == 1).mean(), 1))]

    # 3c. hướng nghiên cứu x giai đoạn: chi bình phương và V của Cramér
    pt = runpy.run_path(str(GOC / "phan_tich_tai_lieu.py"))
    c["huong"] = c["tieu_de"].fillna("").map(pt["gan_huong"])
    c = c.dropna(subset=["nam"])
    c["giai_doan"] = np.where(c["nam"] <= 2019, "2016-2019", "2020 trở đi")
    bang = pd.crosstab(c["huong"], c["giai_doan"])
    chi2, p, dof, ky_vong = stats.chi2_contingency(bang)
    v = np.sqrt(chi2 / (bang.values.sum() * (min(bang.shape) - 1)))
    phan_tram = (100 * bang / bang.sum()).round(1).add_suffix(" (%)")
    du_chuan = pd.DataFrame((bang.values - ky_vong) / np.sqrt(ky_vong), index=bang.index,
                            columns=[f"du_chuan_{x}" for x in bang.columns]).round(2)
    luu_bang(pd.concat([bang, phan_tram, du_chuan], axis=1), "huong_theo_giai_doan", index=True)
    ket += [("Chi bình phương hướng x giai đoạn", round(chi2, 2)), ("Bậc tự do", dof),
            ("Giá trị p", round(p, 4)), ("V của Cramér", round(v, 3)),
            ("Số ô có tần số kỳ vọng < 5", int((ky_vong < 5).sum()))]
    luu_bang(pd.DataFrame(ket, columns=["chi_so", "gia_tri"]), "thu_muc_hoc_chi_so")

    # hình: (a) phân bố tuổi tham chiếu, (b) đường Bradford
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.2))
    a1.hist(nam, bins=range(1990, 2017), color=MAU["xanh"], edgecolor="white")
    a1.axvspan(2010.5, 2015.5, color=MAU["cam"], alpha=0.15, label="≤ 5 năm trước bài báo")
    a1.set_xlabel("Năm xuất bản tài liệu tham chiếu")
    a1.set_ylabel("Số tài liệu")
    a1.set_title("(a) Tuổi tài liệu tham chiếu")
    a1.legend(frameon=False, loc="upper left")
    x = np.arange(1, len(nd) + 1)
    a2.plot(np.log10(x), luy_ke.values, color=MAU["xanh"], lw=1.5)
    for v_, mau in [(1, MAU["do"]), (2, MAU["cam"])]:
        k = int((vung <= v_).sum())
        a2.axvline(np.log10(k), color=mau, ls="--", lw=1)
        a2.text(np.log10(k) + 0.03, tong * 0.08 * v_, f"hết vùng {v_}\n({k} nơi đăng)", fontsize=7.5, color=mau)
    a2.set_xlabel("log10(thứ hạng nơi đăng)")
    a2.set_ylabel("Số bài lũy kế")
    a2.set_title("(b) Đường Bradford")
    dau_phay(fig)
    from matplotlib.ticker import FuncFormatter
    a1.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{int(x)}"))
    fig.tight_layout()
    fig.savefig(HINH / "thu_muc_hoc.png")
    plt.close(fig)
    return ket, tom, bang


def main():
    bang, ty_le = dong_thoi_gian()
    print(bang.to_string(), "\n", ty_le.to_string())
    print(hoi_tu_mc().to_string())
    ket, tom, huong = thu_muc_hoc()
    for k, v in ket:
        print(f"{k}: {v}")
    print(tom.to_string())
    print(huong.to_string())


if __name__ == "__main__":
    main()
