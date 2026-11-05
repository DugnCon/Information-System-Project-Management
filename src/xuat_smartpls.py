"""Xuất dữ liệu Aceh và dữ liệu mô phỏng ra CSV để chạy lại trên SmartPLS.

Mô hình bậc 2 dựng theo cách lặp chỉ báo: các câu hỏi của khối nội bộ, bên ngoài
được chép thêm một lần với tiền tố INT_ / EXT_ để gán cho biến bậc 2 trong SmartPLS.
"""
from pathlib import Path

import pandas as pd

import du_lieu_that_aceh as aceh

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "demo_smartpls"


def lap_chi_bao(df, noi_bo, ben_ngoai):
    them = {f"INT_{c}": df[c] for c in noi_bo}
    them.update({f"EXT_{c}": df[c] for c in ben_ngoai})
    return pd.concat([df, pd.DataFrame(them)], axis=1)


def xuat_aceh():
    df = aceh.doc_du_lieu()
    bo = pd.read_csv(ROOT / "results" / "tables" / "aceh_loai_cau.csv").cau.tolist()
    df = df.drop(columns=bo)
    nhom = lambda g: [c for c in df.columns if c.split(".")[0] == g]
    noi_bo = [c for g in aceh.NOI_BO for c in nhom(g)]
    ben_ngoai = [c for g in aceh.BEN_NGOAI for c in nhom(g)]
    lap_chi_bao(df, noi_bo, ben_ngoai).to_csv(OUT / "aceh_68_phieu.csv", index=False)
    return len(df), len(noi_bo), len(ben_ngoai), bo


def xuat_mo_phong():
    df = pd.read_csv(ROOT / "data" / "simulated" / "tac_dong.csv").drop(columns=["phieu", "EF3"])
    noi = ["CL", "CO", "CN", "FD", "TC", "RM", "MR"]
    ngoai = ["EC", "PO", "LP", "EN", "SE", "FM"]
    chon = lambda ds: [c for c in df.columns if c.rstrip("0123456789") in ds]
    noi_bo, ben_ngoai = chon(noi), chon(ngoai)
    lap_chi_bao(df, noi_bo, ben_ngoai).to_csv(OUT / "mo_phong_314_phieu.csv", index=False)
    return len(df), len(noi_bo), len(ben_ngoai)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    print("Aceh:", xuat_aceh())
    print("Mô phỏng:", xuat_mo_phong())
