import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Font

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mo_phong
import vi_du_httt as vd
from du_lieu_that_aceh import NHOM as NHOM_ACEH, TEN, alpha, doc_du_lieu
from phan_tich_mo_phong import mo_hinh
from pls_sem import PLSSEM, tom_tat_bootstrap

ROOT = Path(__file__).resolve().parents[1]
TAB = ROOT / "results" / "tables"
FIG = ROOT / "results" / "figures"
OUT = ROOT / "quan-ly-du-an"

CAU_RII = ["X8.5", "X3.2", "X8.6", "X8.1"]
NHOM_ALPHA = "X3"
SEEDS = [2022, 1, 7, 42, 2026]
CO_MAU = [68, 100, 314, 1000, 3000]
SE_BAI_BAO = (0.003, 0.006)

bao_cao = []


def ghi(*dong):
    bao_cao.extend(dong if dong else [""])


def bang(df, **kw):
    ghi(df.to_markdown(**kw), "")


def thuc_nghiem_1():
    df = doc_du_lieu()
    n = len(df)
    td, xs = [5, 4, 4, 3, 5], [4, 3, 4, 4, 3]
    rii_td, rii_xs = sum(td) / (5 * len(td)), sum(xs) / (5 * len(xs))
    rii = pd.DataFrame({c: {"tong_diem": int(df[c].sum()), "rii": df[c].sum() / (5 * n)} for c in CAU_RII}).T
    cot = [c for c in df.columns if c.split(".")[0] == NHOM_ALPHA]
    a = alpha(df[cot])
    bo = {c: alpha(df[[x for x in cot if x != c]]) for c in cot}

    wb = Workbook()
    ws = wb.active
    ws.title = "RII ví dụ"
    ws["A1"] = "TÍNH TAY RII CHO MỘT RỦI RO (5 NGƯỜI TRẢ LỜI)"
    ws["A1"].font = Font(name=vd.FONT, size=13, bold=True, color="1F4E78")
    vd.tieu_de(ws, 3, ["Người trả lời", "Tác động (1–5)", "Xác suất (1–5)"], [16, 15, 15])
    for k in range(5):
        vd.o(ws, 4 + k, 1, f"Người {k + 1}")
        vd.o(ws, 4 + k, 2, td[k], nhap=True)
        vd.o(ws, 4 + k, 3, xs[k], nhap=True)
    nhan = [("ΣW (tổng điểm)", "=SUM({c}4:{c}8)", "0"), ("A (điểm cao nhất)", "5", "0"),
            ("N (số người)", "=COUNT({c}4:{c}8)", "0"), ("RII = ΣW / (A × N)", "={c}10/({c}11*{c}12)", "0.000")]
    for k, (t, ct, fmt) in enumerate(nhan):
        vd.o(ws, 10 + k, 1, t, dam=True, can="left")
        for c in "BC":
            vd.o(ws, 10 + k, 2 if c == "B" else 3, ct.format(c=c) if ct.startswith("=") else int(ct), fmt=fmt)
    vd.o(ws, 15, 1, "RII tổng = RII tác động × RII xác suất", dam=True, can="left")
    vd.o(ws, 15, 2, "=B13*C13", fmt="0.000", dam=True)
    ws.column_dimensions["A"].width = 40

    ws = wb.create_sheet("RII dữ liệu Aceh")
    ws["A1"] = f"RII TÍNH TỪ BẢNG TẦN SUẤT – DỮ LIỆU THẬT ACEH (n = {n})"
    ws["A1"].font = Font(name=vd.FONT, size=13, bold=True, color="1F4E78")
    vd.tieu_de(ws, 3, ["Mức điểm W"] + CAU_RII, [26] + [11] * len(CAU_RII))
    dl = wb.create_sheet("Dữ liệu Aceh")
    vd.tieu_de(dl, 1, ["Phiếu"] + CAU_RII + cot + [f"Tổng bỏ {c}" for c in cot] + ["Tổng nhóm"],
               [7] + [8] * (len(CAU_RII) + len(cot)) + [11] * len(cot) + [11])
    for i in range(n):
        r = 2 + i
        vd.o(dl, r, 1, i + 1)
        for j, c in enumerate(CAU_RII + cot):
            vd.o(dl, r, 2 + j, int(df.at[i, c]), nhap=True)
    dau_nhom = 2 + len(CAU_RII)
    chu = lambda j: chr(ord("A") + j)
    for i in range(n):
        r = 2 + i
        o_nhom = [f"{chu(dau_nhom - 1 + j)}{r}" for j in range(len(cot))]
        for j in range(len(cot)):
            vd.o(dl, r, dau_nhom + len(cot) + j, "=" + "+".join(x for k, x in enumerate(o_nhom) if k != j))
        vd.o(dl, r, dau_nhom + 2 * len(cot), "=" + "+".join(o_nhom))
    cuoi = n + 1
    for w in range(1, 6):
        vd.o(ws, 3 + w, 1, f"Số người chấm {w}", can="left")
        for j in range(len(CAU_RII)):
            vd.o(ws, 3 + w, 2 + j, f"=COUNTIF('Dữ liệu Aceh'!{chu(1 + j)}2:{chu(1 + j)}{cuoi},{w})")
    nhan = [("ΣW = Σ (W × số người)", "=SUMPRODUCT({{1;2;3;4;5}},{c}4:{c}8)", "0"),
            ("N (số người)", "=SUM({c}4:{c}8)", "0"), ("RII = ΣW / (5 × N)", "={c}9/(5*{c}10)", "0.000")]
    for k, (t, ct, fmt) in enumerate(nhan):
        vd.o(ws, 9 + k, 1, t, dam=True, can="left")
        for j in range(len(CAU_RII)):
            vd.o(ws, 9 + k, 2 + j, ct.format(c=chu(1 + j)), fmt=fmt, dam=k == 2)
    vd.o(ws, 13, 1, "RII tính bằng Python (đối chiếu)", can="left")
    for j, c in enumerate(CAU_RII):
        vd.o(ws, 13, 2 + j, round(rii.at[c, "rii"], 3), fmt="0.000")
    bd = BarChart()
    bd.title = "Phân bố điểm của các câu hỏi"
    for j in range(len(CAU_RII)):
        bd.add_data(Reference(ws, min_col=2 + j, min_row=3, max_row=8), titles_from_data=True)
    bd.set_categories(Reference(ws, min_col=1, min_row=4, max_row=8))
    bd.height, bd.width = 8, 16
    ws.add_chart(vd.hien_truc(bd), "H3")

    ws = wb.create_sheet("Cronbach")
    k = len(cot)
    ws["A1"] = f"TÍNH TAY CRONBACH'S α – NHÓM {NHOM_ACEH[NHOM_ALPHA].upper()} ({NHOM_ALPHA}, {k} câu, n = {n})"
    ws["A1"].font = Font(name=vd.FONT, size=13, bold=True, color="1F4E78")
    vd.tieu_de(ws, 3, ["Câu hỏi", "Nội dung", "Phương sai", "α nếu bỏ câu"], [12, 46, 12, 13])
    for j, c in enumerate(cot):
        r = 4 + j
        cc, ct = chu(dau_nhom - 1 + j), chu(dau_nhom - 1 + k + j)
        vd.o(ws, r, 1, c)
        vd.o(ws, r, 2, TEN[c], can="left")
        vd.o(ws, r, 3, f"=VAR('Dữ liệu Aceh'!{cc}2:{cc}{cuoi})", fmt="0.000")
        vd.o(ws, r, 4, f"={k - 1}/{k - 2}*(1-(SUM($C$4:$C${3 + k})-C{r})/VAR('Dữ liệu Aceh'!{ct}2:{ct}{cuoi}))",
             fmt="0.000")
    r = 4 + k
    tong = chu(dau_nhom - 1 + 2 * k)
    dong = [("k (số câu)", k, "0"), ("Σ phương sai từng câu", f"=SUM(C4:C{r - 1})", "0.000"),
            ("Phương sai của tổng điểm", f"=VAR('Dữ liệu Aceh'!{tong}2:{tong}{cuoi})", "0.000"),
            ("α = k/(k−1) × (1 − Σ phương sai câu / phương sai tổng)",
             f"=C{r + 1}/(C{r + 1}-1)*(1-C{r + 2}/C{r + 3})", "0.000"),
            ("α tính bằng Python (đối chiếu)", round(a, 3), "0.000")]
    for i, (t, v, fmt) in enumerate(dong):
        vd.o(ws, r + 1 + i, 2, t, dam=i == 3, can="left")
        vd.o(ws, r + 1 + i, 3, v, fmt=fmt, dam=i == 3)
    wb.save(OUT / "thuc-nghiem-tinh-tay.xlsx")

    ghi("## 1. Tính tay RII và Cronbach's α trên Excel", "",
        "File `quan-ly-du-an/thuc-nghiem-tinh-tay.xlsx`. Mọi ô kết quả là công thức Excel, không dán số.", "",
        f"Ví dụ 5 người: RII tác động = {sum(td)}/(5×5) = {rii_td:.2f}; RII xác suất = {sum(xs)}/(5×5) = {rii_xs:.2f}; "
        f"RII tổng = {rii_td * rii_xs:.4f}.", "",
        f"RII của 4 câu trên dữ liệu thật Aceh (n = {n}), tính từ bảng tần suất:", "")
    bang(rii.assign(noi_dung=[TEN[c] for c in rii.index]).round(3))
    ghi(f"Cronbach's α của nhóm {NHOM_ACEH[NHOM_ALPHA]} ({k} câu): α = {a:.3f}. α nếu bỏ từng câu:", "")
    bang(pd.Series(bo).round(3).to_frame("alpha_neu_bo"))
    return rii, a, bo


def mo_phong_mot_lan(n, seed, B=0):
    mo_phong.N, mo_phong.SEED = n, seed
    td = mo_phong.sinh_du_lieu()[0].drop(columns="phieu")
    m, khoi = mo_hinh(td)
    kq = m.uoc_luong(td)
    beta = kq.he_so.set_index(["tu", "den"]).beta
    H = PLSSEM.htmt(td, khoi, mo_phong.NOI_BO + mo_phong.BEN_NGOAI + ["EF"])
    H = H.combine_first(H.T)
    tam_giac = H.where(np.triu(np.ones(H.shape, bool), 1)).stack()
    dong = {"n": n, "seed": seed, "beta_INT": beta[("INT", "EF")], "beta_EXT": beta[("EXT", "EF")],
            "R2_EF": kq.r2["EF"], "htmt_max": tam_giac.max(), "so_cap_htmt_085": int((tam_giac > 0.85).sum())}
    if B:
        hs_bs, _ = m.bootstrap(td, B=B, seed=7, hien=None)
        tt = tom_tat_bootstrap(beta, hs_bs)
        for ten, khoa in [("INT", ("INT", "EF")), ("EXT", ("EXT", "EF"))]:
            dong[f"se_{ten}"] = tt.at[khoa, "se"]
            dong[f"t_{ten}"] = tt.at[khoa, "t"]
    return dong


def thuc_nghiem_2(B):
    mo_phong.N, mo_phong.SEED = 314, 2022
    seed = pd.DataFrame([mo_phong_mot_lan(314, s) for s in SEEDS]).set_index("seed").drop(columns="n")
    seed.round(3).to_csv(TAB / "tn_seed.csv")
    co_mau = pd.DataFrame([mo_phong_mot_lan(n, 2022, B) for n in CO_MAU]).set_index("n").drop(columns="seed")
    co_mau.round(4).to_csv(TAB / "tn_co_mau.csv")
    mo_phong.N, mo_phong.SEED = 314, 2022

    se314 = co_mau.loc[314, ["se_INT", "se_EXT"]].mean()
    n_can = {se: int(round(314 * (se314 / se) ** 2, -2)) for se in SE_BAI_BAO}
    he_so = np.polyfit(np.log(co_mau.index), np.log(co_mau[["se_INT", "se_EXT"]].mean(axis=1)), 1)[0]

    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    for ten, mau in [("INT", "#2e75b6"), ("EXT", "#c55a11")]:
        ax.plot(co_mau.index, co_mau[f"se_{ten}"], "o-", color=mau,
                label=f"Sai số chuẩn bootstrap {'nội bộ' if ten == 'INT' else 'bên ngoài'} → EF")
    x = np.array([50, 70000])
    ax.plot(x, se314 * np.sqrt(314 / x), ":", color="grey", label="Đường lý thuyết ∝ 1/√n")
    ax.axhspan(*SE_BAI_BAO, color="#ffc7ce", alpha=0.7, label="Sai số chuẩn trong bài báo (0,003–0,006)")
    ax.axvline(314, color="#888", lw=0.8, ls="--")
    ax.text(330, se314 * 2, "n = 314", fontsize=8, color="#555")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("Cỡ mẫu n (thang log)")
    ax.set_ylabel("Sai số chuẩn (thang log)")
    ax.set_title("Sai số chuẩn của hệ số đường dẫn theo cỡ mẫu (dữ liệu mô phỏng)")
    ax.legend(fontsize=7.5, loc="lower left")
    ax.grid(color="#eee", which="both")
    fig.tight_layout()
    fig.savefig(FIG / "tn_co_mau.png", dpi=200)
    plt.close(fig)

    ghi("## 2. Đổi tham số mô phỏng và chạy lại PLS-SEM", "",
        "### 2.1. Đổi seed (n = 314, cùng cấu trúc mô hình)", "")
    bang(seed.round(3))
    ghi(f"Qua {len(SEEDS)} seed, β bên ngoài luôn lớn hơn β nội bộ "
        f"({(seed.beta_EXT > seed.beta_INT).sum()}/{len(SEEDS)} lần). β nội bộ dao động "
        f"{seed.beta_INT.min():.3f}–{seed.beta_INT.max():.3f}, β bên ngoài {seed.beta_EXT.min():.3f}–{seed.beta_EXT.max():.3f}, "
        f"R² {seed.R2_EF.min():.3f}–{seed.R2_EF.max():.3f}.", "",
        f"### 2.2. Đổi cỡ mẫu (seed 2022, bootstrap {B} lần)", "")
    bang(co_mau[["beta_INT", "se_INT", "t_INT", "beta_EXT", "se_EXT", "t_EXT", "R2_EF"]].round(3))
    so = lambda v: f"{v:,}".replace(",", ".")
    ghi(f"Độ dốc log(sai số) theo log(n) = {he_so:.2f}".replace(".", ",") + " (lý thuyết −0,5). Muốn sai số chuẩn "
        f"chỉ còn 0,006 cần n ≈ {so(n_can[0.006])}; còn 0,003 thì cần n ≈ {so(n_can[0.003])}. Bài báo có 314 phiếu.", "")
    return seed, co_mau, n_can, he_so


def thuc_nghiem_3():
    kh = {ma: m for ma, _, _, _, m, _ in vd.CONG_VIEC}
    goc = max(vd.duong_gang(kh).values())
    dong = []
    for ma, ten, *_ in vd.CONG_VIEC:
        tre5 = max(vd.duong_gang({**kh, ma: kh[ma] + 5}).values())
        dai = max(vd.duong_gang({**kh, ma: kh[ma] + 1000}).values()) - 1000
        dong.append({"viec": ma, "ten": ten, "du_tru_ngay": goc - dai, "ket_thuc_khi_tre_5": tre5,
                     "du_an_tre_them": tre5 - goc})
    tre = pd.DataFrame(dong).set_index("viec")
    tre.to_csv(TAB / "tn_tre_viec.csv")

    goc_rr = list(vd.RUI_RO)
    kich_ban = {"Gốc": {}, "Giảm R1 (0,40 → 0,15)": {"R1": 0.15}, "Giảm R11 (0,40 → 0,15)": {"R11": 0.15},
                "Giảm R4 (0,35 → 0,15)": {"R4": 0.15}, "Giảm cả R1 và R11": {"R1": 0.15, "R11": 0.15}}
    kq = {}
    for ten, doi in kich_ban.items():
        vd.RUI_RO = [(r[0], r[1], r[2], r[3], doi.get(r[0], r[4]), *r[5:]) for r in goc_rr]
        tong = vd.monte_carlo()[1]
        kq[ten] = {"trung_binh": tong.mean(), "P50": tong.quantile(.5), "P80": tong.quantile(.8),
                   "P90": tong.quantile(.9), "kip_han_95": (tong <= vd.HAN_CHOT).mean()}
    vd.RUI_RO = goc_rr
    ung_pho = pd.DataFrame(kq).T
    ung_pho["P80_giam"] = ung_pho.at["Gốc", "P80"] - ung_pho.P80
    ung_pho.round(3).to_csv(TAB / "tn_ung_pho.csv", index_label="kich_ban")

    fig, ax = plt.subplots(figsize=(7.5, 3.8))
    mau = ["#c00000" if v > 0 else "#9dc3e6" for v in tre.du_an_tre_them]
    ax.bar(tre.index, tre.du_an_tre_them, color=mau)
    for x, (v, f) in enumerate(zip(tre.du_an_tre_them, tre.du_tru_ngay)):
        ax.text(x, v + 0.1, f"{v:g}" if v else f"dự trữ {f:g}", ha="center", fontsize=7.5)
    ax.set_ylim(0, 6)
    ax.set_ylabel("Số ngày dự án bị lùi")
    ax.set_title("Dự án lùi bao nhiêu ngày khi từng công việc trễ 5 ngày")
    ax.grid(axis="y", color="#eee")
    fig.tight_layout()
    fig.savefig(FIG / "tn_tre_viec.png", dpi=200)
    plt.close(fig)

    ghi("## 3. Kịch bản trễ và kịch bản ứng phó (dự án HTTT mẫu)", "",
        f"### 3.1. Mỗi công việc trễ 5 ngày (thời lượng khả dĩ, kế hoạch {goc} ngày)", "")
    bang(tre)
    ghi("Kiểm tra trên MS Project: mở `vi-du-httt-T5-tre.xml` (T5 trễ 5 ngày) và `vi-du-httt-T6-tre.xml` "
        "(T6 trễ 5 ngày), so ngày kết thúc với `vi-du-httt.xml`.", "",
        "### 3.2. Giảm xác suất rủi ro (Monte Carlo 10.000 lần, cùng chuỗi số ngẫu nhiên)", "")
    bang(ung_pho.round(3))
    return tre, ung_pho


def main():
    B = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    TAB.mkdir(parents=True, exist_ok=True)
    ghi("# Thực nghiệm bổ sung", "",
        f"File này do `src/thuc_nghiem.py` sinh ra. Dữ liệu mô phỏng chỉ sinh trong bộ nhớ, không ghi đè `data/simulated/`.", "")
    thuc_nghiem_1()
    thuc_nghiem_2(B)
    thuc_nghiem_3()
    (ROOT / "results" / "thuc-nghiem.md").write_text("\n".join(bao_cao), encoding="utf-8")
    print("\n".join(bao_cao))


if __name__ == "__main__":
    main()
