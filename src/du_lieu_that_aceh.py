import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pls_sem import PLSSEM, gof, tom_tat_bootstrap

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "data" / "external" / "aceh" / "Dataset_1.xlsx"
TAB = ROOT / "results" / "tables"
FIG = ROOT / "results" / "figures"

NHOM = {"X1": "Vật tư", "X2": "Thiết bị", "X3": "Tài chính", "X4": "Môi trường", "X5": "Lao động",
        "X6": "Thực hiện", "X7": "Quản lý", "X8": "Chính trị", "X9": "Tội phạm", "X10": "Giám đốc dự án"}
NOI_BO = ["X1", "X2", "X3", "X5", "X6", "X7", "X10"]
BEN_NGOAI = ["X4", "X8", "X9"]

TEN = {
    "X1.1": "Thiếu vật tư xây dựng", "X1.2": "Thay đổi hình dạng, chức năng, quy cách vật tư",
    "X1.3": "Giao vật tư chậm", "X1.4": "Vật tư hư hỏng khi lưu kho", "X1.5": "Khan hiếm vật tư",
    "X1.6": "Đặt hàng vật tư không chính xác", "X1.7": "Sử dụng vật tư lãng phí", "X1.8": "Vật tư về muộn",
    "X1.9": "Tính sai nhu cầu vật tư",
    "X2.1": "Thiết bị hỏng", "X2.2": "Thiếu thiết bị", "X2.3": "Năng suất thiết bị thấp",
    "X3.1": "Tình hình tài chính kém khi thi công", "X3.2": "Chủ đầu tư chậm thanh toán",
    "X3.3": "Không được ngân hàng cấp vốn lưu động bổ sung", "X3.4": "Chi phí vận hành, quản lý của nhà thầu cao",
    "X4.1": "Ảnh hưởng của thời tiết", "X4.2": "An toàn môi trường kém", "X4.3": "Vấn đề địa chất tại công trường",
    "X4.4": "Nhà thầu thiếu trao đổi với cộng đồng", "X4.5": "Thiết bị nặng khó vào công trường",
    "X5.1": "Thiếu lao động", "X5.2": "Lao động thiếu năng lực", "X5.3": "Chủ đầu tư can thiệp",
    "X5.4": "Lao động mệt mỏi do tăng ca", "X5.5": "Công nhân thiếu ý thức an toàn lao động",
    "X5.6": "Thay công nhân mới", "X5.7": "Công nhân nghỉ việc nhiều", "X5.8": "Lực lượng lao động thiếu động lực",
    "X6.1": "Chậm cấp phép", "X6.2": "Thay đổi thiết kế", "X6.3": "Lỗi thiết kế của đơn vị lập kế hoạch",
    "X6.4": "Phát sinh khối lượng",
    "X7.1": "Kiểm soát thời gian yếu", "X7.2": "Sắp xếp trình tự công việc chưa tốt",
    "X7.3": "Không rà soát quy cách trước khi thi công", "X7.4": "Không có quy trình cho từng công việc",
    "X7.5": "Hiểu sai hồ sơ hợp đồng", "X7.6": "Quản lý an toàn, sức khỏe nghề nghiệp kém",
    "X7.7": "Quy trình quản lý chất lượng không phù hợp", "X7.8": "Chọn sai biện pháp thi công",
    "X8.1": "Tin tức bất lợi trên báo chí", "X8.2": "Thiếu phối hợp giữa các cơ quan khi ra quyết định",
    "X8.3": "Ý kiến cơ quan khác làm thay đổi thiết kế", "X8.4": "Thủ tục cấp phép phức tạp",
    "X8.5": "Chậm phê duyệt ngân sách", "X8.6": "Tổ chức quần chúng phản đối vì lợi ích nhóm",
    "X9.1": "Mất vật tư, thiết bị", "X9.2": "Phá hoại dụng cụ, vật tư, công trình", "X9.3": "Tham nhũng vặt",
    "X9.4": "Công nhân dùng chất cấm", "X9.5": "Bị tống tiền từ bên ngoài", "X9.6": "Công nhân đánh nhau",
    "X10.1": "Giám đốc dự án chọn nhân sự kém", "X10.2": "Giám đốc dự án thiếu kinh nghiệm phân công",
    "X10.3": "Giám đốc dự án thiếu kinh nghiệm lập tiến độ", "X10.4": "Giám đốc dự án kém giao tiếp với chủ đầu tư",
    "X10.5": "Giao tiếp kém với đội ngũ và nhà thầu phụ", "X10.6": "Không thúc đẩy cả đội làm việc hết mình",
    "X10.7": "Thiếu giám sát, kiểm soát khi thi công",
}

bao_cao = []


def ghi(*dong):
    bao_cao.extend(dong if dong else [""])


def doc_du_lieu():
    raw = pd.read_excel(FILE, header=None)
    hdr = raw.iloc[9]
    df = raw.iloc[10:78].copy()
    df.columns = hdr
    cot = [c for c in hdr if isinstance(c, str) and c[0] in "XY"]
    return df[cot].apply(pd.to_numeric).reset_index(drop=True)


def alpha(X):
    k = X.shape[1]
    return k / (k - 1) * (1 - X.var(ddof=1).sum() / X.sum(axis=1).var(ddof=1))


def loc_cau(df, khoi):
    khoi = {j: list(c) for j, c in khoi.items()}
    bo = []
    while True:
        kq = PLSSEM(khoi, [(g, "Y") for g in NHOM]).uoc_luong(df)
        tc = PLSSEM.do_tin_cay(kq, df, khoi)
        ld = kq.loading[kq.loading.khoi.map(lambda j: len(khoi[j]) > 2)]
        yeu = ld[ld.loading < 0.4]
        ly_do = "loading < 0,4"
        if yeu.empty:
            kem = tc[(tc.ave < 0.5) | (tc.cr < 0.7)].index
            yeu = ld[(ld.loading < 0.708) & ld.khoi.isin(kem)]
            ly_do = "0,4 ≤ loading < 0,708 và AVE/CR của nhóm chưa đạt"
        if yeu.empty:
            return khoi, kq, tc, pd.DataFrame(bo)
        r = yeu.sort_values("loading").iloc[0]
        bo.append({"cau": r.cau, "noi_dung": TEN.get(r.cau, r.cau), "nhom": NHOM.get(r.khoi, "Y"),
                   "loading": round(r.loading, 3), "ly_do": ly_do})
        khoi[r.khoi].remove(r.cau)


def chap_nhan(p):
    return "Chấp nhận" if p < 0.05 else "Bác bỏ"


def main():
    B = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    df = doc_du_lieu()
    n = len(df)
    khoi0 = {g: [c for c in df.columns if c.split(".")[0] == g] for g in NHOM}
    khoi0["Y"] = ["Y1", "Y2", "Y3", "Y4"]
    cau_rr = [c for g in NHOM for c in khoi0[g]]

    ghi("# Áp dụng quy trình của Kassem (2022) trên dữ liệu thật: chậm trễ dự án xây dựng ở Aceh", "",
        f"File này do `src/du_lieu_that_aceh.py` sinh ra. Dữ liệu: Rauzana (2021), Mendeley Data, "
        f"doi:10.17632/2wckhrzz5j.1, CC BY 4.0. n = {n} nhà thầu, 60 yếu tố, 10 nhóm, biến kết quả Y (4 câu). "
        f"Các bước làm theo đúng thứ tự trong bài báo: (1) thống kê mô tả và Cronbach's α, (2) RII, "
        f"(3) ma trận xác suất – tác động, (4) PLS-SEM theo Bảng 3 của bài báo, bootstrapping {B} lần.", "")

    ghi("## Bước 1. Thống kê mô tả và độ tin cậy Cronbach's α", "")
    mo_ta = pd.DataFrame({"yeu_to": [TEN[c] for c in cau_rr], "nhom": [NHOM[c.split(".")[0]] for c in cau_rr],
                          "trung_binh": df[cau_rr].mean(), "do_lech_chuan": df[cau_rr].std(ddof=1)}, index=cau_rr)
    mo_ta["hang"] = mo_ta.trung_binh.rank(ascending=False, method="min").astype(int)
    mo_ta = mo_ta.sort_values(["hang", "do_lech_chuan"])
    mo_ta.round(3).to_csv(TAB / "aceh_mo_ta.csv", index_label="ma")
    a = pd.Series({g: alpha(df[c]) for g, c in khoi0.items()})
    nhom_tk = pd.DataFrame({"nhom": [NHOM.get(g, "Y (chậm trễ)") for g in a.index],
                            "so_cau": [len(khoi0[g]) for g in a.index],
                            "trung_binh": [df[khoi0[g]].values.mean() for g in a.index],
                            "alpha": a.values}, index=a.index)
    nhom_tk.round(3).to_csv(TAB / "aceh_cronbach.csv", index_label="ma")
    tong = df[cau_rr].sum()
    ghi("Mười yếu tố có điểm trung bình cao nhất (thang 1–5):", "",
        mo_ta.head(10)[["yeu_to", "nhom", "trung_binh", "do_lech_chuan", "hang"]].round(3).to_markdown(), "",
        "Theo nhóm:", "", nhom_tk.round(3).to_markdown(), "",
        f"- Kiểm tra đọc dữ liệu so với bài gốc (Rauzana & Dharma, 2022): α thấp nhất "
        f"{NHOM[a.drop('Y').idxmin()]} {a.drop('Y').min():.3f} (bài gốc: Chính trị 0,638); cao nhất "
        f"{NHOM[a.drop('Y').idxmax()]} {a.drop('Y').max():.3f} (bài gốc: Lao động 0,944); tổng điểm cao nhất "
        f"{tong.idxmax()} = {tong.max()} (bài gốc: X8.5 = 327), thấp nhất {tong.idxmin()} = {tong.min()} (bài gốc: X8.1 = 234).",
        f"- α của toàn bộ 60 yếu tố: {alpha(df[cau_rr]):.3f}; của Y1–Y4: {a['Y']:.3f}. "
        f"Mọi nhóm có α > 0,6; {int((a.drop('Y') >= 0.7).sum())}/10 nhóm đạt ngưỡng 0,7 như bài báo.", "")

    rii = (df[cau_rr].sum() / (5 * n)).rename("rii").to_frame()
    rii["nhom"] = [NHOM[c.split(".")[0]] for c in rii.index]
    rii["yeu_to"] = [TEN[c] for c in rii.index]
    rii["hang"] = rii.rii.rank(ascending=False, method="min").astype(int)
    rii = rii.sort_values("hang")
    rii.to_csv(TAB / "aceh_rii.csv", index_label="ma")
    rii_nhom = rii.groupby("nhom").rii.mean().sort_values(ascending=False)
    ghi("## Bước 2. RII theo mức ảnh hưởng (RII = ΣW / (A × N), A = 5)", "",
        rii.head(10)[["yeu_to", "nhom", "rii", "hang"]].round(3).to_markdown(), "",
        "RII trung bình theo nhóm: " + ", ".join(f"{k} {v:.3f}" for k, v in rii_nhom.items()) + ".", "",
        "Vì RII = trung bình / 5, thứ hạng theo RII trùng với thứ hạng theo điểm trung bình ở bước 1.", "")
    ve_rii(rii)

    ghi("## Bước 3. Ma trận xác suất – tác động", "",
        "Không thực hiện được: bảng hỏi của Rauzana chỉ hỏi mức ảnh hưởng, không hỏi xác suất xảy ra, "
        "nên không có RII xác suất để xếp rủi ro vào ma trận 5 × 5 như Bảng 6 của bài báo.", "")

    ghi("## Bước 4. PLS-SEM", "", "### 4.1. Mô hình đo lường", "")
    kq0 = PLSSEM(khoi0, [(g, "Y") for g in NHOM]).uoc_luong(df)
    duoi = int((kq0.loading.loading < 0.708).sum())
    khoi, kq1, tc, bo = loc_cau(df, khoi0)
    bo.to_csv(TAB / "aceh_loai_cau.csv", index=False)
    tc["nhom"] = [NHOM.get(g, "Y (chậm trễ)") for g in tc.index]
    tc.round(3).to_csv(TAB / "aceh_do_tin_cay.csv")
    ghi(f"Ban đầu {duoi}/{len(kq0.loading)} câu có loading < 0,708. Loại câu theo quy tắc của Hair và cộng sự "
        "(tài liệu bài báo trích cho Bảng 3), giống cách bài báo loại EF3: luôn loại câu có loading < 0,4; "
        "câu có loading 0,4–0,708 chỉ loại khi nhóm của nó chưa đạt AVE ≥ 0,5 hoặc CR ≥ 0,7. "
        "Mỗi lần loại một câu thấp nhất rồi ước lượng lại.", "",
        f"Đã loại {len(bo)} câu:", "", bo.to_markdown(index=False) if len(bo) else "(không có)", "",
        "Sau khi loại:", "", tc[["nhom", "so_cau", "loading_min", "alpha", "cr", "ave"]].round(3).to_markdown(), "")
    con_duoi = kq1.loading[kq1.loading.loading < 0.708]
    ghi(f"- Còn {len(con_duoi)} câu có loading 0,4–0,708 được giữ lại vì nhóm đã đạt AVE và CR. "
        f"Tất cả {len(tc)} nhóm có CR ≥ 0,7: {'có' if (tc.cr >= 0.7).all() else 'không'}; AVE ≥ 0,5: "
        f"{'có' if (tc.ave >= 0.5).all() else 'không'}.")

    ten1 = list(NHOM) + ["Y"]
    cl = PLSSEM.cross_loading(kq1, df, khoi, ten1)
    cl.round(3).to_csv(TAB / "aceh_cross_loading.csv")
    nha = {c: j for j in ten1 for c in khoi[j]}
    sai_cl = [c for c in cl.index if cl.loc[c].idxmax() != nha[c]]
    fl = PLSSEM.fornell_larcker(kq1, ten1, tc.ave)
    fl.round(3).to_csv(TAB / "aceh_fornell_larcker.csv")
    vi_pham = [(i, j, fl.loc[i, j]) for a_, i in enumerate(ten1) for j in ten1[:a_]
               if abs(fl.loc[i, j]) >= min(fl.loc[i, i], fl.loc[j, j])]
    H = PLSSEM.htmt(df, khoi, ten1)
    tri = H.stack()
    H.round(3).to_csv(TAB / "aceh_htmt.csv")
    ghi(f"- Cross-loading: {len(cl) - len(sai_cl)}/{len(cl)} câu tải cao nhất lên đúng nhóm của mình"
        + (f" (sai: {', '.join(sai_cl)})" if sai_cl else "") + ".",
        f"- Fornell–Larcker: {len(vi_pham)} cặp vi phạm (tương quan ≥ √AVE)"
        + (" – " + ", ".join(f"{NHOM.get(i, i)}–{NHOM.get(j, j)} {v:.3f}" for i, j, v in vi_pham) if vi_pham else "") + ".",
        f"- HTMT (bổ sung, bài báo không làm): lớn nhất {tri.max():.3f}; {int((tri > 0.85).sum())}/{len(tri)} cặp > 0,85.", "")

    khoi2 = dict(khoi)
    khoi2["INT"] = [c for g in NOI_BO for c in khoi[g]]
    khoi2["EXT"] = [c for g in BEN_NGOAI for c in khoi[g]]
    duong2 = [(g, "INT") for g in NOI_BO] + [(g, "EXT") for g in BEN_NGOAI] + [("INT", "Y"), ("EXT", "Y")]
    m2 = PLSSEM(khoi2, duong2)
    k2 = m2.uoc_luong(df)
    print(f"Bootstrapping {B} lần (mô hình bậc 2)...")
    hs_bs2, th_bs2 = m2.bootstrap(df, B=B, seed=12, hien=max(B // 5, 1))
    hs2 = tom_tat_bootstrap(k2.he_so.set_index(["tu", "den"]).beta, hs_bs2)
    hs2.round(4).to_csv(TAB / "aceh_duong_dan_bac2.csv")
    hs2.loc[[("INT", "Y"), ("EXT", "Y")]].round(4).to_csv(TAB / "aceh_he_so_bac2.csv")
    th = tom_tat_bootstrap(k2.tong_hieu_ung.set_index(["tu", "den"]).tong, th_bs2)
    gt = th.loc[[(g, "Y") for g in NHOM]].reset_index().rename(columns={"beta": "tong"})
    gt.insert(0, "gia_thuyet", [f"H{k + 1}" for k in range(len(gt))])
    gt["nhom"] = gt.tu.map(NHOM)
    gt["khoi"] = ["Nội bộ" if g in NOI_BO else "Bên ngoài" for g in gt.tu]
    gt["ket_luan"] = gt.p.map(chap_nhan)
    gt.round(4).to_csv(TAB / "aceh_gia_thuyet.csv", index=False)
    f2 = m2.f2(k2).set_index(["tu", "den"]).f2
    q2 = m2.q2(df, ["Y"]).q2.iloc[0]
    ave1 = tc.ave
    bang_dd = hs2.reset_index()
    bang_dd["tu"] = bang_dd.tu.map(lambda g: NHOM.get(g, g))
    ghi("### 4.2. Mô hình cấu trúc bậc 2 như bài báo (nội bộ / bên ngoài → Y)", "",
        "Nội bộ: " + ", ".join(NHOM[g] for g in NOI_BO) + ". Bên ngoài: " + ", ".join(NHOM[g] for g in BEN_NGOAI)
        + ". Bậc 2 dựng bằng cách lặp chỉ báo như bài báo.", "",
        "Hệ số đường dẫn (tương ứng Bảng 11 của bài báo):", "",
        bang_dd[["tu", "den", "beta", "se", "t", "p", "ci_2.5%", "ci_97.5%"]].round(3).to_markdown(index=False), "",
        f"- R²(Y) = {k2.r2['Y']:.3f}; R²(INT) = {k2.r2['INT']:.3f}; R²(EXT) = {k2.r2['EXT']:.3f}",
        f"- f² nội bộ = {f2[('INT', 'Y')]:.3f}; f² bên ngoài = {f2[('EXT', 'Y')]:.3f}",
        f"- Q²(Y) = {q2:.3f} (blindfolding, D = 7)",
        f"- GoF = √(AVE trung bình × R² trung bình) = {gof(ave1, k2.r2[['Y']]):.3f}", "",
        "Kiểm định giả thuyết H1–H10 (tổng hiệu ứng của từng nhóm lên Y, giống cách bài báo đặt H1–H13):", "",
        gt[["gia_thuyet", "nhom", "khoi", "tong", "t", "p", "ket_luan"]].round(3).to_markdown(index=False), "",
        f"- Số giả thuyết được chấp nhận (p < 0,05): {int((gt.p < 0.05).sum())}/10.", "")

    m1 = PLSSEM(khoi, [(g, "Y") for g in NHOM])
    print(f"Bootstrapping {B} lần (mô hình bậc 1)...")
    hs_bs, _ = m1.bootstrap(df, B=B, seed=11, hien=max(B // 5, 1))
    hs1 = tom_tat_bootstrap(kq1.he_so.set_index(["tu", "den"]).beta, hs_bs).reset_index()
    hs1["nhom"] = hs1.tu.map(NHOM)
    hs1 = hs1.sort_values("beta", ascending=False)
    hs1.round(4).to_csv(TAB / "aceh_he_so_bac1.csv", index=False)
    q2_1 = m1.q2(df, ["Y"]).q2.iloc[0]
    co_y_nghia = hs1[hs1.p < 0.05]
    ghi("### 4.3. Mở rộng: mô hình bậc 1 (10 nhóm → Y trực tiếp)", "",
        hs1[["nhom", "beta", "se", "t", "p"]].round(3).to_markdown(index=False), "",
        f"- R²(Y) = {kq1.r2['Y']:.3f}; Q²(Y) = {q2_1:.3f}; GoF = {gof(ave1, kq1.r2):.3f}",
        f"- Số nhóm có ý nghĩa (p < 0,05): {len(co_y_nghia)}/10"
        + (" (" + ", ".join(co_y_nghia.nhom) + ")" if len(co_y_nghia) else "") + ".", "")
    ve_he_so(hs1)

    b2 = hs2.loc[[("INT", "Y"), ("EXT", "Y")]]
    ghi("## So sánh với Kassem (2022)", "",
        "| Chỉ số | Kassem – Yemen (công bố) | Aceh – dữ liệu thật (tính lại) |",
        "|---|---|---|",
        f"| Cỡ mẫu | 314 | {n} |",
        f"| Số câu bị loại ở mô hình đo lường | 1 (EF3) | {len(bo)} |",
        f"| R² của biến kết quả (bậc 2) | 0,720 | {k2.r2['Y']:.3f} |",
        f"| β nội bộ / bên ngoài | 0,200 / 0,673 | {b2.beta.iloc[0]:.3f} / {b2.beta.iloc[1]:.3f} |",
        f"| t nội bộ / bên ngoài | 3,1 / 10,5 | {b2.t.iloc[0]:.1f} / {b2.t.iloc[1]:.1f} |",
        f"| f² nội bộ / bên ngoài | 0,042 / 0,471 | {f2[('INT', 'Y')]:.3f} / {f2[('EXT', 'Y')]:.3f} |",
        f"| Q² của biến kết quả | 0,369 | {q2:.3f} |",
        f"| GoF | 0,638 | {gof(ave1, k2.r2[['Y']]):.3f} |",
        f"| Giả thuyết được chấp nhận | 13/13 | {int((gt.p < 0.05).sum())}/10 |", "")
    (ROOT / "results" / "aceh.md").write_text("\n".join(bao_cao), encoding="utf-8")
    print("\n".join(bao_cao))


def ve_rii(rii):
    top = rii.head(10).iloc[::-1]
    fig, ax = plt.subplots(figsize=(9, 5))
    mau = {"Chính trị": "#e6550d", "Môi trường": "#fd8d3c", "Tội phạm": "#fdae6b"}
    ax.barh([f"{m} – {t}" for m, t in zip(top.index, top.yeu_to)], top.rii,
            color=[mau.get(g, "#4c78a8") for g in top.nhom])
    for y, v in enumerate(top.rii):
        ax.text(v + 0.003, y, f"{v:.3f}".replace(".", ","), va="center", fontsize=8)
    ax.set_xlim(0.8, 1.0)
    ax.set_xlabel("RII (mức ảnh hưởng)")
    ax.set_title("Top 10 nguyên nhân chậm trễ ở Aceh theo RII\n(cam: nhóm bên ngoài; xanh: nhóm nội bộ)")
    ax.tick_params(axis="y", labelsize=8)
    fig.tight_layout()
    fig.savefig(FIG / "aceh_rii_top10.png", dpi=200)
    plt.close(fig)


def ve_he_so(hs1):
    d = hs1.sort_values("beta")
    fig, ax = plt.subplots(figsize=(8, 5))
    y = np.arange(len(d))
    mau = ["#c00000" if p < 0.05 else "#9ecae1" for p in d.p]
    ax.barh(y, d.beta, color=mau)
    ax.errorbar(d.beta, y, xerr=[d.beta - d["ci_2.5%"], d["ci_97.5%"] - d.beta], fmt="none", ecolor="#333", capsize=3)
    ax.axvline(0, color="#555", lw=0.8)
    ax.set_yticks(y, d.nhom)
    ax.set_xlabel("Hệ số đường dẫn β (khoảng tin cậy bootstrap 95%)")
    ax.set_title("Ảnh hưởng của 10 nhóm nguyên nhân lên mức độ chậm trễ (Aceh)\nđỏ: có ý nghĩa p < 0,05")
    fig.tight_layout()
    fig.savefig(FIG / "aceh_he_so.png", dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
