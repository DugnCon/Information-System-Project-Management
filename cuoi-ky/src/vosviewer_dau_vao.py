"""Tạo tệp đầu vào cho VOSviewer từ dữ liệu OpenAlex về các bài trích dẫn Anthopoulos và cộng sự (2016).

Đầu vào: nguon/s2/full_*.json (OpenAlex, lọc cites:W1155124478, có tóm tắt và danh sách tham chiếu).
Đầu ra (ket-qua/vosviewer/):
- corpus.txt: mỗi dòng là tiêu đề + tóm tắt của một bài, dùng cho bản đồ đồng xuất hiện thuật ngữ.
- ghep_cap_map.txt, ghep_cap_network.txt: mạng ghép cặp thư mục (bibliographic coupling) giữa các bài
  được trích nhiều nhất; độ mạnh liên kết = số tài liệu tham chiếu chung.
"""
import json
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NGUON = ROOT / "nguon" / "s2"
RA = ROOT / "ket-qua" / "vosviewer"
SO_BAI_MANG = 120          # số bài được trích nhiều nhất đưa vào mạng ghép cặp
NGUONG_CHUNG = 2            # chỉ nối hai bài khi có ít nhất 2 tham chiếu chung
BAI_TRUC = "https://openalex.org/W1155124478"


def tom_tat(chi_so):
    if not chi_so:
        return ""
    vi_tri = [(i, tu) for tu, ds in chi_so.items() for i in ds]
    return " ".join(tu for _, tu in sorted(vi_tri))


def doc():
    bai = {}
    for f in sorted(NGUON.glob("full_*.json")):
        for w in json.load(open(f, encoding="utf-8"))["results"]:
            bai[w["id"]] = w
    return list(bai.values())


def nhan(w):
    tg = (w.get("authorships") or [{}])
    ten = ((tg[0].get("author") or {}).get("display_name") or "Không rõ") if tg else "Không rõ"
    ten = ten.replace("‐", "-").replace("‑", "-")
    tu = ten.split()
    ho = tu[-1]
    if len(tu) >= 3 and tu[-2].lower() in {"van", "de", "da", "von", "der", "del", "di", "le"}:
        ho = f"{tu[-2].capitalize()} {tu[-1]}"
    return f"{ho} ({w.get('publication_year')})"


def main():
    RA.mkdir(parents=True, exist_ok=True)
    bai = doc()
    with open(RA / "corpus.txt", "w", encoding="utf-8") as f:
        for w in bai:
            dong = f"{w.get('title') or ''}. {tom_tat(w.get('abstract_inverted_index'))}"
            f.write(" ".join(dong.split()) + "\n")

    chon = sorted(bai, key=lambda w: -(w.get("cited_by_count") or 0))[:SO_BAI_MANG]
    tc = {w["id"]: set(w.get("referenced_works") or []) - {BAI_TRUC} for w in chon}
    ma = {w["id"]: i + 1 for i, w in enumerate(chon)}
    canh = []
    for a, b in combinations(chon, 2):
        chung = len(tc[a["id"]] & tc[b["id"]])
        if chung >= NGUONG_CHUNG:
            canh.append((ma[a["id"]], ma[b["id"]], chung))
    co_canh = {x for c in canh for x in c[:2]}
    with open(RA / "ghep_cap_map.txt", "w", encoding="utf-8") as f:
        f.write("id\tlabel\tweight<Citations>\tscore<Năm>\n")
        for w in chon:
            if ma[w["id"]] in co_canh:
                f.write(f"{ma[w['id']]}\t{nhan(w)}\t{w.get('cited_by_count') or 0}\t{w.get('publication_year')}\n")
    with open(RA / "ghep_cap_network.txt", "w", encoding="utf-8") as f:
        for a, b, c in canh:
            f.write(f"{a}\t{b}\t{c}\n")
    print("bài:", len(bai), "| corpus:", len(bai), "dòng | mạng:", len(co_canh), "nút,", len(canh), "cạnh")


if __name__ == "__main__":
    main()
