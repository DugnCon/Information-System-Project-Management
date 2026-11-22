"""Cây quyết định và giá trị tiền tệ kỳ vọng (EMV) cho quyết định ra mắt tháng 8-9/2013.

Ba phương án: (a) ra mắt đầy đủ 1/10/2013; (b) ra mắt theo giai đoạn, giới hạn truy cập; (c) lùi ngày ra mắt 2 tháng.
Kết quả tính bằng chi phí (triệu USD, dấu âm), EMV = tổng xác suất x kết quả (Schwalbe 2019, tr. 447).
Số từ nguồn: FFM 58 -> 207 triệu USD, vượt chi do unauthorized commitment 28 triệu USD (OIG tr. 42, EN 57 tr. 79);
6 hợp đồng 824 triệu USD (OIG tr. 42); hệ thống dùng được sau khoảng 2 tháng (OIG tr. ii, 39).
Các tham số còn lại là giả định G13-G16 của báo cáo.
Chạy: python src/cay_quyet_dinh.py
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from chung import MAU, luu_bang, luu_hinh, so_vn

# ---- Tham số (G13: suy từ số nguồn; G14-G16: giả định)
R = 207 - 58 - 28           # chi phí khắc phục khi sập toàn diện, triệu USD (G13)
B = 824 / 30                # chi phí duy trì một tháng dự án, triệu USD/tháng (G13, khung 30 tháng của G5)
T_SUA = 2.0                 # số tháng đến khi hệ thống dùng được nếu sập (nguồn: 1/10 -> 1/12/2013)
K = 100.0                   # chi phí uy tín, chính trị quy đổi của một lần sập công khai (G14)
P_SAP = 0.8                 # P(sập | ra mắt đầy đủ) (G15)
# G16: phương án (b) giai đoạn và (c) lùi ngày
B_TI_LE_P = 0.5             # p_b = 0,5 p
B_TI_LE_HQ = 0.5            # hậu quả khi sập ở (b) bằng 50% (R, thời gian sửa, K)
B_CHAC = 0.5                # (b) chắc chắn mất 0,5 tháng B do mở dần
C_LUI = 2.0                 # (c) lùi 2 tháng
C_TI_LE_P = 0.5             # p_c = 0,5 p
C_K_LUI = 0.5               # công bố lùi hạn tốn 0,5K


def ket_qua(p=P_SAP, r=R, b=B, k=K, tl_b=B_TI_LE_P, hq_b=B_TI_LE_HQ):
    """Trả về danh sách nhánh (phuong_an, nhanh, xac_suat, chi_phi) và EMV theo phương án."""
    nhanh = []
    # (a) ra mắt đầy đủ
    sap_a = r + T_SUA * b + k
    nhanh += [("a", "Sập", p, -sap_a), ("a", "Không sập", 1 - p, 0.0)]
    # (b) ra mắt theo giai đoạn
    pb = min(1.0, tl_b * p)
    chac_b = B_CHAC * b
    sap_b = chac_b + hq_b * (r + T_SUA * b + k)
    nhanh += [("b", "Sập (quy mô nhỏ)", pb, -sap_b), ("b", "Không sập", 1 - pb, -chac_b)]
    # (c) lùi ngày
    pc = C_TI_LE_P * p
    chac_c = C_LUI * b + C_K_LUI * k
    sap_c = chac_c + 0.5 * r + 0.5 * T_SUA * b + k
    nhanh += [("c", "Sập sau khi lùi", pc, -sap_c), ("c", "Không sập", 1 - pc, -chac_c)]
    df = pd.DataFrame(nhanh, columns=["phuong_an", "nhanh", "xac_suat", "chi_phi"])
    emv = df.assign(t=df.xac_suat * df.chi_phi).groupby("phuong_an")["t"].sum()
    return df, emv


TEN = {"a": "(a) Ra mắt đầy đủ 1/10", "b": "(b) Ra mắt theo giai đoạn", "c": "(c) Lùi 2 tháng"}


def emv_np(ps, r=R, b=B, k=K, tl_b=B_TI_LE_P, hq_b=B_TI_LE_HQ):
    """EMV của (a), (b), (c) cho mảng xác suất ps (cùng công thức với ket_qua, dạng vector)."""
    pb = np.minimum(1.0, tl_b * ps)
    pc = C_TI_LE_P * ps
    chac_b = B_CHAC * b
    chac_c = C_LUI * b + C_K_LUI * k
    ea = -ps * (r + T_SUA * b + k)
    eb = -chac_b - pb * hq_b * (r + T_SUA * b + k)
    ec = -chac_c - pc * (0.5 * r + 0.5 * T_SUA * b + k)
    return np.column_stack([ea, eb, ec])


def diem_hoa_von(**kw):
    """Tìm p mà EMV hai phương án bằng nhau (quét lưới)."""
    ps = np.linspace(0, 1, 10001)
    e = emv_np(ps, **kw)   # cột a, b, c
    out = {}
    for i, j, ten in [(0, 1, "a_b"), (0, 2, "a_c"), (1, 2, "b_c")]:
        d = e[:, i] - e[:, j]
        doi = np.where(np.sign(d[:-1]) != np.sign(d[1:]))[0]
        out[ten] = ps[doi[0]] if len(doi) else np.nan
    return out


def ve_cay(df, emv):
    fig, ax = plt.subplots(figsize=(7.2, 3.6))
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7)
    goc = (0.6, 3.5)
    ax.plot(*goc, "s", color=MAU["xanh"], ms=14)
    ax.text(goc[0], goc[1] - 0.45, "Quyết định\n8-9/2013", ha="center", va="top", fontsize=8)
    ys = {"a": 6.0, "b": 3.5, "c": 1.0}
    tot = emv.idxmax()
    vt_nhan = {"a": (1.35, 5.3, "right"), "b": (2.15, 3.62, "center"), "c": (1.35, 1.7, "right")}
    for pa, y in ys.items():
        mau = MAU["luc"] if pa == tot else MAU["xam"]
        ax.plot([goc[0] + 0.2, 3.45], [goc[1], y], color=mau, lw=1.8 if pa == tot else 1)
        x_n, y_n, ha = vt_nhan[pa]
        ax.text(x_n + (0.55 if ha == "right" else 0), y_n, TEN[pa], fontsize=8, ha=ha, color=mau,
                va="bottom", fontweight="bold" if pa == tot else "normal")
        ax.plot(3.45, y, "o", color=MAU["cam"], ms=13, zorder=3)
        ax.text(3.45, y - 0.4, f"EMV = {so_vn(emv[pa], 1)}", ha="center", va="top", fontsize=8,
                fontweight="bold" if pa == tot else "normal")
        con = df[df.phuong_an == pa]
        for k, (_, r) in enumerate(con.iterrows()):
            y2 = y + (0.65 if k == 0 else -0.65)
            ax.plot([3.45, 6.0], [y, y2], color=MAU["xam"], lw=0.8)
            ax.text(4.9, (y + y2) / 2 + (0.18 if k == 0 else -0.18), f"p = {so_vn(r.xac_suat, 2)}",
                    fontsize=7.5, ha="center", va="center")
            ax.text(6.1, y2, f"{r.nhanh}: {so_vn(r.chi_phi, 1)}", fontsize=8, va="center")
    ax.text(10, 6.95, "Đơn vị: triệu USD (chi phí mang dấu âm)", ha="right", fontsize=7, color=MAU["xam"])
    luu_hinh(fig, "cay_quyet_dinh")


def ve_do_nhay(bang_p):
    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    for pa, mau in zip("abc", [MAU["do"], MAU["luc"], MAU["xanh"]]):
        ax.plot(bang_p.p, bang_p[pa], color=mau, label=TEN[pa], lw=1.6)
    ax.axvline(P_SAP, color=MAU["xam"], ls="--", lw=0.8)
    ax.text(P_SAP + 0.01, ax.get_ylim()[0] * 0.95, "p cơ sở (G15)", fontsize=7, color=MAU["xam"])
    ax.set_xlabel("P(sập | ra mắt đầy đủ 1/10/2013)")
    ax.set_ylabel("EMV (triệu USD)")
    ax.legend(frameon=False, fontsize=8)
    ax.set_title("Độ nhạy của EMV theo xác suất sập")
    luu_hinh(fig, "cay_quyet_dinh_do_nhay")


def main():
    df, emv = ket_qua()
    df["phuong_an_ten"] = df.phuong_an.map(TEN)
    df["chi_phi"] = df.chi_phi.round(2)
    df["xac_suat"] = df.xac_suat.round(3)
    luu_bang(df[["phuong_an_ten", "nhanh", "xac_suat", "chi_phi"]], "cay_quyet_dinh")

    # Độ nhạy theo p
    ps = np.round(np.linspace(0, 1, 101), 2)
    bang_p = pd.DataFrame([dict(p=p, **ket_qua(p=p)[1].round(2).to_dict()) for p in ps])
    luu_bang(bang_p, "cay_quyet_dinh_theo_p")

    # Độ nhạy theo các giả định khác: EMV tại p cơ sở và điểm hòa vốn
    kb = [("Cơ sở", {}), ("R x0,5 (G13)", dict(r=R * 0.5)), ("R x1,5 (G13)", dict(r=R * 1.5)),
          ("K = 0 (G14)", dict(k=0.0)), ("K = 300 (G14)", dict(k=300.0)),
          ("B x0,5 (G13)", dict(b=B * 0.5)), ("B x1,5 (G13)", dict(b=B * 1.5)),
          ("p_b = 0,75p (G16)", dict(tl_b=0.75)), ("p_b = p (G16)", dict(tl_b=1.0)),
          ("p_b = p, hậu quả như (a) (G16)", dict(tl_b=1.0, hq_b=1.0))]
    dong = []
    for ten, kw in kb:
        e = ket_qua(**kw)[1]
        hv = diem_hoa_von(**kw)
        dong.append({"kich_ban": ten, "emv_a": round(e["a"], 1), "emv_b": round(e["b"], 1),
                     "emv_c": round(e["c"], 1), "tot_nhat": TEN[e.idxmax()],
                     "p_hoa_von_a_b": round(hv["a_b"], 3), "p_hoa_von_a_c": round(hv["a_c"], 3),
                     "p_hoa_von_b_c": round(hv["b_c"], 3)})
    luu_bang(pd.DataFrame(dong), "cay_quyet_dinh_do_nhay")

    ve_cay(df, emv)
    ve_do_nhay(bang_p)
    print("EMV:", emv.round(1).to_dict(), "R =", R, "B =", round(B, 2))
    print(pd.DataFrame(dong).to_string())


if __name__ == "__main__":
    main()
