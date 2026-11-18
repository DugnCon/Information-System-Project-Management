"""Hằng số, đường dẫn và hàm dùng chung cho các script phân tích HealthCare.gov."""
from datetime import date
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
BANG = ROOT / "ket-qua" / "bang"
HINH = ROOT / "ket-qua" / "hinh"
QLDA = ROOT / "quan-ly-du-an"
for p in (BANG, HINH, QLDA):
    p.mkdir(parents=True, exist_ok=True)

D = date.fromisoformat
OIG = "OIG OEI-06-14-00350"

# Ngày gốc của mô hình tiến độ: ngày ký hợp đồng FFM/Hub (OIG tr. 13, 68)
NGAY_KY = D("2011-09-30")
HAN_RA_MAT = D("2013-10-01")      # hạn ra mắt sau khi dời (OIG EN 67, tr. 80)
HAN_GOC = D("2013-07-01")         # ngày ra mắt ban đầu (OIG EN 67, tr. 80)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.titlesize": 10,
    "axes.titleweight": "bold",
    "savefig.dpi": 200,
    "savefig.bbox": "tight",
})

MAU = {"xanh": "#2e75b6", "cam": "#c55a11", "do": "#c00000", "xam": "#8c8c8c", "luc": "#548235",
       "nhat": "#9ecae1", "vang": "#bf9000", "tim": "#7030a0"}


def so_vn(x, chu_so=0):
    """Định dạng số kiểu Việt Nam: 1.234.567,8"""
    s = f"{x:,.{chu_so}f}"
    return s.replace(",", "_").replace(".", ",").replace("_", ".")


def luu_bang(df, ten, index=False):
    df.to_csv(BANG / f"{ten}.csv", index=index, encoding="utf-8-sig")
    return df


def _so_truc(x, pos=None):
    if abs(x - round(x)) < 1e-9:
        return so_vn(round(x))
    return f"{x:.6g}".replace(".", ",")


def dau_phay(fig):
    """Đổi dấu thập phân trên trục số (ScalarFormatter) sang dấu phẩy, nghìn dùng dấu chấm."""
    from matplotlib.ticker import FuncFormatter, ScalarFormatter
    for ax in fig.axes:
        for truc in (ax.xaxis, ax.yaxis):
            if type(truc.get_major_formatter()) is ScalarFormatter:
                truc.set_major_formatter(FuncFormatter(_so_truc))


def luu_hinh(fig, ten):
    dau_phay(fig)
    fig.savefig(HINH / f"{ten}.png", dpi=200)
    plt.close(fig)


def thang_tu_ky(ngay):
    """Số tháng (thập phân) từ ngày ký hợp đồng 30/9/2011."""
    return (ngay - NGAY_KY).days / 30.4375


def ngay_tu_thang(m):
    from datetime import timedelta
    return NGAY_KY + timedelta(days=round(m * 30.4375))
