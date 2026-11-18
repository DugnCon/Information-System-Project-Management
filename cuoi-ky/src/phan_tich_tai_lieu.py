"""Phân tích tài liệu quanh bài Anthopoulos và cộng sự (2016), GIQ 33(1): 161-173.

(i)  tài liệu bài báo tham chiếu: data/tai_lieu_tham_chieu.csv (Crossref), data/tham_chieu_openalex.csv (OpenAlex)
(ii) bài báo trích dẫn bài báo:   data/bai_trich_dan.csv (OpenAlex, lọc cites:W1155124478)
Dữ liệu tải ngày 18/11/2026 bằng API công khai của Crossref và OpenAlex.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
HINH = ROOT / "ket-qua" / "hinh"
BANG = ROOT / "ket-qua" / "bang"

CHU_DE = {
    "Thất bại, thành công dự án CNTT": ["fail", "success", "termination", "vasa", "warning", "mistake", "causes of project"],
    "Chính phủ điện tử": ["e-government", "egovernment", "e‐government", "government 2.0", "digital government", "e-governance", "we-government"],
    "Mạng xã hội, phân tích cảm xúc": ["twitter", "social media", "sentiment", "tweet", "mood", "crowd"],
    "Quản lý dự án, chuẩn kiến thức": ["project management", "body of knowledge", "pmbok", "standards", "planning, scheduling"],
    "Các bên liên quan, tổ chức, chính trị": ["stakeholder", "politic", "leadership", "organizational", "portfolio"],
}


def gan_chu_de(tieu_de: str) -> str:
    t = str(tieu_de).lower()
    for ten, tu in CHU_DE.items():
        if any(x in t for x in tu):
            return ten
    return "Khác (phương pháp, nguồn tin, báo chí)"


def tham_chieu():
    ref = pd.read_csv(DATA / "tai_lieu_tham_chieu.csv")
    ref["chu_de"] = ref.tieu_de.map(gan_chu_de)
    nhom = ref.groupby("chu_de").size().sort_values(ascending=False).rename("so_tai_lieu")
    nhom.to_csv(BANG / "tham_chieu_theo_chu_de.csv")
    oa = pd.read_csv(DATA / "tham_chieu_openalex.csv").sort_values("so_lan_duoc_trich", ascending=False)
    oa.head(15).to_csv(BANG / "tham_chieu_trich_nhieu.csv", index=False)
    nam = pd.to_numeric(ref.nam, errors="coerce").dropna()
    return ref, nhom, oa, nam


def trich_dan():
    c = pd.read_csv(DATA / "bai_trich_dan.csv").drop_duplicates("openalex_id")
    theo_nam = c.groupby("nam").size().rename("so_bai")
    theo_nam.to_csv(BANG / "trich_dan_theo_nam.csv")
    linh_vuc = c.linh_vuc.fillna("Không rõ").value_counts().rename("so_bai")
    linh_vuc.to_csv(BANG / "trich_dan_theo_linh_vuc.csv")
    noi_dang = c.noi_dang.fillna("").replace("", "Không rõ").value_counts().head(10).rename("so_bai")
    noi_dang.to_csv(BANG / "trich_dan_noi_dang.csv")
    top = c.sort_values("so_lan_duoc_trich", ascending=False).head(10)
    top.to_csv(BANG / "trich_dan_noi_bat.csv", index=False)
    return c, theo_nam, linh_vuc, noi_dang, top


LINH_VUC_VI = {
    "Social Sciences": "Khoa học xã hội",
    "Decision Sciences": "Khoa học quyết định",
    "Computer Science": "Khoa học máy tính",
    "Business, Management and Accounting": "Kinh doanh - Quản lý - Kế toán",
    "Economics, Econometrics and Finance": "Kinh tế",
    "Engineering": "Kỹ thuật",
    "Medicine": "Y học",
    "Health Professions": "Nghề y tế",
    "Arts and Humanities": "Nghệ thuật, nhân văn",
    "Psychology": "Tâm lý học",
    "Không rõ": "Không rõ",
}
TIEU_DE = dict(fontsize=11, fontweight="bold")


def ve(nhom, nam, theo_nam, linh_vuc, tong_trich_dan):
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.2), gridspec_kw={"width_ratios": [1.15, 1]})
    nhom_s = nhom.sort_values()
    nhom_s.plot.barh(ax=ax[0], color="#4472c4")
    ax[0].set_xlabel("Số tài liệu")
    ax[0].set_ylabel("")
    ax[0].set_title("(a) 79 tài liệu tham chiếu theo chủ đề", **TIEU_DE)
    ax[0].set_xlim(0, nhom_s.max() * 1.15)
    for i, v in enumerate(nhom_s):
        ax[0].text(v + 0.3, i, str(v), va="center", fontsize=9)
    nam.astype(int).value_counts().sort_index().plot.bar(ax=ax[1], color="#a9c4eb")
    ax[1].set_xlabel("Năm xuất bản")
    ax[1].set_ylabel("Số tài liệu")
    ax[1].set_title(f"(b) Năm xuất bản ({len(nam)} tài liệu có năm)", **TIEU_DE)
    ax[1].tick_params(axis="x", labelsize=7, rotation=90)
    fig.tight_layout()
    fig.savefig(HINH / "tai_lieu_tham_chieu.png", dpi=200, bbox_inches="tight")
    plt.close(fig)

    fig, ax = plt.subplots(1, 2, figsize=(12, 4.2))
    theo_nam = theo_nam[theo_nam.index <= 2026]
    theo_nam.index = theo_nam.index.astype(int)
    theo_nam.plot.bar(ax=ax[0], color="#c55a11")
    ax[0].set_xlabel("Năm")
    ax[0].set_ylabel("Số bài trích dẫn")
    ax[0].tick_params(axis="x", rotation=0)
    ax[0].set_title(f"(a) {int(theo_nam.sum())} bài có năm (tổng {tong_trich_dan}), theo năm", **TIEU_DE)
    lv = linh_vuc.head(8).sort_values()
    lv.index = [LINH_VUC_VI.get(x, x) for x in lv.index]
    lv.plot.barh(ax=ax[1], color="#c55a11")
    ax[1].set_xlim(0, lv.max() * 1.15)
    for i, v in enumerate(lv):
        ax[1].text(v + 2, i, str(v), va="center", fontsize=9)
    ax[1].set_xlabel("Số bài")
    ax[1].set_ylabel("")
    ax[1].set_title("(b) Lĩnh vực của bài trích dẫn (OpenAlex)", **TIEU_DE)
    fig.tight_layout()
    fig.savefig(HINH / "bai_trich_dan.png", dpi=200, bbox_inches="tight")
    plt.close(fig)


# Hướng nghiên cứu của bài trích dẫn, gán theo từ khóa trong tiêu đề (thứ tự ưu tiên từ trên xuống)
HUONG = {
    "Agile, đội dịch vụ số, quản trị CNTT": ["agile", "digital service", "it governance", "adaptive governance", "e-leadership", "leadership"],
    "Thất bại, thành công, rủi ro dự án": ["fail", "success", "overrun", "risk", "project"],
    "Chấp nhận và niềm tin của người dùng": ["adoption", "trust", "acceptance", "intention", "satisfaction", "use behavior"],
    "Mạng xã hội, tham gia điện tử": ["social media", "twitter", "participation", "citizen engagement", "co-production", "coproduction"],
    "AI, thuật toán, dữ liệu": ["artificial intelligence", " ai ", "ai-", "algorithm", "chatbot", "machine learning", "big data", "data"],
    "Chuyển đổi số, thành phố thông minh": ["digital transformation", "smart cit", "digitalization", "digitalisation"],
}

# Tài liệu được chọn phân tích sâu (chọn tay: chủ đề gần nhất với thất bại dự án CNTT công / QLDA)
CHON_THAM_CHIEU = [
    "10.1109/17.62322", "10.1201/1078.10580530/46352.23.4.20060901/95110.4", "10.1111/j.1540-6210.2007.00778.x",
    "10.1016/j.giq.2006.02.010", "10.4018/jegr.2011040104", "10.1108/17506161211214804", "10.1109/ms.2003.1184161",
]
CHON_TRICH_DAN = [
    "10.1016/j.giq.2016.07.004", "10.1016/j.giq.2019.07.001", "10.1016/j.giq.2019.02.002", "10.1016/j.giq.2019.101416",
    "10.1016/j.giq.2020.101518", "10.1080/07421222.2022.2096544", "10.12821/ijispm090304",
]


def gan_huong(tieu_de: str) -> str:
    t = " " + str(tieu_de).lower() + " "
    for ten, tu in HUONG.items():
        if any(x in t for x in tu):
            return ten
    return "Khác"


def chon_loc():
    ref = pd.read_csv(DATA / "tai_lieu_tham_chieu.csv")
    oa = pd.read_csv(DATA / "tham_chieu_openalex.csv")
    oa["doi_ngan"] = oa.doi.str.replace("https://doi.org/", "", regex=False).str.lower()
    ref["doi_ngan"] = ref.doi.str.lower()
    r = ref[ref.doi_ngan.isin(CHON_THAM_CHIEU)].merge(oa[["doi_ngan", "so_lan_duoc_trich"]], on="doi_ngan", how="left")
    r.drop(columns="doi_ngan").to_csv(BANG / "tham_chieu_chon_phan_tich.csv", index=False)
    c = pd.read_csv(DATA / "bai_trich_dan.csv").drop_duplicates("openalex_id")
    c["huong"] = c.tieu_de.map(gan_huong)
    huong = c.huong.value_counts().rename("so_bai")
    huong.to_csv(BANG / "trich_dan_theo_huong.csv")
    c["doi_ngan"] = c.doi.str.replace("https://doi.org/", "", regex=False).str.lower()
    t = c[c.doi_ngan.isin(CHON_TRICH_DAN)].sort_values("nam")
    t[["doi", "tieu_de", "nam", "so_lan_duoc_trich", "noi_dang", "huong"]].to_csv(BANG / "trich_dan_chon_phan_tich.csv", index=False)
    giq = (c.noi_dang == "Government Information Quarterly").sum()
    return r, huong, t, giq


def main():
    HINH.mkdir(parents=True, exist_ok=True)
    BANG.mkdir(parents=True, exist_ok=True)
    ref, nhom, oa, nam = tham_chieu()
    c, theo_nam, linh_vuc, noi_dang, top = trich_dan()
    ve(nhom, nam, theo_nam, linh_vuc, len(c))
    print("Tham chiếu:", len(ref), "| có trong OpenAlex:", len(oa))
    print(nhom.to_string())
    print("Năm tham chiếu:", int(nam.min()), "-", int(nam.max()), "| trung vị", int(nam.median()))
    print("Bài trích dẫn:", len(c))
    print(theo_nam.to_string())
    print(linh_vuc.head(8).to_string())
    print(noi_dang.to_string())
    print(top[["nam", "so_lan_duoc_trich", "tieu_de", "noi_dang"]].to_string())
    r, huong, t, giq = chon_loc()
    print("Hướng nghiên cứu của bài trích dẫn (theo từ khóa tiêu đề):")
    print(huong.to_string())
    print("Số bài trên GIQ:", giq)
    print(r[["tac_gia", "nam", "so_lan_duoc_trich"]].to_string())
    print(t[["nam", "so_lan_duoc_trich", "huong"]].to_string())


if __name__ == "__main__":
    main()
