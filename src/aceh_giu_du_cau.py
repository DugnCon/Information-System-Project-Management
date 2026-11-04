import sys

import du_lieu_that_aceh as a
from pls_sem import PLSSEM


def main():
    B = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    df = a.doc_du_lieu()
    khoi = {g: [c for c in df.columns if c.split(".")[0] == g] for g in a.NHOM}
    khoi["Y"] = ["Y1", "Y2", "Y3", "Y4"]
    khoi["INT"] = [c for g in a.NOI_BO for c in khoi[g]]
    khoi["EXT"] = [c for g in a.BEN_NGOAI for c in khoi[g]]
    duong = [(g, "INT") for g in a.NOI_BO] + [(g, "EXT") for g in a.BEN_NGOAI] + [("INT", "Y"), ("EXT", "Y")]
    m = PLSSEM(khoi, duong)
    k = m.uoc_luong(df)
    hs_bs, _ = m.bootstrap(df, B=B, seed=12, hien=max(B // 5, 1))
    kq = a.tom_tat_bootstrap(k.he_so.set_index(["tu", "den"]).beta, hs_bs).loc[[("INT", "Y"), ("EXT", "Y")]]
    kq.round(4).to_csv(a.TAB / "aceh_he_so_bac2_giu_du_cau.csv")
    print(kq.round(3))


if __name__ == "__main__":
    main()
