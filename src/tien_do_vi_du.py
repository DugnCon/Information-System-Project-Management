from datetime import date
from pathlib import Path
from xml.sax.saxutils import escape

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "quan-ly-du-an"
TAB = ROOT / "results" / "tables"
FIG = ROOT / "results" / "figures"

D = date.fromisoformat

NGHI_SON = {
    "ten": "Liên hợp Lọc hóa dầu Nghi Sơn",
    "file": "nghi-son.xml",
    "bl0": "Kế hoạch khi ký hợp đồng EPC (1/2013)",
    "bl1": "Kế hoạch điều chỉnh của PVN (2/2017)",
    "viec": [
        ("1", "Chuẩn bị đầu tư"),
        ("1.1", "Ký hợp đồng EPC với liên danh do JGC đứng đầu", D("2013-01-27"), None, None, None, "TC",
         "Plastemart 31/01/2013", ""),
        ("1.2", "Nhận giấy chứng nhận quyền sử dụng đất và giấy phép xây dựng", D("2013-07-22"), None, None, None, "",
         "Việt Nam News/Bizhub 23/07/2013", ""),
        ("2", "Xây dựng (EPC)"),
        ("2.1", "Thi công xây dựng và lắp đặt", D("2013-07-01"), D("2017-04-30"), (D("2013-07-01"), D("2016-12-31")),
         None, "CO", "Tạp chí Công Thương 01/05/2018; Plastemart 31/01/2013",
         "Kế hoạch gốc: bắt đầu mùa hè 2013, hoàn thành cơ khí cuối 2016"),
        ("2.2", "Hoàn thành cơ khí", D("2017-04-30"), None, (D("2016-12-31"), None), (D("2017-03-31"), None), "CO",
         "Offshore Technology 24/07/2017; Báo Đấu thầu 22/02/2017", ""),
        ("3", "Chạy thử và đưa vào vận hành"),
        ("3.1", "Chạy thử các phân xưởng, sửa lỗi mối hàn", D("2017-05-01"), D("2018-04-30"), None,
         (D("2017-04-01"), D("2017-09-30")), "CO, MR", "VietnamFinance 22/01/2018; MEED 09/08/2018",
         "Đến 1/2018 chạy thử đạt 39%, chậm 54% so với kế hoạch; phải sửa lỗi chất lượng mối hàn"),
        ("3.2", "Xuất lô sản phẩm thương mại đầu tiên (xăng RON 92)", D("2018-05-01"), None, None,
         (D("2017-09-30"), None), "CO, MR", "Tạp chí Công Thương 01/05/2018; Báo Đấu thầu 22/02/2017", ""),
        ("3.3", "Vận hành thử nâng công suất, khắc phục lỗi thi công", D("2018-05-01"), D("2018-11-13"), None, None, "CO",
         "MEED 09/08/2018", "MEED: chậm khoảng 16 tháng do lỗi hàn và lỗi thi công"),
        ("3.4", "Vận hành thương mại", D("2018-11-14"), None, (D("2017-06-30"), None), (D("2017-12-31"), None),
         "CO, MR", "VOV 26/01/2022; Plastemart 31/01/2013; Báo Đấu thầu 22/02/2017",
         "Hội đồng nghiệm thu Nhà nước chấp thuận kết quả nghiệm thu của chủ đầu tư"),
    ],
}

THAI_BINH_2 = {
    "ten": "Nhà máy Nhiệt điện Thái Bình 2",
    "file": "thai-binh-2.xml",
    "bl0": "Kế hoạch đấu thầu được duyệt (2/2011, gói EPC 45 tháng)",
    "bl1": "Kế hoạch nước rút của PVN (2/2022)",
    "viec": [
        ("1", "Chuẩn bị đầu tư"),
        ("1.1", "Phê duyệt dự án, tổng mức đầu tư 31.505,4 tỷ đồng", D("2010-07-01"), None, None, None, "FD",
         "Báo Đấu thầu 07/08/2020", "Nguồn chỉ ghi tháng 7/2010"),
        ("1.2", "Phê duyệt kế hoạch đấu thầu, gói EPC 45 tháng", D("2011-02-21"), None, None, None, "TC",
         "Báo Đấu thầu 07/08/2020", "Thanh tra: thời gian 45 tháng vượt mức 18 tháng cho phép với gói chỉ định thầu"),
        ("1.3", "Lễ khởi công", D("2011-03-01"), None, None, None, "", "DTiNews 01/03/2011", ""),
        ("1.4", "Chỉ định PVC làm tổng thầu EPC", D("2011-10-06"), None, None, None, "TC, CO",
         "Báo Đấu thầu 07/08/2020", "Chỉ định thầu khi PVC chưa đủ điều kiện, chưa có kinh nghiệm EPC nhiệt điện"),
        ("2", "Thi công EPC"),
        ("2.1", "Thi công giai đoạn đầu", D("2011-03-01"), D("2018-07-31"), (D("2011-03-01"), D("2014-11-30")), None,
         "CO, CL, FD", "Báo Đấu thầu 07/08/2020",
         "Tổng mức đầu tư điều chỉnh 2 lần (2011, 2016) lên 41.799,1 tỷ đồng; lãi vay 2016–2019 là 81,867 triệu USD"),
        ("2.2", "Gần như dừng thi công, dự án đình trệ", D("2018-08-01"), D("2020-12-31"), None, None, "CL, CO, PO, EC",
         "Bộ Công Thương 09/05/2022; The Investor 08/05/2022",
         "Nguồn: dừng từ 8/2018, đình trệ trong giai đoạn 2018–2021; ngày kết thúc là ước lượng"),
        ("2.3", "Thi công trở lại và hoàn thiện", D("2021-01-01"), D("2022-02-22"), None, None, "",
         "The Investor 08/05/2022", "Ngày bắt đầu là ước lượng; nguồn chỉ nói thi công trở lại sau khi Chính phủ can thiệp"),
        ("3", "Chạy thử và vận hành"),
        ("3.1", "Đốt dầu lần đầu tổ máy 1", D("2022-02-23"), None, None, (D("2022-02-23"), None), "",
         "Bộ Công Thương 23/02/2022; Tạp chí Công Thương 05/02/2022", ""),
        ("3.2", "Hòa lưới tổ máy 1", D("2022-05-12"), None, None, (D("2022-05-19"), None), "",
         "Báo Đấu thầu 17/05/2022; Tạp chí Công Thương 05/02/2022", "Sớm 7 ngày so với kế hoạch nước rút"),
        ("3.3", "Hoàn thành cả hai tổ máy, khánh thành", D("2023-04-27"), None, (D("2014-11-30"), None),
         (D("2022-12-31"), None), "CO, CL", "Bộ Công Thương 27/04/2023; Tạp chí Công Thương 05/02/2022",
         "Kế hoạch 2/2022: vận hành thương mại tổ máy 2 ngày 31/12/2022"),
    ],
}

TEXT1, TEXT2, TEXT3 = 188743731, 188743734, 188743737


def gio(ngay):
    return f"PT{int(ngay * 8)}H0M0S"


def xml_ngay(ngay, cuoi=False):
    return f"{ngay.isoformat()}T{'17:00:00' if cuoi else '08:00:00'}"


def doan(bd, kt):
    moc = kt is None
    kt = bd if moc else kt
    return moc, bd, kt, 0 if moc else (kt - bd).days + 1


def the_baseline(so, bl):
    if bl is None:
        return ""
    moc, bd, kt, n = doan(*bl)
    return (f"<Baseline><Number>{so}</Number><Start>{xml_ngay(bd)}</Start>"
            f"<Finish>{xml_ngay(kt, not moc)}</Finish><Duration>{gio(n)}</Duration></Baseline>")


def ghi_mspdi(du_an):
    ngay_lam = "".join(
        f"<WeekDay><DayType>{t}</DayType><DayWorking>1</DayWorking><WorkingTimes>"
        "<WorkingTime><FromTime>08:00:00</FromTime><ToTime>12:00:00</ToTime></WorkingTime>"
        "<WorkingTime><FromTime>13:00:00</FromTime><ToTime>17:00:00</ToTime></WorkingTime>"
        "</WorkingTimes></WeekDay>" for t in range(1, 8))
    thuoc_tinh = "".join(
        f"<ExtendedAttribute><FieldID>{fid}</FieldID><FieldName>{ten}</FieldName><Alias>{escape(alias)}</Alias>"
        "</ExtendedAttribute>"
        for fid, ten, alias in [(TEXT1, "Text1", "Nhóm rủi ro (Kassem)"), (TEXT2, "Text2", "Nguồn"),
                                (TEXT3, "Text3", "Ghi chú")])
    tasks = [f"<Task><UID>0</UID><ID>0</ID><Name>{escape(du_an['ten'])}</Name><OutlineLevel>0</OutlineLevel>"
             "<Summary>1</Summary></Task>"]
    bat_dau = None
    for uid, v in enumerate(du_an["viec"], 1):
        wbs, ten = v[0], v[1]
        cap = wbs.count(".") + 1
        if len(v) == 2:
            tasks.append(f"<Task><UID>{uid}</UID><ID>{uid}</ID><Name>{escape(ten)}</Name><WBS>{wbs}</WBS>"
                         f"<OutlineNumber>{wbs}</OutlineNumber><OutlineLevel>{cap}</OutlineLevel>"
                         "<Summary>1</Summary></Task>")
            continue
        _, _, bd, kt, bl0, bl1, nhom, nguon, ghi_chu = v
        moc, bd, kt, n = doan(bd, kt)
        bat_dau = min(bat_dau or bd, bd)
        thuoc = "".join(f"<ExtendedAttribute><FieldID>{fid}</FieldID><Value>{escape(gt)}</Value></ExtendedAttribute>"
                        for fid, gt in [(TEXT1, nhom), (TEXT2, nguon), (TEXT3, ghi_chu)] if gt)
        ghi = f"Nhóm rủi ro: {nhom or 'không'}. Nguồn: {nguon}." + (f" {ghi_chu}." if ghi_chu else "")
        tasks.append(
            f"<Task><UID>{uid}</UID><ID>{uid}</ID><Name>{escape(ten)}</Name><WBS>{wbs}</WBS>"
            f"<OutlineNumber>{wbs}</OutlineNumber><OutlineLevel>{cap}</OutlineLevel><Summary>0</Summary>"
            f"<Milestone>{int(moc)}</Milestone>"
            f"<Start>{xml_ngay(bd)}</Start><Finish>{xml_ngay(kt, not moc)}</Finish>"
            f"<Duration>{gio(n)}</Duration><DurationFormat>7</DurationFormat>"
            f"<ConstraintType>2</ConstraintType><ConstraintDate>{xml_ngay(bd)}</ConstraintDate>"
            f"<PercentComplete>100</PercentComplete>"
            f"<ActualStart>{xml_ngay(bd)}</ActualStart><ActualFinish>{xml_ngay(kt, not moc)}</ActualFinish>"
            f"<Notes>{escape(ghi)}</Notes>{thuoc}{the_baseline(0, bl0)}{the_baseline(1, bl1)}</Task>")
    xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<Project xmlns="http://schemas.microsoft.com/project">'
        f"<Title>{escape(du_an['ten'])}</Title>"
        "<ScheduleFromStart>1</ScheduleFromStart>"
        f"<StartDate>{xml_ngay(bat_dau)}</StartDate><CalendarUID>1</CalendarUID>"
        "<MinutesPerDay>480</MinutesPerDay><MinutesPerWeek>3360</MinutesPerWeek><DaysPerMonth>30</DaysPerMonth>"
        f"<ExtendedAttributes>{thuoc_tinh}</ExtendedAttributes>"
        "<Calendars><Calendar><UID>1</UID><Name>Lich 7 ngay</Name><IsBaseCalendar>1</IsBaseCalendar>"
        f"<WeekDays>{ngay_lam}</WeekDays></Calendar></Calendars>"
        f"<Tasks>{''.join(tasks)}</Tasks></Project>")
    (OUT / du_an["file"]).write_text(xml, encoding="utf-8")


def bang_chenh_lech(du_an):
    dong = []
    for v in du_an["viec"]:
        if len(v) == 2:
            continue
        wbs, ten, bd, kt, bl0, bl1, nhom, nguon, _ = v
        tt = kt or bd
        dong.append({"du_an": du_an["ten"], "wbs": wbs, "viec": ten, "thuc_te": tt,
                     "ke_hoach_goc": (bl0[1] or bl0[0]) if bl0 else None,
                     "ke_hoach_dieu_chinh": (bl1[1] or bl1[0]) if bl1 else None, "nhom_rui_ro": nhom})
    df = pd.DataFrame(dong)
    df["tre_so_voi_goc_ngay"] = [(a - b).days if b else None for a, b in zip(df.thuc_te, df.ke_hoach_goc)]
    df["tre_so_voi_dieu_chinh_ngay"] = [(a - b).days if b else None for a, b in zip(df.thuc_te, df.ke_hoach_dieu_chinh)]
    return df


def ve(du_an_list):
    fig, truc = plt.subplots(2, 1, figsize=(11, 8.2))
    for ax, du_an in zip(truc, du_an_list):
        viec = [v for v in du_an["viec"] if len(v) > 2]
        for k, (wbs, ten, bd, kt, bl0, bl1, *_ ) in enumerate(viec):
            y = len(viec) - k
            for bl, dy, mau, nhan in [(bl0, 0.25, "#9ecae1", "Kế hoạch gốc (baseline)"),
                                      (bl1, 0, "#fdd0a2", "Kế hoạch điều chỉnh (baseline 1)")]:
                if bl is None:
                    continue
                if bl[1] is None:
                    ax.plot(mdates.date2num(bl[0]), y + dy, marker="D", ms=6, color=mau, mec="#555", ls="none",
                            label=nhan)
                else:
                    ax.barh(y + dy, (bl[1] - bl[0]).days, left=mdates.date2num(bl[0]), height=0.22, color=mau,
                            edgecolor="#777", label=nhan)
            if kt is None:
                ax.plot(mdates.date2num(bd), y - 0.25, marker="D", ms=7, color="#c00000", ls="none", label="Thực tế")
            else:
                ax.barh(y - 0.25, (kt - bd).days, left=mdates.date2num(bd), height=0.22,
                        color="#9e9e9e" if "dừng" in ten else "#2e75b6", label="Thực tế")
        ax.set_yticks([len(viec) - k for k in range(len(viec))], [f"{v[0]}  {v[1]}" for v in viec], fontsize=8)
        ax.xaxis_date()
        ax.xaxis.set_major_locator(mdates.YearLocator())
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
        ax.grid(axis="x", color="#eee")
        ax.set_title(du_an["ten"], fontsize=11)
        tay, nhan = ax.get_legend_handles_labels()
        duy_nhat = dict(zip(nhan, tay))
        ax.legend(duy_nhat.values(), duy_nhat.keys(), fontsize=7.5, loc="lower left")
    fig.suptitle("Kế hoạch và thực tế các mốc chính của hai dự án (♦: mốc)", fontsize=12)
    fig.tight_layout()
    fig.savefig(FIG / "tien_do_vi_du.png", dpi=200)
    plt.close(fig)


def main():
    TAB.mkdir(parents=True, exist_ok=True)
    du_an_list = [NGHI_SON, THAI_BINH_2]
    for du_an in du_an_list:
        ghi_mspdi(du_an)
    bang = pd.concat([bang_chenh_lech(d) for d in du_an_list])
    bang.to_csv(TAB / "tien_do_vi_du.csv", index=False)
    ve(du_an_list)
    print(bang[bang.ke_hoach_goc.notna() | bang.ke_hoach_dieu_chinh.notna()]
          [["du_an", "wbs", "viec", "thuc_te", "ke_hoach_goc", "tre_so_voi_goc_ngay", "ke_hoach_dieu_chinh",
            "tre_so_voi_dieu_chinh_ngay"]].to_string(index=False))


if __name__ == "__main__":
    main()
