"""Hồi quy gián đoạn (segmented regression) cho chuỗi đăng ký trước/sau đợt sửa 1/12/2013.

Dữ liệu: 7 điểm lũy kế ASPE (data/dang_ky.csv) -> 6 khoảng (bỏ khoảng cuối gồm SEP đến 19/4/2014).
Biến phụ thuộc: y = ln(tốc độ FFM / tốc độ SBM) của từng khoảng. Dùng SBM làm nhóm đối chứng để khử hiệu ứng hạn chót
chung cho cả hai loại sàn. Mô hình: y = b0 + b1*t + b2*sau + e (t: tháng ở giữa khoảng tính từ 1/10/2013).
Với 6 quan sát (2 trước, 4 sau), kết quả chỉ mang tính mô tả.
Chạy: python src/hoi_quy_dang_ky.py
"""
from datetime import date

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

from chung import DATA, MAU, luu_bang, luu_hinh, so_vn

MOC = date(2013, 12, 1)
BAT_DAU = date(2013, 10, 1)


def ols(X, y):
    n, k = X.shape
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    e = y - X @ beta
    s2 = e @ e / (n - k)
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    t = beta / se
    p = 2 * stats.t.sf(np.abs(t), n - k)
    tc = stats.t.ppf(0.975, n - k)
    r2 = 1 - e @ e / ((y - y.mean()) @ (y - y.mean()))
    return beta, se, p, beta - tc * se, beta + tc * se, r2, n - k


def main():
    dk = pd.read_csv(DATA / "dang_ky.csv", parse_dates=["den_ngay"])
    dk = dk.iloc[:-1]                                      # bỏ điểm gồm SEP
    dau = [pd.Timestamp(BAT_DAU)] + list(dk.den_ngay.iloc[:-1])
    kh = pd.DataFrame({"tu": dau, "den": dk.den_ngay})
    kh["so_ngay"] = (kh.den - kh.tu).dt.days
    for c in ["ffm", "sbm"]:
        luy_ke = np.r_[0, dk[c].values]
        kh[f"{c}_ngay"] = np.diff(luy_ke) / kh.so_ngay.values
    kh["ty_so"] = kh.ffm_ngay / kh.sbm_ngay
    kh["y"] = np.log(kh.ty_so)
    giua = kh.tu + (kh.den - kh.tu) / 2
    kh["t_thang"] = (giua - pd.Timestamp(BAT_DAU)).dt.days / 30.4375
    kh["sau"] = (kh.tu >= pd.Timestamp(MOC) - pd.Timedelta(days=1)).astype(int)

    y = kh.y.values
    mh = {}
    # M1: chỉ dịch mức (so sánh trung bình trước/sau)
    X1 = np.column_stack([np.ones(len(kh)), kh.sau])
    mh["M1: y = b0 + b2*sau"] = (ols(X1, y), ["b0", "b2 (dịch mức)"])
    # M2: xu hướng + dịch mức
    X2 = np.column_stack([np.ones(len(kh)), kh.t_thang, kh.sau])
    mh["M2: y = b0 + b1*t + b2*sau"] = (ols(X2, y), ["b0", "b1 (xu hướng/tháng)", "b2 (dịch mức)"])
    dong = []
    for ten, ((b, se, p, lo, hi, r2, df), nhan) in mh.items():
        for i, n in enumerate(nhan):
            dong.append({"mo_hinh": ten, "he_so": n, "uoc_luong": round(b[i], 3), "sai_so_chuan": round(se[i], 3),
                         "ci95_duoi": round(lo[i], 3), "ci95_tren": round(hi[i], 3), "p": round(p[i], 3),
                         "boi_so_exp": round(np.exp(b[i]), 2) if "dịch" in n else "", "R2": round(r2, 3),
                         "bac_tu_do": df})
    kq = pd.DataFrame(dong)
    luu_bang(kq, "hoi_quy_dang_ky")
    out = kh.copy()
    out["tu"] = out.tu.dt.date
    out["den"] = out.den.dt.date
    luu_bang(out.round(4), "hoi_quy_dang_ky_du_lieu")

    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    mau = [MAU["do"] if s == 0 else MAU["xanh"] for s in kh.sau]
    ax.scatter(kh.t_thang, kh.ty_so, c=mau, zorder=3)
    b2 = mh["M2: y = b0 + b1*t + b2*sau"][0][0]
    tt = np.linspace(0, 6, 100)
    ax.plot(tt[tt < 2], np.exp(b2[0] + b2[1] * tt[tt < 2]), color=MAU["do"], lw=1)
    ax.plot(tt[tt >= 2], np.exp(b2[0] + b2[1] * tt[tt >= 2] + b2[2]), color=MAU["xanh"], lw=1)
    b1 = mh["M1: y = b0 + b2*sau"][0][0]
    ax.hlines([np.exp(b1[0]), np.exp(b1[0] + b1[1])], [0, 2], [2, 6], color=MAU["xam"], ls=":", lw=1)
    ax.axvline(2, color=MAU["xam"], ls="--", lw=0.8)
    ax.text(2.05, ax.get_ylim()[1] * 0.92, "1/12/2013", fontsize=7, color=MAU["xam"])
    ax.set_yscale("log")
    ax.set_yticks([0.25, 0.5, 1, 2, 4])
    ax.set_yticklabels(["0,25", "0,5", "1", "2", "4"])
    ax.set_xlabel("Tháng từ 1/10/2013 (điểm giữa khoảng)")
    ax.set_ylabel("Tốc độ FFM / tốc độ SBM")
    ax.set_title("Tỷ số tốc độ đăng ký FFM/SBM theo khoảng báo cáo ASPE")
    luu_hinh(fig, "hoi_quy_dang_ky")
    print(out.round(3).to_string())
    print(kq.to_string())


if __name__ == "__main__":
    main()
