"""WBS, lịch kế hoạch/thực tế, độ trễ các mốc, Gantt và file MS Project XML (MSPDI) cho HealthCare.gov.

Ngày thực tế lấy từ OIG OEI-06-14-00350 (Phụ lục B tr. 68-69 và thân bài). Ngày kế hoạch:
  - Baseline  (BL0): kế hoạch ban đầu, ra mắt 1/7/2013 (OIG EN 67, tr. 80).
  - Baseline1 (BL1): kế hoạch sau khi dời ngày ra mắt sang 1/10/2013 (giữa 2012).
Ngày kế hoạch nào nguồn không ghi thì là GIẢ ĐỊNH (cột loai_bl = "giả định", mã G1..G4 trong gia_dinh.csv).
Chạy: python src/tien_do.py
"""
from xml.sax.saxutils import escape

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

from chung import BANG, D, HINH, MAU, OIG, QLDA, luu_bang, luu_hinh


def viec(wbs, ten, bd, kt=None, bl=None, sau=(), nguon="", ghi_chu="", don_vi="", loai_bl="", thuc_te=True):
    return dict(wbs=wbs, ten=ten, bd=bd, kt=kt, bl=bl or {}, sau=list(sau), nguon=nguon, ghi_chu=ghi_chu,
                don_vi=don_vi, loai_bl=loai_bl, thuc_te=thuc_te)


def nhom(wbs, ten):
    return dict(wbs=wbs, ten=ten, nhom_tong=True)


VIEC = [
    nhom("1", "Khởi động và chuẩn bị"),
    viec("1.1", "Luật ACA được ký", D("2010-03-23"), nguon="OIG tr. 1, 68", don_vi="Quốc hội; Tổng thống"),
    viec("1.2", "HHS lập OCIIO", D("2010-04-19"), sau=["1.1"], nguon="OIG tr. 5, 68", don_vi="HHS"),
    viec("1.3", "Xây website Plan Finder (3 tháng, khoảng 17 triệu USD)", D("2010-04-01"), D("2010-07-01"),
         sau=["1.1"], nguon="OIG tr. 4, 68", don_vi="OCIIO",
         ghi_chu="Ngày bắt đầu suy ra từ 'làm trong 3 tháng'"),
    viec("1.4", "Chuyển dự án từ OCIIO sang CMS", D("2011-01-26"), sau=["1.2"], nguon="OIG tr. 7, 68",
         don_vi="HHS; CMS"),
    nhom("2", "Mua sắm và hợp đồng"),
    viec("2.1", "Ký hợp đồng FFM (CGI Federal) và Hub (QSSI) qua IDIQ", D("2011-09-30"), sau=["1.4"],
         nguon="OIG tr. 13, 68", don_vi="OAGM; CGI Federal; QSSI"),
    viec("2.2", "Chỉ định MarkLogic bằng Technical Direction Letter", D("2012-01-03"), sau=["2.1"],
         nguon="OIG tr. 16-17, 68", don_vi="CMS; CGI Federal"),
    viec("2.3", "Ký hợp đồng EIDM (QSSI)", D("2012-06-18"), sau=["2.1"], nguon="OIG tr. 68", don_vi="OAGM; QSSI"),
    viec("2.4", "Terremark nhận năng lực tính toán và hạ tầng", D("2012-11-01"), sau=["2.1"], nguon="OIG tr. 67",
         don_vi="Terremark"),
    nhom("3", "Yêu cầu nghiệp vụ và chính sách"),
    viec("3.1", "Xác định và chốt yêu cầu nghiệp vụ, chính sách", D("2011-10-01"), D("2013-06-30"),
         bl={1: (D("2011-10-01"), D("2012-12-31"))}, sau=["2.1"], loai_bl="giả định G1",
         nguon="OIG tr. 15, 19, 21", don_vi="CCIIO; Nhà Trắng",
         ghi_chu="Thực tế: chính sách quyền lợi gói chốt 2/2013, đơn Medicaid hợp nhất 6/2013; CGI báo chậm yêu cầu hằng tuần từ 2/2012"),
    viec("3.2", "Các bang chốt mô hình sàn (CMS biết 34/36 bang dùng sàn liên bang)", D("2013-01-01"),
         bl={1: (D("2012-12-14"), None)}, sau=["2.1"], loai_bl="nguồn", nguon="OIG tr. 21, 68",
         don_vi="Các bang; CCIIO", ghi_chu="Hạn nộp kế hoạch sàn bang 14/12/2012"),
    viec("3.3", "Chốt đơn đăng ký và gửi các bang", D("2013-04-30"), sau=["3.2"], nguon="OIG tr. 68",
         don_vi="CMS; CMCS"),
    nhom("4", "Xây dựng hệ thống"),
    viec("4.1", "Xây EIDM (tạo tài khoản, xác minh danh tính) đến ATO", D("2012-06-18"), D("2013-03-22"),
         sau=["2.3"], nguon="OIG tr. 29, 68", don_vi="QSSI"),
    viec("4.2", "Xây Data Services Hub đến ATO", D("2011-10-01"), D("2013-09-06"), sau=["2.1"],
         nguon="OIG tr. 29, 68", don_vi="QSSI"),
    viec("4.3", "Xây FFM (3 phân hệ) và giao diện website", D("2011-10-01"), D("2013-09-30"),
         bl={1: (D("2011-10-01"), D("2013-06-30"))}, sau=["2.1"], loai_bl="giả định G2",
         nguon="OIG tr. 13, 22-23, 27", don_vi="CGI Federal",
         ghi_chu="Đến ngày ra mắt FFM vẫn chưa xong: cắt một phần Eligibility & Enrollment, có lỗi code"),
    viec("4.4", "Account Lite (tạo tài khoản sớm)", D("2013-05-01"), D("2013-07-30"),
         bl={1: (D("2013-05-01"), D("2013-07-01"))}, sau=["3.3"], loai_bl="nguồn", nguon="OIG tr. 24, 68",
         don_vi="CGI Federal", ghi_chu="Ra mắt thất bại 30/7/2013; OIS tìm thấy 105 lỗi"),
    viec("4.5", "Hạ tầng và năng lực tải (gồm đợt tăng gấp đôi 26-29/9)", D("2012-11-01"), D("2013-09-29"),
         sau=["2.4"], nguon="OIG tr. 29, 67", don_vi="Terremark"),
    nhom("5", "Kiểm thử và bảo mật"),
    viec("5.1", "Kiểm thử end-to-end trước ra mắt", D("2013-07-01"), D("2013-09-20"),
         bl={1: (D("2013-07-01"), D("2013-09-20"))}, sau=["4.3", "4.2", "4.1"], loai_bl="giả định G3",
         nguon="OIG tr. 27", don_vi="CMS; các nhà thầu", thuc_te=False,
         ghi_chu="Không hoàn tất: 'CMS was never able to complete full end-to-end testing'"),
    viec("5.2", "Kiểm thử hiệu năng hạn chế tại CGI", D("2013-09-26"), sau=["4.5"], nguon="OIG tr. 29",
         don_vi="OIS; CGI Federal", ghi_chu="Số người dùng đồng thời thấp hơn nhiều so với kế hoạch"),
    viec("5.3", "ATO tạm 6 tháng cho FFM", D("2013-09-27"), sau=["4.3"], nguon="OIG tr. 29, 68",
         don_vi="CMS Administrator", ghi_chu="CISO nêu FFM chưa đạt yêu cầu bảo mật ngày 24/9/2013"),
    viec("5.4", "ATO đầy đủ cho FFM", D("2014-03-12"), bl={1: (D("2013-09-27"), None)}, sau=["5.3"],
         loai_bl="giả định G4", nguon="OIG tr. 29, 69", don_vi="CIO CMS",
         ghi_chu="Kế hoạch giả định: ATO đầy đủ trước ra mắt, như EIDM và Hub"),
    nhom("6", "Ra mắt và kỳ đăng ký 1"),
    viec("6.1", "Ra mắt HealthCare.gov", D("2013-10-01"),
         bl={0: (D("2013-07-01"), None), 1: (D("2013-10-01"), None)}, sau=["5.3", "4.5", "4.2"], loai_bl="nguồn",
         nguon="OIG tr. 32, 80 (EN 67)", don_vi="CMS",
         ghi_chu="250.000 người dùng đồng thời, gấp 5 lần dự kiến; sập trong 2 giờ; 6 người chọn được gói ngày đầu"),
    viec("6.2", "Website hoạt động ổn định (trên 90% thời gian, trên 35.000 người dùng đồng thời)",
         D("2013-12-01"), bl={1: (D("2013-10-01"), None)}, sau=["7.1"], loai_bl="suy ra",
         nguon="OIG tr. 37, 39, 68", don_vi="CMS; đội tech surge",
         ghi_chu="Mốc 'cuối tháng 11' do đội ad hoc cam kết với Nhà Trắng"),
    viec("6.3", "Website tiếng Tây Ban Nha CuidadoDeSalud.gov", D("2013-12-02"),
         bl={1: (D("2013-10-01"), None)}, sau=["6.1"], loai_bl="nguồn", nguon="OIG tr. 26", don_vi="CMS; OC",
         ghi_chu="Hoãn ở cuộc họp 20-23/8/2013; nguồn ghi 'đầu 12/2013'"),
    viec("6.4", "Hạn đăng ký để có bảo hiểm từ 1/1/2014", D("2013-12-24"), bl={1: (D("2013-12-15"), None)},
         sau=["6.2"], loai_bl="nguồn", nguon="OIG tr. 40", don_vi="CMS"),
    viec("6.5", "Kỳ đăng ký 1 (do quy định ấn định)", D("2013-10-01"), D("2014-03-31"),
         bl={1: (D("2013-10-01"), D("2014-03-31"))}, sau=["6.1"], loai_bl="nguồn", nguon="OIG tr. 1, 42",
         don_vi="CMS"),
    viec("6.6", "Website SHOP cho doanh nghiệp nhỏ", D("2014-11-15"), bl={1: (D("2013-10-01"), None)},
         sau=["6.1"], loai_bl="nguồn", nguon="OIG tr. 26-27, 39", don_vi="CMS",
         ghi_chu="Hoãn sang 11/2013 (công bố 26/9/2013) rồi sang kỳ 2 (công bố 27/11/2013); lấy ngày mở kỳ 2"),
    nhom("7", "Khắc phục sự cố"),
    viec("7.1", "Tech surge: đội công nghệ ad hoc sửa website", D("2013-10-22"), D("2013-12-01"), sau=["6.1"],
         nguon="OIG tr. 34-39, 81", don_vi="CTO Mỹ; QSSI; nhóm ad hoc"),
    viec("7.2", "Thuê QSSI làm đơn vị tích hợp hệ thống", D("2013-10-24"), sau=["6.1"], nguon="OIG tr. 36, 68",
         don_vi="OAGM; QSSI"),
    viec("7.3", "Chuyển giao FFM từ CGI sang Accenture", D("2014-01-11"), D("2014-03-31"), sau=["7.2"],
         nguon="OIG tr. 42, 69", don_vi="Accenture; CGI Federal"),
    nhom("8", "Chuẩn bị và vận hành kỳ đăng ký 2"),
    viec("8.1", "Họp ưu tiên hóa phạm vi kỳ 2", D("2014-04-08"), D("2014-04-10"), sau=["6.5"],
         nguon="OIG tr. 46, 69", don_vi="CMS"),
    viec("8.2", "Soft launch App 2.0 (đơn từ 72 xuống 16 trang)", D("2014-09-07"), sau=["8.1"],
         nguon="OIG tr. 63, 69", don_vi="CMS; nhà thầu"),
    viec("8.3", "Ra mắt IMAS", D("2014-09-27"), sau=["8.1"], nguon="OIG tr. 69", don_vi="CMS; nhà thầu"),
    viec("8.4", "Pens Down và kiểm thử end-to-end FFM", D("2014-10-07"), D("2014-11-14"), sau=["8.2", "8.3"],
         nguon="OIG tr. 47, 69", don_vi="CMS; QSSI; Accenture"),
    viec("8.5", "Kỳ đăng ký 2 (không sập)", D("2014-11-15"), D("2015-02-15"), sau=["8.4"],
         nguon="OIG tr. 51-52, 69", don_vi="CMS"),
]

TRUONG = [(188743731, "Text1", "Nguồn", "nguon"), (188743734, "Text2", "Ghi chú", "ghi_chu"),
          (188743737, "Text3", "Đơn vị thực hiện", "don_vi"), (188743740, "Text4", "Loại số liệu kế hoạch", "loai_bl")]


def gio(ngay):
    return f"PT{int(ngay * 8)}H0M0S"


def xml_ngay(ngay, cuoi=False):
    return f"{ngay.isoformat()}T{'17:00:00' if cuoi else '08:00:00'}"


def doan(bd, kt):
    moc = kt is None
    kt = bd if moc else kt
    return moc, bd, kt, 0 if moc else (kt - bd).days + 1


def the_baseline(so, bl):
    moc, bd, kt, n = doan(*bl)
    return (f"<Baseline><Number>{so}</Number><Start>{xml_ngay(bd)}</Start>"
            f"<Finish>{xml_ngay(kt, not moc)}</Finish><Duration>{gio(n)}</Duration></Baseline>")


def ghi_mspdi(duong_dan):
    """MSPDI cho MS Project / ProjectLibre / RiskyProject: lịch 'Standard' 7 ngày, ràng buộc Must Start On
    để giữ đúng ngày thực tế, baseline 0-1, ngày thực tế (ActualStart/Finish) và liên kết FS."""
    ngay_lam = "".join(
        f"<WeekDay><DayType>{t}</DayType><DayWorking>1</DayWorking><WorkingTimes>"
        "<WorkingTime><FromTime>08:00:00</FromTime><ToTime>12:00:00</ToTime></WorkingTime>"
        "<WorkingTime><FromTime>13:00:00</FromTime><ToTime>17:00:00</ToTime></WorkingTime>"
        "</WorkingTimes></WeekDay>" for t in range(1, 8))
    thuoc_tinh = "".join(f"<ExtendedAttribute><FieldID>{fid}</FieldID><FieldName>{ten}</FieldName>"
                         f"<Alias>{escape(alias)}</Alias></ExtendedAttribute>" for fid, ten, alias, _ in TRUONG)
    uid_cua = {v["wbs"]: k for k, v in enumerate(VIEC, 1)}
    tasks = ["<Task><UID>0</UID><ID>0</ID><Name>HealthCare.gov (Federal Marketplace)</Name>"
             "<OutlineLevel>0</OutlineLevel><Summary>1</Summary></Task>"]
    for uid, v in enumerate(VIEC, 1):
        cap = v["wbs"].count(".") + 1
        dau = (f"<Task><UID>{uid}</UID><ID>{uid}</ID><Name>{escape(v['ten'])}</Name><WBS>{v['wbs']}</WBS>"
               f"<OutlineNumber>{v['wbs']}</OutlineNumber><OutlineLevel>{cap}</OutlineLevel>")
        if v.get("nhom_tong"):
            tasks.append(dau + "<Summary>1</Summary></Task>")
            continue
        moc, bd, kt, n = doan(v["bd"], v["kt"])
        thuc = (f"<PercentComplete>100</PercentComplete><ActualStart>{xml_ngay(bd)}</ActualStart>"
                f"<ActualFinish>{xml_ngay(kt, not moc)}</ActualFinish>") if v["thuc_te"] \
            else "<PercentComplete>0</PercentComplete>"
        lien_ket = "".join(f"<PredecessorLink><PredecessorUID>{uid_cua[w]}</PredecessorUID><Type>1</Type>"
                           "<CrossProject>0</CrossProject><LinkLag>0</LinkLag><LagFormat>7</LagFormat></PredecessorLink>"
                           for w in v["sau"])
        ghi = "; ".join(f"{alias}: {v[k]}" for _, _, alias, k in TRUONG if v[k])
        thuoc = "".join(f"<ExtendedAttribute><FieldID>{fid}</FieldID><Value>{escape(v[k])}</Value></ExtendedAttribute>"
                        for fid, _, _, k in TRUONG if v[k])
        bls = "".join(the_baseline(so, bl) for so, bl in sorted(v["bl"].items()))
        tasks.append(
            dau + f"<Summary>0</Summary><Milestone>{int(moc)}</Milestone>"
            f"<Start>{xml_ngay(bd)}</Start><Finish>{xml_ngay(kt, not moc)}</Finish>"
            f"<Duration>{gio(n)}</Duration><DurationFormat>7</DurationFormat>"
            f"<ConstraintType>2</ConstraintType><ConstraintDate>{xml_ngay(bd)}</ConstraintDate>{thuc}"
            f"<Notes>{escape(ghi)}</Notes>{lien_ket}{thuoc}{bls}</Task>")
    xml = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
           '<Project xmlns="http://schemas.microsoft.com/project">'
           "<Title>HealthCare.gov (Federal Marketplace) 2010-2015</Title>"
           "<ScheduleFromStart>1</ScheduleFromStart>"
           f"<StartDate>{xml_ngay(D('2010-03-23'))}</StartDate>"
           "<CurrencySymbol>tr USD</CurrencySymbol><CurrencySymbolPosition>3</CurrencySymbolPosition>"
           "<CurrencyDigits>0</CurrencyDigits><CalendarUID>1</CalendarUID>"
           "<MinutesPerDay>480</MinutesPerDay><MinutesPerWeek>3360</MinutesPerWeek><DaysPerMonth>30</DaysPerMonth>"
           f"<ExtendedAttributes>{thuoc_tinh}</ExtendedAttributes>"
           "<Calendars><Calendar><UID>1</UID><Name>Standard</Name><IsBaseCalendar>1</IsBaseCalendar>"
           f"<WeekDays>{ngay_lam}</WeekDays></Calendar></Calendars>"
           f"<Tasks>{''.join(tasks)}</Tasks></Project>")
    duong_dan.write_text(xml, encoding="utf-8")


def bang_wbs():
    dong = []
    for v in VIEC:
        if v.get("nhom_tong"):
            dong.append({"wbs": v["wbs"], "cong_viec": v["ten"], "cap": 1})
            continue
        bl1 = v["bl"].get(1)
        dong.append({"wbs": v["wbs"], "cong_viec": v["ten"], "cap": 2, "don_vi": v["don_vi"],
                     "bat_dau_thuc_te": v["bd"] if v["thuc_te"] else None,
                     "ket_thuc_thuc_te": (v["kt"] or v["bd"]) if v["thuc_te"] else None,
                     "bat_dau_kh": bl1[0] if bl1 else None, "ket_thuc_kh": (bl1[1] or bl1[0]) if bl1 else None,
                     "loai_kh": v["loai_bl"], "lien_ket_truoc_FS": ", ".join(v["sau"]),
                     "nguon": v["nguon"], "ghi_chu": v["ghi_chu"]})
    return pd.DataFrame(dong)


def bang_do_tre():
    dong = []
    for v in VIEC:
        if v.get("nhom_tong") or not v["bl"]:
            continue
        for so, bl in sorted(v["bl"].items()):
            kh = bl[1] or bl[0]
            if v["thuc_te"]:
                tt = v["kt"] or v["bd"]
                tre = (tt - kh).days
                ket_qua = "đạt" if tre <= 0 else "trễ"
            else:
                tt, tre, ket_qua = None, None, "không thực hiện"
            dong.append({"wbs": v["wbs"], "moc": v["ten"], "baseline": "BL0 (ra mắt 1/7/2013)" if so == 0
                         else "BL1 (ra mắt 1/10/2013)", "ke_hoach": kh, "thuc_te": tt, "tre_ngay": tre,
                         "tre_thang": None if tre is None else round(tre / 30.4375, 1), "ket_qua": ket_qua,
                         "loai_ke_hoach": "nguồn" if so == 0 else v["loai_bl"], "nguon": v["nguon"]})
    return pd.DataFrame(dong)


def ve_gantt():
    ds = [v for v in VIEC if not v.get("nhom_tong")]
    fig, ax = plt.subplots(figsize=(11.5, 0.33 * len(ds) + 1.6))
    nhan_y = []
    for k, v in enumerate(ds):
        y = len(ds) - k
        nhan_y.append((y, f"{v['wbs']}  {v['ten'][:62]}"))
        for so, (b0, b1) in sorted(v["bl"].items()):
            mau = "#fdd0a2" if so == 0 else "#9ecae1"
            nhan = "Kế hoạch ban đầu (ra mắt 1/7/2013)" if so == 0 else "Kế hoạch sau khi dời (ra mắt 1/10/2013)"
            dy = 0.18
            if b1 is None:
                ax.plot(mdates.date2num(b0), y + dy, marker="D", ms=5, color=mau, mec="#555", ls="none", label=nhan)
            else:
                ax.barh(y + dy, (b1 - b0).days, left=mdates.date2num(b0), height=0.25, color=mau, edgecolor="#777",
                        label=nhan)
        if not v["thuc_te"]:
            ax.text(mdates.date2num(v["bd"]), y - 0.2, "không hoàn tất", fontsize=6.5, color=MAU["do"], va="center")
            continue
        if v["kt"] is None:
            ax.plot(mdates.date2num(v["bd"]), y - 0.15, marker="D", ms=6, color=MAU["do"], ls="none",
                    label="Thực tế (mốc)")
        else:
            ax.barh(y - 0.15, (v["kt"] - v["bd"]).days, left=mdates.date2num(v["bd"]), height=0.3,
                    color=MAU["xanh"], label="Thực tế")
    for ngay, ten, can in [(D("2013-07-01"), "1/7/2013 ", "right"), (D("2013-10-01"), " 1/10/2013", "left")]:
        ax.axvline(mdates.date2num(ngay), color=MAU["do"], lw=0.8, ls="--")
        ax.text(mdates.date2num(ngay), len(ds) + 0.9, ten, fontsize=7, color=MAU["do"], ha=can)
    ax.set_yticks([y for y, _ in nhan_y], [t for _, t in nhan_y], fontsize=7)
    ax.set_ylim(0.3, len(ds) + 1.3)
    ax.xaxis_date()
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_minor_locator(mdates.MonthLocator(bymonth=[4, 7, 10]))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax.grid(axis="x", color="#e5e5e5")
    tay, nhan = ax.get_legend_handles_labels()
    duy_nhat = dict(zip(nhan, tay))
    ax.legend(duy_nhat.values(), duy_nhat.keys(), fontsize=7, loc="lower left")
    ax.set_title("Kế hoạch và thực tế các công việc chính của HealthCare.gov (♦: mốc)")
    luu_hinh(fig, "gantt_ke_hoach_thuc_te")


def ve_do_tre(tre):
    t = tre[tre.tre_ngay.notna()].copy()
    t["nhan"] = t.wbs + " " + t.moc.str.slice(0, 48) + " [" + t.baseline.str.slice(0, 3) + "]"
    t = t.sort_values("tre_ngay")
    fig, ax = plt.subplots(figsize=(8.5, 0.36 * len(t) + 1))
    mau = [MAU["xam"] if "giả định" in str(l) else (MAU["do"] if d > 0 else MAU["luc"])
           for d, l in zip(t.tre_ngay, t.loai_ke_hoach)]
    ax.barh(t.nhan, t.tre_ngay, color=mau)
    for y, d in enumerate(t.tre_ngay):
        ax.text(d + (5 if d >= 0 else -5), y, f"{int(d)}", va="center", ha="left" if d >= 0 else "right", fontsize=7)
    ax.axvline(0, color="#333", lw=0.8)
    ax.set_xlabel("Độ trễ so với kế hoạch (ngày)")
    ax.tick_params(axis="y", labelsize=7)
    ax.set_title("Độ trễ các mốc (đỏ: kế hoạch từ nguồn; xám: kế hoạch giả định)")
    luu_hinh(fig, "do_tre_moc")


def ve_wbs():
    """Sơ đồ cây WBS: cấp 0 là dự án, cấp 1 là 8 nhóm, cấp 2 liệt kê trong mỗi cột."""
    nhom_ds = [v for v in VIEC if v.get("nhom_tong")]
    fig, ax = plt.subplots(figsize=(13, 5.6))
    ax.axis("off")
    n = len(nhom_ds)
    y_min = 10
    ax.add_patch(plt.Rectangle((n / 2 - 1.6, 9.2), 3.2, 0.7, color=MAU["xanh"]))
    ax.text(n / 2, 9.55, "0  HealthCare.gov (Federal Marketplace)", ha="center", va="center", color="white",
            fontsize=9, weight="bold")
    ax.plot([0.5, n - 0.5], [8.85, 8.85], color="#777", lw=0.8)
    ax.plot([n / 2, n / 2], [9.2, 8.85], color="#777", lw=0.8)
    for k, g in enumerate(nhom_ds):
        x = k + 0.5
        ax.plot([x, x], [8.85, 8.6], color="#777", lw=0.8)
        ax.add_patch(plt.Rectangle((x - 0.46, 7.75), 0.92, 0.85, color=MAU["nhat"]))
        import textwrap
        ax.text(x, 8.17, f"{g['wbs']}\n" + "\n".join(textwrap.wrap(g["ten"], 18)), ha="center", va="center",
                fontsize=7.2, weight="bold")
        con = [v for v in VIEC if not v.get("nhom_tong") and v["wbs"].split(".")[0] == g["wbs"]]
        y = 7.45
        for v in con:
            dong = textwrap.wrap(v["ten"], 19)[:4]
            h = 0.28 * len(dong) + 0.12
            ax.add_patch(plt.Rectangle((x - 0.46, y - h), 0.92, h, fill=False, ec="#999", lw=0.6))
            ax.text(x - 0.43, y - 0.06, f"{v['wbs']} " + "\n".join(dong), fontsize=6, va="top")
            y -= h + 0.08
        y_min = min(y_min, y)
    ax.set_xlim(0, n)
    ax.set_ylim(y_min - 0.1, 10)
    ax.set_title("Cấu trúc phân rã công việc (WBS) dựng từ các mốc trong OIG")
    luu_hinh(fig, "wbs")


def main():
    ve_wbs()
    ghi_mspdi(QLDA / "healthcare_gov.xml")
    wbs = luu_bang(bang_wbs(), "wbs_lich")
    tre = luu_bang(bang_do_tre(), "do_tre_moc")
    ve_gantt()
    ve_do_tre(tre)
    print(wbs[["wbs", "cong_viec"]].to_string(index=False))
    print(tre[["wbs", "baseline", "ke_hoach", "thuc_te", "tre_ngay", "tre_thang", "ket_qua", "loai_ke_hoach"]]
          .to_string(index=False))


if __name__ == "__main__":
    main()
