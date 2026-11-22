"""Nén tiến độ (crashing, fast tracking; Schwalbe 2019, tr. 243) trên mạng CPM 9 hoạt động của kế hoạch gốc.

Phần 1 - lập kế hoạch: quy hoạch tuyến tính tìm chi phí nén nhỏ nhất cho mỗi ngày kết thúc mục tiêu T
  (đường cong thời gian - chi phí). Mức nén tối đa và chi phí/tháng của từng hoạt động là giả định G17
  (không vượt 25% thời lượng, theo nhận xét của Schwalbe tr. 243); chồng lấn kiểm thử G với các nhánh trước tối đa
  1 tháng, mỗi tháng chồng lấn thêm 0,3 tháng làm lại (G18).
Phần 2 - điều thêm người: CMS điều thêm 60 người vào đội 51 người khoảng 2 tháng trước ra mắt (OIG tr. 25-26).
  Mô hình năng suất: lý tưởng (người hoán đổi được, năng lực x111/51) và có hiệu ứng Brooks (tháng đầu năng lực
  chỉ còn 0,8 vì đào tạo; sau đó người mới đạt 50% năng suất) (G17).
Chạy: python src/nen_tien_do.py
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.optimize import linprog

from chung import MAU, luu_bang, luu_hinh, so_vn, ngay_tu_thang
from mo_phong_tien_do import HOAT_DONG, HAN

MA = [h[0] for h in HOAT_DONG]
TRUOC = {h[0]: h[2] for h in HOAT_DONG}
BD = {h[0]: (h[3] or 0.0) for h in HOAT_DONG}
D = {h[0]: h[4][1] for h in HOAT_DONG}          # thời lượng khả dĩ nhất (G9)

# G17: mức nén tối đa (tháng) và chi phí nén (triệu USD/tháng)
NEN = {"A": (0.5, 10), "B": (2.0, 8), "C": (1.5, 8), "D": (3.0, 12), "E1": (3.0, 15), "E2": (0.5, 10),
       "F": (1.5, 6), "G": (0.75, 20), "H": (0.25, 10)}
O_MAX, LAM_LAI, C_O = 1.0, 0.3, 5.0             # G18: chồng lấn tối đa, hệ số làm lại, chi phí/tháng chồng lấn
DOI_CU, DOI_THEM = 51, 60                        # OIG tr. 25


def lp(T=None, o_max=0.0, bat_dau_F=13.0):
    """Biến: s_j (9), x_j (9), o. T=None: tìm ngày kết thúc nhỏ nhất; ngược lại: chi phí nhỏ nhất để kết thúc <= T."""
    n = len(MA)
    idx_s = {m: i for i, m in enumerate(MA)}
    idx_x = {m: n + i for i, m in enumerate(MA)}
    io = 2 * n
    nv = 2 * n + 1
    A, b = [], []
    for j in MA:
        for i in TRUOC[j]:
            r = np.zeros(nv)
            r[idx_s[i]] += 1
            r[idx_x[i]] -= 1
            r[idx_s[j]] -= 1
            if j == "G":
                r[io] -= 1
            A.append(r)
            b.append(-D[i])
    # G -> H có thời lượng G cộng phần làm lại
    r = np.zeros(nv)
    r[idx_s["G"]] = 1
    r[idx_x["G"]] = -1
    r[io] = LAM_LAI
    r[idx_s["H"]] = -1
    A.append(r)
    b.append(-D["G"])
    ket = np.zeros(nv)
    ket[idx_s["H"]] = 1
    ket[idx_x["H"]] = -1
    bd = dict(BD, F=bat_dau_F)
    bounds = [(bd[m], None) for m in MA] + [(0, NEN[m][0]) for m in MA] + [(0, o_max)]
    if T is None:
        res = linprog(ket, A_ub=np.array(A), b_ub=np.array(b), bounds=bounds, method="highs")
        return res.fun + D["H"], res
    A.append(ket)
    b.append(T - D["H"])
    c = np.zeros(nv)
    for m in MA:
        c[idx_x[m]] = NEN[m][1]
    c[io] = C_O
    res = linprog(c, A_ub=np.array(A), b_ub=np.array(b), bounds=bounds, method="highs")
    return (res.fun if res.success else np.nan), res


def duong_cong(o_max, bat_dau_F):
    t_min, _ = lp(None, o_max, bat_dau_F)
    t_max, _ = lp(None, 0.0, bat_dau_F)       # không nén, x = 0 vẫn khả thi: kết thúc nhỏ nhất với nén
    # kết thúc khi không nén: CPM thường
    es, ef = {}, {}
    for m in MA:
        es[m] = max([ef[t] for t in TRUOC[m]] + [dict(BD, F=bat_dau_F)[m]])
        ef[m] = es[m] + D[m]
    t_thuong = ef["H"]
    Ts = np.round(np.arange(t_thuong, t_min - 1e-9, -0.05), 3)
    Ts = np.append(Ts, round(t_min, 3)) if Ts[-1] > t_min + 1e-6 else Ts
    cp = [lp(T, o_max, bat_dau_F)[0] for T in Ts]
    return t_thuong, t_min, pd.DataFrame({"T": Ts, "chi_phi": cp})


# ---- Phần 2: điều thêm người, CPM trong "thang năng lực" tau(t)
def tau(t, t0, kieu):
    """Năng lực lũy kế (tháng-công quy đổi) đến thời điểm t khi điều thêm người từ t0."""
    if t <= t0 or kieu == "khong":
        return t
    if kieu == "ly_tuong":
        return t0 + (t - t0) * (DOI_CU + DOI_THEM) / DOI_CU
    he_so = (DOI_CU + 0.5 * DOI_THEM) / DOI_CU          # Brooks: người mới đạt 50% năng suất
    u = t - t0
    return t0 + 0.8 * min(u, 1.0) + he_so * max(0.0, u - 1.0)


def tau_nguoc(v, t0, kieu):
    lo, hi = 0.0, 60.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if tau(mid, t0, kieu) < v:
            lo = mid
        else:
            hi = mid
    return hi


def ket_thuc_khi_them_nguoi(t0, kieu, o=0.0):
    es, ef = {}, {}
    for m in MA:
        tr = [ef[t] for t in TRUOC[m]]
        moc = tau(BD[m], t0, kieu)
        es[m] = max(tr + [moc]) - (o if m == "G" else 0.0)
        es[m] = max(es[m], moc)
        ef[m] = es[m] + D[m] + (LAM_LAI * o if m == "G" else 0.0)
    return tau_nguoc(ef["H"], t0, kieu)


def main():
    # Phần 1
    kb = [("Chỉ crashing", 0.0, 13.0), ("Crashing + fast tracking", O_MAX, 13.0),
          ("Crashing + fast tracking + hạ tầng sớm (C6)", O_MAX, 9.0)]
    dong, cong = [], []
    for ten, o, f in kb:
        t_thuong, t_min, dc = duong_cong(o, f)
        dc["kich_ban"] = ten
        cong.append(dc)
        cp_han = lp(HAN, o, f)[0] if t_min <= HAN else np.nan
        dong.append({"kich_ban": ten, "ket_thuc_khong_nen": round(t_thuong, 2),
                     "ket_thuc_nen_toi_da": round(t_min, 2), "ngay_nen_toi_da": ngay_tu_thang(t_min).isoformat(),
                     "rut_ngan_thang": round(t_thuong - t_min, 2), "rut_ngan_ngay": round((t_thuong - t_min) * 30.4375),
                     "kip_1_10_2013": "Có" if t_min <= HAN + 1e-9 else "Không",
                     "chi_phi_nen_toi_da": round(dc.chi_phi.iloc[-1], 1),
                     "chi_phi_de_kip_han": round(cp_han, 1) if not np.isnan(cp_han) else ""})
    bang1 = pd.DataFrame(dong)
    luu_bang(bang1, "nen_tien_do_ke_hoach")
    luu_bang(pd.concat(cong), "nen_tien_do_duong_cong")

    # Chi tiết phương án nén tối đa (chỉ crashing) để biết hoạt động nào bị nén
    _, res = lp(None, 0.0, 13.0)
    _, res2 = lp(lp(None, O_MAX, 13.0)[0] + 1e-6, O_MAX, 13.0)
    chi_tiet = pd.DataFrame({"ma": MA, "thoi_luong": [D[m] for m in MA],
                             "nen_toi_da_G17": [NEN[m][0] for m in MA],
                             "chi_phi_thang_G17": [NEN[m][1] for m in MA],
                             "nen_dung_crash_ft": np.round(res2.x[len(MA):2 * len(MA)], 2)})
    luu_bang(chi_tiet, "nen_tien_do_hoat_dong")

    # Phần 2: điều thêm 60 người từ cuối 7/2013 (tháng 22)
    t_dieu = 22.0
    d2 = []
    for ten, kieu, o in [("Không điều thêm người", "khong", 0.0),
                         ("Thêm 60 người, lý tưởng (x111/51)", "ly_tuong", 0.0),
                         ("Thêm 60 người, lý tưởng + fast tracking", "ly_tuong", O_MAX),
                         ("Thêm 60 người, có hiệu ứng Brooks", "brooks", 0.0),
                         ("Thêm 60 người, Brooks + fast tracking", "brooks", O_MAX)]:
        kt = ket_thuc_khi_them_nguoi(t_dieu, kieu, o)
        d2.append({"kich_ban": ten, "ket_thuc_thang": round(kt, 2), "ngay": ngay_tu_thang(kt).isoformat(),
                   "rut_ngan_ngay": round((27.5 - kt) * 30.4375), "tre_so_voi_han_ngay": round((kt - HAN) * 30.4375),
                   "kip_1_10_2013": "Có" if kt <= HAN + 1e-9 else "Không"})
    bang2 = pd.DataFrame(d2)
    # Điều người muộn nhất vẫn kịp hạn
    t0s = np.round(np.arange(0, 24.01, 0.1), 2)
    quet = pd.DataFrame({"t0": t0s,
                         "ly_tuong": [ket_thuc_khi_them_nguoi(t, "ly_tuong") for t in t0s],
                         "brooks": [ket_thuc_khi_them_nguoi(t, "brooks") for t in t0s]})
    luu_bang(quet.round(3), "nen_tien_do_thoi_diem_them_nguoi")
    for kieu in ["ly_tuong", "brooks"]:
        ok = quet[quet[kieu] <= HAN]
        t_muon = ok.t0.max() if len(ok) else np.nan
        bang2.loc[len(bang2)] = {"kich_ban": f"Thời điểm điều người muộn nhất vẫn kịp hạn ({kieu})",
                                 "ket_thuc_thang": t_muon, "ngay": ngay_tu_thang(t_muon).isoformat(),
                                 "rut_ngan_ngay": "", "tre_so_voi_han_ngay": "", "kip_1_10_2013": ""}
    luu_bang(bang2, "nen_tien_do_them_nguoi")

    # Hình: đường cong thời gian - chi phí và kết thúc theo thời điểm điều người
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.4))
    ax = axs[0]
    for (ten, _, _), dc, mau in zip(kb, cong, [MAU["xanh"], MAU["cam"], MAU["luc"]]):
        ax.plot(dc["T"], dc.chi_phi, color=mau, lw=1.6, label=ten)
        ax.plot(dc["T"].iloc[-1], dc.chi_phi.iloc[-1], "o", color=mau, ms=4)
    ax.axvline(HAN, color=MAU["do"], ls="--", lw=0.9)
    ax.text(HAN - 0.05, ax.get_ylim()[1] * 0.95, "hạn 1/10/2013", color=MAU["do"], fontsize=7, ha="left")
    ax.set_xlabel("Ngày kết thúc mục tiêu (tháng từ 30/9/2011)")
    ax.set_ylabel("Chi phí nén nhỏ nhất (triệu USD)")
    ax.invert_xaxis()
    ax.legend(frameon=False, fontsize=7)
    ax.set_title("Đường cong thời gian - chi phí (G17, G18)")
    ax = axs[1]
    ax.plot(quet.t0, quet.ly_tuong, color=MAU["xanh"], lw=1.5, label="Lý tưởng (x111/51)")
    ax.plot(quet.t0, quet.brooks, color=MAU["cam"], lw=1.5, label="Có hiệu ứng Brooks")
    ax.axhline(27.5, color=MAU["xam"], lw=0.8, ls=":")
    ax.text(0.3, 27.6, "không thêm người: 27,5", fontsize=7, color=MAU["xam"])
    ax.axhline(HAN, color=MAU["do"], ls="--", lw=0.9)
    ax.text(0.3, HAN + 0.1, "hạn 1/10/2013", fontsize=7, color=MAU["do"])
    ax.axvline(t_dieu, color=MAU["xam"], ls="--", lw=0.8)
    ax.text(t_dieu - 0.2, 21.4, "thực tế:\ncuối 7/2013", fontsize=7, ha="right", color=MAU["xam"])
    ax.set_xlabel("Tháng bắt đầu điều thêm 60 người")
    ax.set_ylabel("Tháng sẵn sàng ra mắt")
    ax.legend(frameon=False, fontsize=7, loc="upper left", bbox_to_anchor=(0, 0.92))
    ax.set_title("Điều thêm 60 người: thời điểm quyết định")
    fig.tight_layout()
    luu_hinh(fig, "nen_tien_do")
    print(bang1.to_string())
    print(chi_tiet.to_string())
    print(bang2.to_string())


if __name__ == "__main__":
    main()
