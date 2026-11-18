"""Mạng công việc giai đoạn xây dựng (10/2011-10/2013): CPM và mô phỏng Monte Carlo xác suất kịp hạn 1/10/2013.

Đơn vị thời gian: tháng tính từ ngày ký hợp đồng FFM/Hub (30/9/2011). Hạn 1/10/2013 = tháng 24.
Thời lượng PERT (a, m, b) và xác suất sự kiện rủi ro là GIẢ ĐỊNH của báo cáo, hiệu chỉnh theo các mốc thực tế
trong OIG (cột 'thuc_te_quan_sat'). Kế hoạch cải tiến gồm 5 biện pháp C1-C5 lấy từ bài học OIG (tr. 61-66).
Chạy: python src/mo_phong_tien_do.py
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from chung import MAU, luu_bang, luu_hinh, ngay_tu_thang, thang_tu_ky, HAN_RA_MAT, HAN_GOC

N = 20000
SEED = 2013
HAN = round(thang_tu_ky(HAN_RA_MAT), 2)        # 24,03 tháng
HAN_0 = round(thang_tu_ky(HAN_GOC), 2)         # 21,04 tháng

# ma, ten, cong viec truoc (FS), bat dau co dinh (thang) hoac None, PERT (a, m, b), thuc te quan sat, nguon
HOAT_DONG = [
    ("A", "Chọn nền tảng, kiến trúc (MarkLogic)", [], 0.0, (2, 3, 5),
     "10/2011-1/2012: 3 tháng", "OIG tr. 16-17"),
    ("B", "Xác định, chốt yêu cầu và chính sách", [], 0.0, (15, 20, 24),
     "10/2011-6/2013: 20 tháng", "OIG tr. 15, 19, 21"),
    ("C", "Xây EIDM đến ATO", [], 8.6, (7, 9, 12),
     "6/2012-3/2013: 9 tháng", "OIG tr. 29, 68"),
    ("D", "Xây Data Services Hub đến ATO", ["A"], None, (17, 20, 24),
     "Hub có ATO 6/9/2013 (tháng 23,2)", "OIG tr. 29, 68"),
    ("E1", "Xây phần lõi FFM", ["A"], None, (16, 19, 24),
     "FFM chưa xong đến 30/9/2013", "OIG tr. 22-23, 27"),
    ("E2", "Hoàn thiện FFM theo yêu cầu đã chốt", ["B"], None, (2, 3, 5),
     "Chính sách chốt 6/2013, FFM ra mắt 10/2013", "OIG tr. 21, 26"),
    ("F", "Hạ tầng và năng lực tải", [], 13.0, (8, 10.5, 13),
     "11/2012-29/9/2013: gần 11 tháng", "OIG tr. 29, 67"),
    ("G", "Kiểm thử tích hợp end-to-end, hiệu năng", ["C", "D", "E1", "E2", "F"], None, (2, 3, 4),
     "Không hoàn tất trước 1/10/2013", "OIG tr. 27"),
    ("H", "Kiểm thử bảo mật và ATO đầy đủ", ["G"], None, (0.5, 1, 2),
     "ATO tạm 27/9/2013; ATO đủ 12/3/2014", "OIG tr. 29"),
]
MA = [h[0] for h in HOAT_DONG]

# Sự kiện rủi ro rời rạc: mã, tên, hoạt động bị ảnh hưởng, xác suất, tác động (tam giác, tháng), nguồn
SU_KIEN = [
    ("R1", "Nhà thầu thiếu kinh nghiệm nền tảng NoSQL được chỉ định", "E1", 0.6, (1, 2, 3), "OIG tr. 16-17"),
    ("R3", "Lỗi code, phải làm lại sau kiểm thử tích hợp", "G", 0.5, (1, 2, 3), "OIG tr. 22-24"),
    ("R4", "Năng lực tải thiếu, phát hiện muộn", "F", 0.5, (0.5, 1, 2), "OIG tr. 21, 29"),
]

# Biện pháp cải tiến: hệ số nhân thời lượng (mode và hai đầu), thay PERT, đổi xác suất rủi ro
BIEN_PHAP = {
    "C1": dict(ten="Chủ dự án duy nhất, khóa yêu cầu sớm qua CCB", bai_hoc="1, 4, 5",
               pert={"B": (9, 12, 15), "E2": (2, 3, 5)}),
    "C2": dict(ten="Đơn vị tích hợp hệ thống từ đầu", bai_hoc="8", nhan={"G": 0.75}, p={"R3": 0.3}),
    "C3": dict(ten="Kiểm thử end-to-end, hiệu năng, bảo mật liên tục từ sớm", bai_hoc="7, 9",
               nhan={"G": 0.5, "H": 0.6, "F": 0.85}, p={"R4": 0.15}),
    "C4": dict(ten="Ra mắt theo giai đoạn: phạm vi tối thiểu trước", bai_hoc="4",
               nhan={"D": 0.85, "E1": 0.85, "E2": 0.85}),
    "C5": dict(ten="Thử nghiệm khái niệm trước khi chỉ định nền tảng", bai_hoc="2", pert={"A": (2, 3, 4)},
               p={"R1": 0.2}),
    "C6": dict(ten="Lập kế hoạch năng lực, ký hợp đồng hạ tầng sớm 4 tháng", bai_hoc="9",
               bat_dau={"F": 9.0}),
}


def cau_hinh(bien_phap=(), he_so_thoi_luong=1.0, he_so_xac_suat=1.0, b_mode=None, hieu_qua=1.0):
    """Trả về PERT và xác suất rủi ro sau khi áp các biện pháp và hệ số độ nhạy."""
    pert = {h[0]: tuple(h[4]) for h in HOAT_DONG}
    bat_dau = {h[0]: h[3] for h in HOAT_DONG}
    if b_mode is not None:
        a, m, b = pert["B"]
        pert["B"] = (min(a, b_mode - 1), b_mode, max(b, b_mode + 1))
    xs = {s[0]: s[3] for s in SU_KIEN}
    q = hieu_qua      # 1 = biện pháp đạt đủ hiệu quả giả định; 0,5 = chỉ đạt một nửa mức cải thiện
    for c in bien_phap:
        bp = BIEN_PHAP[c]
        for k, v in bp.get("pert", {}).items():
            pert[k] = tuple(o + q * (n - o) for o, n in zip(pert[k], v))
        for k, v in bp.get("bat_dau", {}).items():
            bat_dau[k] = bat_dau[k] + q * (v - bat_dau[k])
        for k, h in bp.get("nhan", {}).items():
            pert[k] = tuple(x * (1 + q * (h - 1)) for x in pert[k])
        for k, v in bp.get("p", {}).items():
            xs[k] = xs[k] + q * (min(xs[k], v) - xs[k])
    pert = {k: tuple(x * he_so_thoi_luong for x in v) for k, v in pert.items()}
    xs = {k: min(1.0, v * he_so_xac_suat) for k, v in xs.items()}
    return pert, xs, bat_dau


def mau_pert(rng, a, m, b, n, kieu="pert"):
    if b <= a:
        return np.full(n, m)
    if kieu == "tam_giac":
        return rng.triangular(a, m, b, n)
    al = 1 + 4 * (m - a) / (b - a)
    be = 1 + 4 * (b - m) / (b - a)
    return a + (b - a) * rng.beta(al, be, n)


def chay(bien_phap=(), n=N, seed=SEED, kieu="pert", **kw):
    rng = np.random.default_rng(seed)
    pert, xs, bat_dau = cau_hinh(bien_phap, **kw)
    dur = {k: mau_pert(rng, *pert[k], n, kieu) for k in MA}
    for ma, _, hd, _, (a, m, b), _ in SU_KIEN:
        xay_ra = rng.random(n) < xs[ma]
        dur[hd] = dur[hd] + xay_ra * rng.triangular(a, m, b, n)
    ket_thuc, ma_truoc_max = {}, {}
    for ma, _, truoc, _, *_ in HOAT_DONG:
        bd_codinh = bat_dau[ma]
        if truoc:
            mt = np.vstack([ket_thuc[t] for t in truoc])
            bd = mt.max(axis=0)
            ma_truoc_max[ma] = np.array(truoc)[mt.argmax(axis=0)]
        else:
            bd = np.full(n, bd_codinh)
        ket_thuc[ma] = bd + dur[ma]
    # chỉ số găng: lần ngược từ H
    gang = {k: np.zeros(n, bool) for k in MA}
    gang["H"][:] = True
    gang["G"][:] = True
    tg = ma_truoc_max["G"]
    for k in ["C", "D", "E1", "E2", "F"]:
        gang[k] = tg == k
    gang["A"] = (tg == "D") | (tg == "E1")
    gang["B"] = tg == "E2"
    return ket_thuc["H"], dur, gang


def tom_tat(kq, nhan):
    return {"phuong_an": nhan, "p_kip_1_10_2013": float((kq <= HAN).mean()),
            "p_kip_1_7_2013": float((kq <= HAN_0).mean()),
            "trung_binh_thang": float(kq.mean()), "p50_thang": float(np.percentile(kq, 50)),
            "p80_thang": float(np.percentile(kq, 80)),
            "p50_ngay": ngay_tu_thang(np.percentile(kq, 50)), "p80_ngay": ngay_tu_thang(np.percentile(kq, 80)),
            "tre_trung_binh_thang": float(np.maximum(kq - HAN, 0).mean())}


def cpm(bien_phap=()):
    """CPM tất định với thời lượng mode (không tính sự kiện rủi ro)."""
    pert, _, bat_dau = cau_hinh(bien_phap)
    es, ef = {}, {}
    for ma, _, truoc, _, *_ in HOAT_DONG:
        es[ma] = max(ef[t] for t in truoc) if truoc else bat_dau[ma]
        ef[ma] = es[ma] + pert[ma][1]
    ket = ef["H"]
    lf, ls = {}, {}
    for ma, _, truoc, bd, *_ in reversed(HOAT_DONG):
        sau = [h[0] for h in HOAT_DONG if ma in h[2]]
        lf[ma] = min(ls[s] for s in sau) if sau else ket
        ls[ma] = lf[ma] - pert[ma][1]
    dong = []
    for ma, ten, truoc, bd, *_ in HOAT_DONG:
        du = ls[ma] - es[ma]
        dong.append({"ma": ma, "hoat_dong": ten, "truoc": ",".join(truoc), "thoi_luong": round(pert[ma][1], 2),
                     "ES": round(es[ma], 2), "EF": round(ef[ma], 2), "LS": round(ls[ma], 2), "LF": round(lf[ma], 2),
                     "du_tru": round(du, 2), "gang": "x" if abs(du) < 1e-9 else ""})
    return pd.DataFrame(dong), ket


def main():
    # Bảng đầu vào
    dau_vao = pd.DataFrame([{"ma": h[0], "hoat_dong": h[1], "truoc_FS": ",".join(h[2]),
                             "bat_dau_co_dinh_thang": h[3], "a": h[4][0], "m": h[4][1], "b": h[4][2],
                             "thuc_te_quan_sat": h[5], "nguon_hieu_chinh": h[6]} for h in HOAT_DONG])
    luu_bang(dau_vao, "mc_dau_vao")
    luu_bang(pd.DataFrame([{"ma": s[0], "su_kien": s[1], "anh_huong": s[2], "xac_suat_goc": s[3],
                            "tac_dong_thang": f"{s[4][0]}-{s[4][1]}-{s[4][2]}", "nguon": s[5]} for s in SU_KIEN]),
             "mc_su_kien_rui_ro")
    luu_bang(pd.DataFrame([{"ma": k, "bien_phap": v["ten"], "bai_hoc_OIG": v["bai_hoc"],
                            "thay_doi": "; ".join([f"PERT {a}={b}" for a, b in v.get("pert", {}).items()] +
                                                  [f"{a} x{b}" for a, b in v.get("nhan", {}).items()] +
                                                  [f"bắt đầu {a} = tháng {b}" for a, b in v.get("bat_dau", {}).items()] +
                                                  [f"p({a})={b}" for a, b in v.get("p", {}).items()])}
                           for k, v in BIEN_PHAP.items()]), "mc_bien_phap")

    # CPM
    cpm_goc, kt_goc = cpm()
    cpm_c5, kt_c5 = cpm(tuple(BIEN_PHAP)[:5])
    cpm_ct, kt_ct = cpm(tuple(BIEN_PHAP))
    cpm_goc.insert(0, "phuong_an", "Kế hoạch gốc")
    cpm_c5.insert(0, "phuong_an", "Cải tiến C1-C5")
    cpm_ct.insert(0, "phuong_an", "Kế hoạch cải tiến C1-C6")
    luu_bang(pd.concat([cpm_goc, cpm_c5, cpm_ct]), "cpm")
    print("CPM C1-C5", kt_c5, ngay_tu_thang(kt_c5))
    print("CPM goc ket thuc", kt_goc, ngay_tu_thang(kt_goc), "| cai tien", kt_ct, ngay_tu_thang(kt_ct))
    print(cpm_goc.to_string(index=False))
    print(cpm_ct.to_string(index=False))

    # Monte Carlo: gốc, từng biện pháp, bỏ từng biện pháp, tất cả
    tat_ca = tuple(BIEN_PHAP)
    kq_goc, dur_goc, gang_goc = chay()
    kq_ct, dur_ct, gang_ct = chay(tat_ca)
    dong = [tom_tat(kq_goc, "Kế hoạch gốc")]
    for c in BIEN_PHAP:
        dong.append(tom_tat(chay((c,))[0], f"Gốc + {c}"))
    for c in BIEN_PHAP:
        dong.append(tom_tat(chay(tuple(x for x in tat_ca if x != c))[0], f"Cải tiến bỏ {c}"))
    dong.append(tom_tat(chay(tat_ca[:5])[0], "Cải tiến C1-C5"))
    dong.append(tom_tat(kq_ct, "Kế hoạch cải tiến (C1-C6)"))
    mc = luu_bang(pd.DataFrame(dong), "mc_ket_qua")
    print(mc.round(3).to_string(index=False))

    # Chỉ số găng và tương quan hạng (độ nhạy)
    dong = []
    for k in MA:
        for ten, kq, dur, gang in [("goc", kq_goc, dur_goc, gang_goc), ("cai_tien", kq_ct, dur_ct, gang_ct)]:
            r = pd.Series(dur[k]).rank().corr(pd.Series(kq).rank())
            dong.append({"ma": k, "phuong_an": ten, "chi_so_gang": float(gang[k].mean()),
                         "spearman_voi_ket_thuc": float(r)})
    gang_df = luu_bang(pd.DataFrame(dong).pivot(index="ma", columns="phuong_an").reset_index(), "mc_chi_so_gang")
    gang_df.columns = ["_".join(c).strip("_") for c in gang_df.columns]
    luu_bang(gang_df, "mc_chi_so_gang")
    print(gang_df.round(3).to_string(index=False))

    # Độ nhạy theo giả định
    dong = []
    for nhan, kw in [("Cơ sở", {}), ("Thời lượng x0,9", {"he_so_thoi_luong": 0.9}),
                     ("Thời lượng x1,1", {"he_so_thoi_luong": 1.1}),
                     ("Xác suất rủi ro x0,5", {"he_so_xac_suat": 0.5}),
                     ("Xác suất rủi ro x1,5", {"he_so_xac_suat": 1.5}),
                     ("Mode B = 18 tháng", {"b_mode": 18}), ("Mode B = 22 tháng", {"b_mode": 22}),
                     ("Hiệu quả biện pháp 75%", {"hieu_qua": 0.75}),
                     ("Hiệu quả biện pháp 50%", {"hieu_qua": 0.5}),
                     ("Phân phối tam giác", {"kieu": "tam_giac"}), ("Seed khác (7)", {"seed": 7})]:
        g = chay(**kw)[0]
        c = chay(tat_ca, **kw)[0]
        dong.append({"kich_ban": nhan, "p_goc": float((g <= HAN).mean()), "p_cai_tien": float((c <= HAN).mean()),
                     "p50_goc_thang": float(np.median(g)), "p50_cai_tien_thang": float(np.median(c))})
    dn = luu_bang(pd.DataFrame(dong), "mc_do_nhay")
    print(dn.round(3).to_string(index=False))

    # Hình: đường S (CDF) và histogram
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4))
    for kq, ten, mau in [(kq_goc, "Kế hoạch gốc", MAU["do"]), (kq_ct, "Kế hoạch cải tiến (C1-C6)", MAU["xanh"])]:
        x = np.sort(kq)
        ax1.plot(x, np.arange(1, len(x) + 1) / len(x), color=mau, lw=1.8,
                 label=f"{ten}: P(kịp) = " + (f"{(kq <= HAN).mean():.0%}" if (kq <= HAN).mean() >= 0.0001
                                                    else "<0,01%"))
        ax2.hist(kq, bins=70, color=mau, alpha=0.55, label=ten, density=True)
    for ax in (ax1, ax2):
        ax.axvline(HAN, color="#333", ls="--", lw=1)
        ax.axvline(HAN_0, color="#999", ls=":", lw=1)
        ax.set_xlabel("Thời điểm sẵn sàng ra mắt (tháng kể từ 30/9/2011)")
    ax1.text(HAN + 0.2, 0.45, "hạn 1/10/2013", fontsize=7.5)
    ax1.text(HAN_0 - 0.15, 0.55, "hạn gốc 1/7/2013", fontsize=7.5, ha="right", rotation=90)
    ax1.set_ylabel("Xác suất tích lũy")
    ax1.set_title("Đường S xác suất hoàn thành")
    ax1.legend(fontsize=7.5, loc="upper center", bbox_to_anchor=(0.5, -0.17), ncol=1)
    ax2.set_ylabel("Mật độ")
    ax2.set_title(f"Phân bố thời điểm sẵn sàng ({N:,} lần lặp)".replace(",", "."))
    ax2.legend(fontsize=7.5)
    luu_hinh(fig, "monte_carlo_tien_do")

    # Hình: tác động của từng biện pháp
    m = mc.set_index("phuong_an")
    fig, ax = plt.subplots(figsize=(8, 4))
    nhan = ["Kế hoạch gốc"] + [f"Gốc + {c}" for c in BIEN_PHAP] + ["Cải tiến C1-C5", "Kế hoạch cải tiến (C1-C6)"]
    gt = [m.loc[k, "p_kip_1_10_2013"] for k in nhan]
    ngan = {"C1": "chủ dự án, khóa yêu cầu sớm", "C2": "đơn vị tích hợp từ đầu",
            "C3": "kiểm thử liên tục từ sớm", "C4": "ra mắt theo giai đoạn",
            "C5": "thử nghiệm nền tảng (POC)", "C6": "hạ tầng sớm 4 tháng"}
    ten = ["Kế hoạch gốc"] + [f"Gốc + {c}: {ngan[c]}" for c in BIEN_PHAP] + ["Kết hợp C1-C5", "Kết hợp C1-C6"]
    ax.barh(ten[::-1], gt[::-1], color=([MAU["do"]] + [MAU["nhat"]] * 6 + [MAU["xanh"]] * 2)[::-1])
    for y, v in enumerate(gt[::-1]):
        ax.text(v + 0.01, y, f"{v:.1%}".replace(".", ","), va="center", fontsize=8)
    ax.set_xlim(0, 1.05)
    ax.set_xlabel("Xác suất sẵn sàng trước 1/10/2013")
    ax.set_title("Tác động của từng biện pháp cải tiến")
    ax.tick_params(axis="y", labelsize=7.5)
    luu_hinh(fig, "mc_bien_phap")

    # Hình: độ nhạy (tornado tương quan hạng, kế hoạch gốc)
    t = gang_df.sort_values("spearman_voi_ket_thuc_goc")
    ten_hd = {h[0]: h[1] for h in HOAT_DONG}
    fig, ax = plt.subplots(figsize=(7.5, 3.4))
    ten_hd = {"A": "Chọn nền tảng, kiến trúc", "B": "Chốt yêu cầu, chính sách", "C": "Xây EIDM",
              "D": "Xây Data Services Hub", "E1": "Xây lõi FFM", "E2": "Hoàn thiện FFM theo yêu cầu",
              "F": "Hạ tầng, năng lực tải", "G": "Kiểm thử end-to-end", "H": "Kiểm thử bảo mật, ATO"}
    ax.barh([f"{k} {ten_hd[k]}" for k in t.ma], t.spearman_voi_ket_thuc_goc, color=MAU["cam"])
    for y, (v, cg) in enumerate(zip(t.spearman_voi_ket_thuc_goc, t.chi_so_gang_goc)):
        ax.text(max(v, 0) + 0.01, y, f"ρ={v:.2f}; găng {cg:.0%}".replace(".", ","), va="center", fontsize=7)
    ax.set_xlim(-0.05, 1.1)
    ax.set_xlabel("Tương quan hạng Spearman với thời điểm sẵn sàng (kế hoạch gốc)")
    ax.set_title("Độ nhạy: hoạt động nào quyết định ngày sẵn sàng")
    ax.tick_params(axis="y", labelsize=7.5)
    luu_hinh(fig, "mc_do_nhay_tornado")


if __name__ == "__main__":
    main()
