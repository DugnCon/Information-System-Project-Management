from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
TAB = ROOT / "results" / "tables"
FIG = ROOT / "results" / "figures"

XANH, CAM, DO, XAM = "#2e75b6", "#c55a11", "#c00000", "#9e9e9e"
NHOM_ACEH = {"X1": "Vật tư", "X2": "Thiết bị", "X3": "Tài chính", "X4": "Môi trường", "X5": "Lao động",
             "X6": "Thực hiện", "X7": "Quản lý", "X8": "Chính trị", "X9": "Tội phạm", "X10": "Giám đốc DA",
             "Y": "Chậm trễ (Y)"}


def phay(x, k=3):
    return f"{x:.{k}f}".replace(".", ",")


def luu(fig, ten):
    fig.tight_layout()
    fig.savefig(FIG / ten, dpi=200)
    plt.close(fig)


def ve_ave_cr():
    d = pd.read_csv(TAB / "ave_cr_tinh_lai.csv")
    ef = pd.read_csv(TAB / "ef_thu_bo_cau.csv")
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.2), gridspec_kw={"width_ratios": [2.3, 1]})
    x = np.arange(len(d))
    a1.bar(x - 0.2, d.ave_bai_bao, 0.4, color=XANH, label="AVE bài báo in")
    a1.bar(x + 0.2, d.ave_tinh_lai, 0.4, color=[DO if v == "LỆCH" else "#9dc3e6" for v in d.ave],
           label="AVE tính lại từ loading")
    a1.axhline(0.5, color="#555", ls="--", lw=1)
    a1.text(-0.6, 0.51, "ngưỡng 0,5", ha="left", fontsize=8)
    a1.set_xticks(x, d.nhom)
    a1.set_ylim(0, 0.9)
    a1.set_title("AVE của 14 biến: khớp 13/13 nhóm rủi ro, lệch ở EF")
    a1.legend(fontsize=8, loc="upper left")
    nhan = ["Không bỏ" if "không" in s else f"Bỏ {s}" for s in ef.bo_cau]
    a2.barh(nhan, ef.ave, color=[DO if v < 0.5 else "#9dc3e6" for v in ef.ave])
    a2.axvline(0.549, color=XANH, lw=1.5)
    a2.text(0.551, len(ef) - 0.6, "bài báo: 0,549", color=XANH, fontsize=8)
    a2.axvline(0.5, color="#555", ls="--", lw=1)
    for y, v in enumerate(ef.ave):
        a2.text(v + 0.004, y, phay(v), va="center", fontsize=8)
    a2.set_xlim(0.4, 0.6)
    a2.set_title("AVE của EF khi bỏ từng câu")
    luu(fig, "th_ave_cr.png")


def ve_sai_so_chuan():
    d = pd.read_csv(TAB / "duong_dan_do_lech_chuan.csv").sort_values("do_lech_chuan_suy_ra")
    fig, ax = plt.subplots(figsize=(10, 4))
    mau = [CAM if t in ("INT", "EXT") else XANH for t in d.tu]
    ax.bar(d.tu, d.do_lech_chuan_suy_ra, color=mau)
    for x, (v, t) in enumerate(zip(d.do_lech_chuan_suy_ra, d.t)):
        ax.text(x, v + 0.0012, f"{phay(v, 4)}\nt={phay(t, 1)}", ha="center", fontsize=7)
    ax.set_ylabel("Sai số chuẩn suy ra = β / t")
    ax.set_ylim(0, 0.075)
    ax.set_title("Sai số chuẩn của 15 đường dẫn trong Bảng 11: 13 nhóm bậc 1 (xanh) nhỏ hơn 10–20 lần\n"
                 "so với hai đường bậc 2 (cam), dù cùng 314 phiếu")
    luu(fig, "th_sai_so_chuan.png")


def ve_cronbach():
    d = pd.read_csv(TAB / "mp_cronbach.csv", index_col=0)
    fig, ax = plt.subplots(figsize=(10, 3.8))
    x = np.arange(len(d))
    ax.bar(x - 0.2, d.alpha_bai_bao, 0.4, color=XANH, label="Bài báo (khảo sát thử)")
    ax.bar(x + 0.2, d.alpha_mo_phong, 0.4, color=CAM, label="Dữ liệu mô phỏng (314 phiếu)")
    ax.axhline(0.7, color="#555", ls="--", lw=1)
    ax.text(len(d) - 0.5, 0.71, "ngưỡng 0,7", ha="right", fontsize=8)
    ax.set_xticks(x, d.index)
    ax.set_ylim(0.6, 1.0)
    ax.set_ylabel("Cronbach's α")
    ax.set_title("Cronbach's α theo nhóm: bài báo và dữ liệu mô phỏng")
    ax.legend(fontsize=8, loc="lower right")
    luu(fig, "th_cronbach.png")


def ban_do_nhiet(ax, M, hang, cot, nguong=None, vmin=0, vmax=1, co=6):
    im = ax.imshow(M, cmap="Blues", vmin=vmin, vmax=vmax, aspect="auto")
    ax.set_xticks(range(len(cot)), cot, fontsize=7, rotation=90)
    ax.set_yticks(range(len(hang)), hang, fontsize=co)
    return im


def ve_cross_loading():
    d = pd.read_csv(TAB / "mp_cross_loading.csv", index_col=0)
    fig, ax = plt.subplots(figsize=(8, 10))
    im = ban_do_nhiet(ax, d.values, list(d.index), list(d.columns), vmin=0.2, vmax=1)
    for i, c in enumerate(d.index):
        j = int(np.argmax(d.values[i]))
        ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, fill=False, ec=DO, lw=1))
    fig.colorbar(im, ax=ax, shrink=0.6, label="Tương quan câu hỏi – biến tiềm ẩn")
    ax.set_title("Cross-loading trên dữ liệu mô phỏng (ô viền đỏ: giá trị lớn nhất mỗi dòng)\n"
                 "55/55 câu tải cao nhất lên đúng nhóm của mình", fontsize=10)
    luu(fig, "th_cross_loading.png")


def ve_aceh_gia_thuyet():
    d = pd.read_csv(TAB / "aceh_gia_thuyet.csv").iloc[::-1]
    fig, ax = plt.subplots(figsize=(9, 4.6))
    y = np.arange(len(d))
    mau = [DO if k == "Chấp nhận" else XAM for k in d.ket_luan]
    ax.errorbar(d.tong, y, xerr=[d.tong - d["ci_2.5%"], d["ci_97.5%"] - d.tong], fmt="none", ecolor="#555",
                capsize=3)
    ax.scatter(d.tong, y, color=mau, s=50, zorder=3)
    ax.axvline(0, color="#555", lw=0.8)
    ax.set_yticks(y, [f"{g} {n} ({k.lower()})" for g, n, k in zip(d.gia_thuyet, d.nhom, d.khoi)], fontsize=8)
    for yy, (v, t) in enumerate(zip(d.tong, d.t)):
        ax.text(0.53, yy, f"t = {phay(t, 2)}", va="center", fontsize=7)
    ax.set_xlim(-0.2, 0.62)
    ax.set_xlabel("Tổng hiệu ứng của nhóm lên mức độ chậm trễ (khoảng tin cậy bootstrap 95%, 5000 lần)")
    ax.set_title("Kiểm định H1–H10 trên dữ liệu Aceh: đỏ là chấp nhận (p < 0,05), xám là bác bỏ")
    luu(fig, "th_aceh_gia_thuyet.png")


def ve_aceh_do_tin_cay():
    truoc = pd.read_csv(TAB / "aceh_cronbach.csv").set_index("ma")
    sau = pd.read_csv(TAB / "aceh_do_tin_cay.csv").set_index("khoi")
    ma = list(truoc.index)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4))
    x = np.arange(len(ma))
    a1.bar(x - 0.2, truoc.alpha, 0.4, color=XAM, label="Ban đầu")
    a1.bar(x + 0.2, sau.loc[ma, "alpha"], 0.4, color=XANH, label="Sau khi loại 5 câu")
    a1.axhline(0.7, color="#555", ls="--", lw=1)
    a1.set_xticks(x, [NHOM_ACEH[m] for m in ma], rotation=60, fontsize=8)
    a1.set_ylim(0.5, 1.0)
    a1.set_title("Cronbach's α trước và sau khi loại câu")
    a1.legend(fontsize=8, loc="lower right")
    a2.bar(x - 0.2, sau.loc[ma, "cr"], 0.4, color=XANH, label="CR")
    a2.bar(x + 0.2, sau.loc[ma, "ave"], 0.4, color=CAM, label="AVE")
    a2.axhline(0.7, color=XANH, ls="--", lw=1)
    a2.axhline(0.5, color=CAM, ls="--", lw=1)
    a2.set_xticks(x, [NHOM_ACEH[m] for m in ma], rotation=60, fontsize=8)
    a2.set_ylim(0, 1.05)
    a2.set_title("CR (≥ 0,7) và AVE (≥ 0,5) sau khi loại câu")
    a2.legend(fontsize=8, loc="lower right")
    luu(fig, "th_aceh_do_tin_cay.png")


def ve_aceh_htmt():
    H = pd.read_csv(TAB / "aceh_htmt.csv", index_col=0)
    H = H.combine_first(H.T)
    np.fill_diagonal(H.values, np.nan)
    ten = [NHOM_ACEH[m] for m in H.index]
    fig, ax = plt.subplots(figsize=(7.5, 6.2))
    im = ban_do_nhiet(ax, H.values, ten, ten, vmin=0, vmax=1, co=8)
    for i in range(len(H)):
        for j in range(len(H)):
            if not np.isnan(H.values[i, j]):
                ax.text(j, i, phay(H.values[i, j], 2), ha="center", va="center", fontsize=6.5)
    fig.colorbar(im, ax=ax, shrink=0.7, label="HTMT")
    ax.set_title("HTMT giữa các nhóm trên dữ liệu Aceh: lớn nhất 0,49, xa ngưỡng 0,85", fontsize=10)
    luu(fig, "th_aceh_htmt.png")


def ve_seed():
    d = pd.read_csv(TAB / "tn_seed.csv")
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.8))
    x = np.arange(len(d))
    a1.bar(x - 0.2, d.beta_INT, 0.4, color=XANH, label="β nội bộ")
    a1.bar(x + 0.2, d.beta_EXT, 0.4, color=CAM, label="β bên ngoài")
    a1.axhline(0.200, color=XANH, ls=":", lw=1.2, label="bài báo: nội bộ 0,200")
    a1.axhline(0.673, color=CAM, ls=":", lw=1.2, label="bài báo: bên ngoài 0,673")
    a1.set_xticks(x, [f"seed {s}" for s in d.seed], fontsize=8)
    a1.set_ylim(0, 0.95)
    a1.set_title("Hệ số bậc 2 qua 5 lần sinh dữ liệu")
    a1.legend(fontsize=7, loc="upper left", ncol=2)
    a2.bar(x, d.htmt_max, color=[DO if v > 0.85 else XAM for v in d.htmt_max])
    a2.axhline(0.85, color="#555", ls="--", lw=1)
    for xx, (v, n) in enumerate(zip(d.htmt_max, d.so_cap_htmt_085)):
        a2.text(xx, v + 0.005, f"{phay(v)}\n{n} cặp > 0,85", ha="center", fontsize=7)
    a2.set_xticks(x, [f"seed {s}" for s in d.seed], fontsize=8)
    a2.set_ylim(0.8, 0.93)
    a2.set_title("HTMT lớn nhất: lần nào cũng vượt 0,85")
    luu(fig, "th_seed.png")


def ve_q2():
    mp = pd.read_csv(TAB / "mp_q2.csv").set_index("bien").q2
    bb = {"EF": 0.369, "INT": 0.527, "EXT": 0.590}
    fig, ax = plt.subplots(figsize=(8, 3.6))
    ten = ["EF / Y (biến kết quả)", "Rủi ro nội bộ", "Rủi ro bên ngoài"]
    x = np.arange(3)
    ax.bar(x - 0.27, [bb[k] for k in ("EF", "INT", "EXT")], 0.27, color=XANH, label="Bài báo")
    ax.bar(x, [mp[k] for k in ("EF", "INT", "EXT")], 0.27, color=CAM, label="Dữ liệu mô phỏng")
    ax.bar(x[0] + 0.27, 0.359, 0.27, color="#70ad47", label="Dữ liệu thật Aceh")
    for xx, v in [(x[0] - 0.27, bb["EF"]), (x[1] - 0.27, bb["INT"]), (x[2] - 0.27, bb["EXT"]),
                  (x[0], mp["EF"]), (x[1], mp["INT"]), (x[2], mp["EXT"]), (x[0] + 0.27, 0.359)]:
        ax.text(xx, v + 0.01, phay(v), ha="center", fontsize=7)
    ax.set_xticks(x, ten)
    ax.set_ylim(0, 0.7)
    ax.set_ylabel("Q² (blindfolding, D = 7)")
    ax.set_title("Mức liên quan dự báo Q² trên ba nguồn dữ liệu")
    ax.legend(fontsize=8, loc="upper left")
    luu(fig, "th_q2.png")


if __name__ == "__main__":
    for ham in (ve_ave_cr, ve_sai_so_chuan, ve_cronbach, ve_cross_loading, ve_aceh_gia_thuyet, ve_aceh_do_tin_cay,
                ve_aceh_htmt, ve_seed, ve_q2):
        ham()
    print("Đã vẽ 9 biểu đồ cho chương 3.")
