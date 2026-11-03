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


def viec(wbs, ten, bd=None, kt=None, bl=None, nhom="", nguon="", ghi_chu="", giai_doan="", don_vi="", sau=(),
         thuc_te=True, chi_phi=None):
    return dict(wbs=wbs, ten=ten, bd=bd, kt=kt, bl=bl or {}, nhom=nhom, nguon=nguon, ghi_chu=ghi_chu,
                giai_doan=giai_doan, don_vi=don_vi, sau=list(sau), thuc_te=thuc_te, chi_phi=chi_phi)


def nhom(wbs, ten):
    return dict(wbs=wbs, ten=ten, nhom_tong=True)


NGHI_SON = {
    "ten": "Liên hợp Lọc hóa dầu Nghi Sơn",
    "file": "nghi-son.xml",
    "tien_te": None,
    "baseline": {0: "Kế hoạch khi ký EPC (1/2013)", 1: "Kế hoạch PVN (2/2017)", 2: "Kế hoạch 2/2018",
                 3: "Kế hoạch 8/2018"},
    "viec": [
        nhom("1", "Chuẩn bị đầu tư"),
        viec("1.1", "Ký hợp đồng EPC với liên danh do JGC đứng đầu", D("2013-01-27"), nhom="TC",
             nguon="Plastemart 31/01/2013", giai_doan="Chuẩn bị", don_vi="NSRP; JGC, Chiyoda, GS E&C, SK E&C, Technip",
             ghi_chu="Kế hoạch lúc ký: hoàn thành cơ khí cuối 2016, vận hành thương mại giữa 2017"),
        viec("1.2", "Nhận giấy chứng nhận quyền sử dụng đất và giấy phép xây dựng", D("2013-07-22"), sau=["1.1"],
             nguon="Việt Nam News/Bizhub 23/07/2013", giai_doan="Chuẩn bị", don_vi="NSRP; UBND tỉnh Thanh Hóa"),
        nhom("2", "Thiết kế, mua sắm, xây dựng (EPC)"),
        viec("2.1", "Thi công xây dựng và lắp đặt", D("2013-07-01"), D("2017-04-30"),
             bl={0: (D("2013-07-01"), D("2016-12-31"))}, nhom="CO", sau=["1.1"],
             nguon="Tạp chí Công Thương 01/05/2018; Plastemart 31/01/2013", giai_doan="Xây dựng",
             don_vi="Liên danh JGC", ghi_chu="Nguồn chỉ ghi khởi công tháng 7/2013, lấy ngày đầu tháng"),
        viec("2.2", "Hoàn thành cơ khí", D("2017-04-30"), bl={0: (D("2016-12-31"), None), 1: (D("2017-03-31"), None)},
             nhom="CO", sau=["2.1"], nguon="Offshore Technology 24/07/2017; Báo Đấu thầu 22/02/2017",
             giai_doan="Xây dựng", don_vi="Liên danh JGC"),
        nhom("3", "Chạy thử và nghiệm thu"),
        viec("3.1", "Chạy thử các phân xưởng, sửa lỗi mối hàn", D("2017-05-01"), D("2018-02-27"),
             bl={1: (D("2017-04-01"), D("2017-09-30"))}, nhom="CO, MR", sau=["2.2"],
             nguon="VietnamFinance 22/01/2018; MEED 09/08/2018", giai_doan="Chạy thử", don_vi="Liên danh JGC; NSRP",
             ghi_chu="Đến 1/2018 tổng thể đạt 96,6% nhưng chạy thử chỉ 39%, chậm 54%; ngày kết thúc suy ra từ mốc chạy thử chính thức"),
        viec("3.2", "Idemitsu hoàn tất chuyển giao công nghệ", D("2018-02-24"), sau=["1.1"], nhom="",
             nguon="VietnamFinance 26/02/2018", giai_doan="Chạy thử", don_vi="Idemitsu Kosan"),
        viec("3.3", "Chạy thử chính thức toàn nhà máy", D("2018-02-28"), D("2018-04-30"),
             bl={2: (D("2018-02-28"), D("2018-05-02"))}, nhom="CO, MR", sau=["3.1", "3.2"],
             nguon="VietnamFinance 26/02/2018; Tạp chí Công Thương 01/05/2018", giai_doan="Chạy thử",
             don_vi="NSRP; Liên danh JGC", ghi_chu="Ngày bắt đầu là ngày dự kiến trong nguồn"),
        viec("3.4", "Xuất lô sản phẩm thương mại đầu tiên (xăng RON 92)", D("2018-05-01"),
             bl={1: (D("2017-09-30"), None), 2: (D("2018-05-02"), None)}, sau=["3.3"],
             nguon="Tạp chí Công Thương 01/05/2018; VietnamFinance 26/02/2018", giai_doan="Chạy thử", don_vi="NSRP"),
        viec("3.5", "Sản xuất thử 10 loại sản phẩm theo thiết kế", D("2018-05-01"), D("2018-06-30"), sau=["3.4"],
             nguon="Bộ Công Thương 24/12/2018", giai_doan="Chạy thử", don_vi="NSRP",
             ghi_chu="LPG, xăng A92, A95, diesel, dầu hỏa..."),
        viec("3.6", "Vận hành thử nâng công suất, khắc phục lỗi thi công", D("2018-07-01"), D("2018-11-13"),
             bl={3: (D("2018-09-01"), D("2018-11-15"))}, nhom="CO", sau=["3.5"], nguon="MEED 09/08/2018",
             giai_doan="Chạy thử", don_vi="NSRP; Liên danh JGC",
             ghi_chu="MEED: chậm khoảng 16 tháng do lỗi hàn và lỗi thi công; kế hoạch 8/2018 là sản xuất thử tháng 9; ngày bắt đầu suy ra từ mốc trước"),
        nhom("4", "Vận hành thương mại"),
        viec("4.1", "Vận hành thương mại (COD)", D("2018-11-14"),
             bl={0: (D("2017-06-30"), None), 1: (D("2017-12-31"), None), 3: (D("2018-11-15"), None)},
             nhom="CO, MR", sau=["3.6"], nguon="VOV 26/01/2022; Plastemart 31/01/2013; Báo Đấu thầu 22/02/2017; MEED 09/08/2018",
             giai_doan="Vận hành", don_vi="NSRP",
             ghi_chu="Hội đồng nghiệm thu Nhà nước chấp thuận kết quả nghiệm thu; kế hoạch giữa 2017 lấy 30/6/2017"),
        viec("4.2", "Lễ vận hành thương mại", D("2018-12-23"), sau=["4.1"], nguon="Bộ Công Thương 24/12/2018",
             giai_doan="Vận hành", don_vi="NSRP; Chính phủ", ghi_chu="Đến 12/2018 đã chế biến khoảng 5 triệu tấn dầu thô"),
        nhom("5", "Sự kiện rủi ro đáng chú ý"),
        viec("5.1", "Báo cáo: chạy thử chậm 54% so với kế hoạch", D("2018-01-22"), nhom="CO, MR",
             nguon="VietnamFinance 22/01/2018", giai_doan="Chạy thử", don_vi="PVN",
             ghi_chu="PVN chỉ đạt 92% kế hoạch sản xuất xăng dầu năm vì nhà máy chậm vận hành"),
        viec("5.2", "Kiểm toán Nhà nước chuyển hồ sơ sai phạm tại Ban QLDA sang công an", D("2018-11-28"),
             nhom="MR, CL", nguon="VnEconomy 28/11/2018", giai_doan="Vận hành", don_vi="Kiểm toán Nhà nước; PVN",
             ghi_chu="Khoảng 22,1 tỷ đồng tiền lãi tiền gửi để ngoài sổ sách"),
        viec("5.3", "Thiếu tiền mặt, giảm 20% công suất; bàn tái cơ cấu", D("2022-01-01"),
             nhom="EC, TC, CL, FM", nguon="Việt Nam News 14/02/2022", giai_doan="Vận hành", don_vi="NSRP; PVN",
             ghi_chu="Nguồn ghi từ tháng 1/2022; lỗ lũy kế hơn 61.000 tỷ đồng sau khoảng 3 năm; hợp đồng bao tiêu 15 năm"),
    ],
}

THAI_BINH_2 = {
    "ten": "Nhà máy Nhiệt điện Thái Bình 2",
    "file": "thai-binh-2.xml",
    "tien_te": "tỷ đ",
    "baseline": {0: "Kế hoạch đấu thầu (2/2011, gói EPC 45 tháng)", 1: "Kế hoạch nước rút của PVN (2/2022)"},
    "viec": [
        nhom("1", "Chuẩn bị đầu tư"),
        viec("1.1", "Phê duyệt dự án, tổng mức đầu tư 31.505,4 tỷ đồng", D("2010-07-01"), nhom="FD",
             nguon="Báo Đấu thầu 07/08/2020", giai_doan="Chuẩn bị", don_vi="PVN", ghi_chu="Nguồn chỉ ghi tháng 7/2010"),
        viec("1.2", "Phê duyệt kế hoạch đấu thầu, gói EPC 45 tháng", D("2011-02-21"), nhom="TC", sau=["1.1"],
             nguon="Báo Đấu thầu 07/08/2020", giai_doan="Chuẩn bị", don_vi="Hội đồng thành viên PVN",
             ghi_chu="Thanh tra: 45 tháng vượt mức 18 tháng cho phép với gói chỉ định thầu"),
        viec("1.3", "Lễ khởi công", D("2011-03-01"), sau=["1.2"], nguon="DTiNews 01/03/2011", giai_doan="Chuẩn bị",
             don_vi="PVN"),
        viec("1.4", "Chỉ định PVC làm tổng thầu EPC", D("2011-10-06"), nhom="TC, CO, CL", sau=["1.2"],
             nguon="Báo Đấu thầu 07/08/2020", giai_doan="Chuẩn bị", don_vi="Tổng giám đốc PVN",
             ghi_chu="PVC chưa làm tổng thầu EPC dự án lớn tương tự; chỉ định khi chưa đủ điều kiện"),
        nhom("2", "Thi công EPC"),
        viec("2.1", "Toàn bộ dự án: tổng mức đầu tư (kế hoạch và sau điều chỉnh)", D("2011-03-01"), D("2023-04-27"),
             bl={0: (D("2011-03-01"), D("2014-11-30"))}, nhom="FD, CL", sau=["1.3"],
             nguon="Báo Đấu thầu 07/08/2020; Bộ Công Thương 09/05/2022", giai_doan="Toàn dự án", don_vi="PVN; PVC",
             chi_phi=(31505.4, 41799.1),
             ghi_chu="Baseline Cost = TMĐT ban đầu 31.505,4 tỷ; Cost = TMĐT sau 2 lần điều chỉnh (2011, 2016) 41.799,1 tỷ; "
                     "đến 5/2022 đã giải ngân 35.491 tỷ (84,91%)"),
        viec("2.2", "Thi công giai đoạn đầu", D("2011-03-01"), D("2018-07-31"), bl={0: (D("2011-03-01"), D("2014-11-30"))},
             nhom="CO, CL", sau=["1.3"], nguon="Báo Đấu thầu 07/08/2020", giai_doan="Xây dựng", don_vi="PVC",
             ghi_chu="PVC không thực hiện đúng cam kết, là một trong những nguyên nhân chậm tiến độ"),
        viec("2.3", "Phát sinh lãi vay 81,867 triệu USD", D("2016-01-01"), D("2019-12-31"), nhom="EC",
             nguon="Báo Đấu thầu 07/08/2020", giai_doan="Xây dựng", don_vi="PVN", ghi_chu="Nguồn ghi giai đoạn 2016–2019"),
        nhom("3", "Đình trệ và gỡ vướng"),
        viec("3.1", "Gần như dừng thi công, dự án đình trệ", D("2018-08-01"), D("2020-12-31"), nhom="CL, CO, TC",
             sau=["2.2"], nguon="Bộ Công Thương 09/05/2022; The Investor 08/05/2022", giai_doan="Xây dựng",
             don_vi="PVN; PVC", ghi_chu="Nguồn: dừng từ 8/2018, đình trệ trong giai đoạn 2018–2021, chủ yếu do các sai phạm đã bị phát hiện (The Investor); ngày kết thúc là ước lượng"),
        viec("3.2", "Công bố kết luận thanh tra về sai phạm đấu thầu", D("2020-08-07"), nhom="TC, PO",
             nguon="Báo Đấu thầu 07/08/2020", giai_doan="Xây dựng", don_vi="Thanh tra Chính phủ",
             ghi_chu="Trách nhiệm thuộc PVN, PVC, Bộ Công Thương; chuyển Ủy ban Kiểm tra Trung ương"),
        viec("3.3", "Thi công trở lại và hoàn thiện", D("2021-01-01"), D("2022-02-22"), sau=["3.1"],
             nguon="The Investor 08/05/2022; Bộ Công Thương 23/02/2022", giai_doan="Xây dựng", don_vi="PVN; PVC",
             ghi_chu="Ngày bắt đầu là ước lượng; 2/2022 tiến độ tổng thể 88,75%"),
        nhom("4", "Chạy thử và phát điện"),
        viec("4.1", "Đốt dầu lần đầu tổ máy 1", D("2022-02-23"), bl={1: (D("2022-02-23"), None)}, sau=["3.3"],
             nguon="Bộ Công Thương 23/02/2022; Tạp chí Công Thương 05/02/2022", giai_doan="Chạy thử", don_vi="PVN; PVC"),
        viec("4.2", "Hòa lưới tổ máy 1 (đốt dầu)", D("2022-05-12"), bl={1: (D("2022-05-19"), None)}, sau=["4.1"],
             nguon="Báo Đấu thầu 17/05/2022; Tạp chí Công Thương 05/02/2022", giai_doan="Chạy thử", don_vi="PVN; PVC",
             ghi_chu="Sớm 7 ngày so với kế hoạch; 5/2022 tiến độ tổng thể trên 93%"),
        viec("4.3", "Họp Chính phủ thúc đẩy dự án", D("2022-05-08"), nguon="Bộ Công Thương 09/05/2022",
             giai_doan="Chạy thử", don_vi="Chính phủ; PVN", nhom="PO"),
        viec("4.4", "Kế hoạch: đốt than lần đầu tổ máy 1", D("2022-06-16"), bl={1: (D("2022-06-16"), None)}, sau=["4.2"],
             thuc_te=False, nguon="Tạp chí Công Thương 05/02/2022", giai_doan="Chạy thử", don_vi="PVN; PVC",
             ghi_chu="Mốc kế hoạch; nguồn không công bố ngày thực tế"),
        viec("4.5", "Kế hoạch: đốt dầu lần đầu tổ máy 2", D("2022-04-22"), bl={1: (D("2022-04-22"), None)}, sau=["4.1"],
             thuc_te=False, nguon="Tạp chí Công Thương 05/02/2022", giai_doan="Chạy thử", don_vi="PVN; PVC",
             ghi_chu="Mốc kế hoạch; nguồn không công bố ngày thực tế"),
        viec("4.6", "Kế hoạch: hòa lưới tổ máy 2", D("2022-07-20"), bl={1: (D("2022-07-20"), None)}, sau=["4.5"],
             thuc_te=False, nguon="Tạp chí Công Thương 05/02/2022", giai_doan="Chạy thử", don_vi="PVN; PVC",
             ghi_chu="Mốc kế hoạch; nguồn không công bố ngày thực tế"),
        nhom("5", "Hoàn thành và bàn giao"),
        viec("5.1", "Khánh thành (kế hoạch: vận hành thương mại tổ máy 2)", D("2023-04-27"),
             bl={0: (D("2014-11-30"), None), 1: (D("2022-12-31"), None)}, nhom="CO, CL", sau=["4.2"],
             nguon="Bộ Công Thương 27/04/2023; Tạp chí Công Thương 05/02/2022", giai_doan="Vận hành", don_vi="PVN",
             ghi_chu="Baseline: ước tính khởi công 3/2011 + 45 tháng. Baseline1: kế hoạch 2/2022 vận hành thương mại tổ máy 2 ngày 31/12/2022. Ngày thực tế là ngày khánh thành; nguồn không công bố ngày vận hành thương mại, 8/2023 vẫn là mục tiêu"),
        viec("5.2", "Chuyển giao vận hành cho PVPGB", D("2023-07-01"), sau=["5.1"], nguon="Thanh tra 04/08/2023",
             giai_doan="Vận hành", don_vi="PVN; PVPGB",
             ghi_chu="Ký biên bản bàn giao có điều kiện hai tổ máy; mục tiêu vận hành thương mại tháng 8/2023"),
    ],
}

TRUONG = [(188743731, "Text1", "Nhóm rủi ro (Kassem, báo cáo xếp)", "nhom"), (188743734, "Text2", "Nguồn", "nguon"),
          (188743737, "Text3", "Ghi chú", "ghi_chu"), (188743740, "Text4", "Giai đoạn", "giai_doan"),
          (188743743, "Text5", "Đơn vị thực hiện", "don_vi")]


def gio(ngay):
    return f"PT{int(ngay * 8)}H0M0S"


def xml_ngay(ngay, cuoi=False):
    return f"{ngay.isoformat()}T{'17:00:00' if cuoi else '08:00:00'}"


def doan(bd, kt):
    moc = kt is None
    kt = bd if moc else kt
    return moc, bd, kt, 0 if moc else (kt - bd).days + 1


def the_baseline(so, bl, chi_phi=None):
    moc, bd, kt, n = doan(*bl)
    phi = f"<Cost>{chi_phi * 100:.0f}</Cost>" if chi_phi is not None else ""
    return (f"<Baseline><Number>{so}</Number><Start>{xml_ngay(bd)}</Start>"
            f"<Finish>{xml_ngay(kt, not moc)}</Finish><Duration>{gio(n)}</Duration>{phi}</Baseline>")


def ghi_mspdi(du_an):
    ngay_lam = "".join(
        f"<WeekDay><DayType>{t}</DayType><DayWorking>1</DayWorking><WorkingTimes>"
        "<WorkingTime><FromTime>08:00:00</FromTime><ToTime>12:00:00</ToTime></WorkingTime>"
        "<WorkingTime><FromTime>13:00:00</FromTime><ToTime>17:00:00</ToTime></WorkingTime>"
        "</WorkingTimes></WeekDay>" for t in range(1, 8))
    thuoc_tinh = "".join(f"<ExtendedAttribute><FieldID>{fid}</FieldID><FieldName>{ten}</FieldName>"
                         f"<Alias>{escape(alias)}</Alias></ExtendedAttribute>" for fid, ten, alias, _ in TRUONG)
    uid_cua = {v["wbs"]: k for k, v in enumerate(du_an["viec"], 1)}
    tasks = [f"<Task><UID>0</UID><ID>0</ID><Name>{escape(du_an['ten'])}</Name><OutlineLevel>0</OutlineLevel>"
             "<Summary>1</Summary></Task>"]
    bat_dau = min(v["bd"] for v in du_an["viec"] if not v.get("nhom_tong"))
    for uid, v in enumerate(du_an["viec"], 1):
        cap = v["wbs"].count(".") + 1
        dau = (f"<Task><UID>{uid}</UID><ID>{uid}</ID><Name>{escape(v['ten'])}</Name><WBS>{v['wbs']}</WBS>"
               f"<OutlineNumber>{v['wbs']}</OutlineNumber><OutlineLevel>{cap}</OutlineLevel>")
        if v.get("nhom_tong"):
            tasks.append(dau + "<Summary>1</Summary></Task>")
            continue
        moc, bd, kt, n = doan(v["bd"], v["kt"])
        thuc = (f"<PercentComplete>100</PercentComplete><ActualStart>{xml_ngay(bd)}</ActualStart>"
                f"<ActualFinish>{xml_ngay(kt, not moc)}</ActualFinish>") if v["thuc_te"] else "<PercentComplete>0</PercentComplete>"
        phi = f"<FixedCost>{v['chi_phi'][1] * 100:.0f}</FixedCost>" if v["chi_phi"] else ""
        lien_ket = "".join(f"<PredecessorLink><PredecessorUID>{uid_cua[w]}</PredecessorUID><Type>1</Type>"
                           f"<CrossProject>0</CrossProject><LinkLag>0</LinkLag><LagFormat>7</LagFormat></PredecessorLink>"
                           for w in v["sau"])
        ghi = "; ".join(f"{alias}: {v[k]}" for _, _, alias, k in TRUONG if v[k])
        thuoc = "".join(f"<ExtendedAttribute><FieldID>{fid}</FieldID><Value>{escape(v[k])}</Value></ExtendedAttribute>"
                        for fid, _, _, k in TRUONG if v[k])
        bls = "".join(the_baseline(so, bl, v["chi_phi"][0] if (v["chi_phi"] and so == 0) else None)
                      for so, bl in sorted(v["bl"].items()))
        tasks.append(
            dau + f"<Summary>0</Summary><Milestone>{int(moc)}</Milestone>"
            f"<Start>{xml_ngay(bd)}</Start><Finish>{xml_ngay(kt, not moc)}</Finish>"
            f"<Duration>{gio(n)}</Duration><DurationFormat>7</DurationFormat>{phi}"
            f"<ConstraintType>2</ConstraintType><ConstraintDate>{xml_ngay(bd)}</ConstraintDate>{thuc}"
            f"<Notes>{escape(ghi)}</Notes>{lien_ket}{thuoc}{bls}</Task>")
    tien_te = (f"<CurrencySymbol>{escape(du_an['tien_te'])}</CurrencySymbol><CurrencySymbolPosition>3</CurrencySymbolPosition>"
               "<CurrencyDigits>1</CurrencyDigits>") if du_an["tien_te"] else ""
    xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<Project xmlns="http://schemas.microsoft.com/project">'
        f"<Title>{escape(du_an['ten'])}</Title>"
        "<ScheduleFromStart>1</ScheduleFromStart>"
        f"<StartDate>{xml_ngay(bat_dau)}</StartDate>{tien_te}<CalendarUID>1</CalendarUID>"
        "<MinutesPerDay>480</MinutesPerDay><MinutesPerWeek>3360</MinutesPerWeek><DaysPerMonth>30</DaysPerMonth>"
        f"<ExtendedAttributes>{thuoc_tinh}</ExtendedAttributes>"
        "<Calendars><Calendar><UID>1</UID><Name>Standard</Name><IsBaseCalendar>1</IsBaseCalendar>"
        f"<WeekDays>{ngay_lam}</WeekDays></Calendar></Calendars>"
        f"<Tasks>{''.join(tasks)}</Tasks></Project>")
    (OUT / du_an["file"]).write_text(xml, encoding="utf-8")


def bang_chenh_lech(du_an):
    dong = []
    for v in du_an["viec"]:
        if v.get("nhom_tong") or not v["bl"] or not v["thuc_te"]:
            continue
        tt = v["kt"] or v["bd"]
        d = {"du_an": du_an["ten"], "wbs": v["wbs"], "viec": v["ten"], "thuc_te": tt, "nhom_rui_ro": v["nhom"]}
        for so, bl in v["bl"].items():
            kh = bl[1] or bl[0]
            d[f"baseline{so}"] = kh
            d[f"tre_so_voi_baseline{so}_ngay"] = (tt - kh).days
        dong.append(d)
    return pd.DataFrame(dong)


MAU_BL = {0: "#9ecae1", 1: "#fdd0a2", 2: "#c7e9c0", 3: "#dadaeb"}


def ve(du_an_list):
    cao = [len([v for v in d["viec"] if not v.get("nhom_tong")]) for d in du_an_list]
    fig, truc = plt.subplots(2, 1, figsize=(11.5, 0.42 * sum(cao) + 2.4), gridspec_kw={"height_ratios": cao})
    for ax, du_an in zip(truc, du_an_list):
        ds = [v for v in du_an["viec"] if not v.get("nhom_tong")]
        for k, v in enumerate(ds):
            y = len(ds) - k
            so_bl = sorted(v["bl"])
            for j, so in enumerate(so_bl):
                b0, b1 = v["bl"][so]
                dy = 0.3 - 0.16 * j
                nhan = f"Baseline{'' if so == 0 else so}: {du_an['baseline'][so]}"
                if b1 is None:
                    ax.plot(mdates.date2num(b0), y + dy, marker="D", ms=5.5, color=MAU_BL[so], mec="#555", ls="none",
                            label=nhan)
                else:
                    ax.barh(y + dy, (b1 - b0).days, left=mdates.date2num(b0), height=0.14, color=MAU_BL[so],
                            edgecolor="#777", label=nhan)
            if not v["thuc_te"]:
                continue
            mau = "#9e9e9e" if "dừng" in v["ten"] else ("#c55a11" if v["wbs"].startswith("5") and du_an is NGHI_SON else "#2e75b6")
            if v["kt"] is None:
                ax.plot(mdates.date2num(v["bd"]), y - 0.2, marker="D", ms=7, color="#c00000", ls="none", label="Thực tế (mốc)")
            else:
                ax.barh(y - 0.2, (v["kt"] - v["bd"]).days, left=mdates.date2num(v["bd"]), height=0.22, color=mau,
                        label="Thực tế")
        ax.set_yticks([len(ds) - k for k in range(len(ds))],
                      [f"{v['wbs']}  {v['ten']}" for v in ds], fontsize=7.5)
        ax.xaxis_date()
        ax.xaxis.set_major_locator(mdates.YearLocator())
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
        ax.grid(axis="x", color="#eee")
        ax.set_title(du_an["ten"], fontsize=11)
        tay, nhan = ax.get_legend_handles_labels()
        duy_nhat = dict(zip(nhan, tay))
        ax.legend(duy_nhat.values(), duy_nhat.keys(), fontsize=7, loc="lower left")
    fig.suptitle("Các baseline và thực tế của hai dự án (♦: mốc)", fontsize=12)
    fig.tight_layout(rect=(0, 0, 1, 0.98))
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
    print(bang.to_string(index=False))


if __name__ == "__main__":
    main()
