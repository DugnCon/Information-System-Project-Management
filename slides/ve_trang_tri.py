from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

OUT = Path(__file__).resolve().parent / "hinh"
OUT.mkdir(exist_ok=True)

DAI = [
    (0.00, 0.16, "#0b1f4d"),
    (0.20, 0.10, "#1f5fbf"),
    (0.33, 0.20, "#12357a"),
    (0.56, 0.06, "#7fb0ec"),
    (0.66, 0.12, "#2f73d1"),
    (0.82, 0.05, "#c9dcf6"),
]


def ve(ten, rong, cao, lat=False):
    fig = plt.figure(figsize=(rong, cao), dpi=200)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    doc = 1.6
    for vt, w, mau in DAI:
        x0 = 0.25 + vt
        diem = [(x0, 1.0), (x0 + w, 1.0), (x0 + w + doc, 1.0 - doc * 1.9), (x0 + doc, 1.0 - doc * 1.9)]
        if lat:
            diem = [(1 - x, 1 - y) for x, y in diem]
        ax.add_patch(Polygon(diem, closed=True, fc=mau, ec="none"))
    fig.savefig(OUT / ten, transparent=True)
    plt.close(fig)


ve("goc_tren.png", 4.0, 2.2)
ve("goc_duoi.png", 4.0, 2.2, lat=True)
ve("goc_tren_lon.png", 6.0, 3.6)
ve("goc_duoi_lon.png", 5.0, 3.0, lat=True)
print("ok")
