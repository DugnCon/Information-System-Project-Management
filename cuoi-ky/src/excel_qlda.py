"""Ghi file Excel quan-ly-du-an/quan-ly-du-an.xlsx từ các bảng đã tính, kèm bảng giả định.
Sheet Cost-EVM dùng công thức Excel (đổi ô nhập màu vàng để xem độ nhạy).
Chạy sau các script khác: python src/excel_qlda.py
"""
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

from chung import BANG, QLDA, luu_bang

GIA_DINH = [
    ("G1", "Kế hoạch chốt yêu cầu nghiệp vụ, chính sách: 31/12/2012", "Nguồn không ghi ngày kế hoạch; để lại 9 tháng xây và kiểm thử trước 1/10/2013",
     "Chỉ dùng cho bảng độ trễ; mô phỏng dùng phân phối PERT của hoạt động B"),
    ("G2", "Kế hoạch hoàn thành xây FFM: 30/6/2013", "Dành khoảng 3 tháng cho kiểm thử end-to-end trước ra mắt", "Chỉ dùng cho bảng độ trễ, Gantt"),
    ("G3", "Kế hoạch kiểm thử end-to-end: 1/7-20/9/2013", "OIG coi đây là bước cuối bắt buộc; nguồn không ghi lịch kế hoạch", "Chỉ dùng cho Gantt, SPI(t)"),
    ("G4", "Kế hoạch ATO đầy đủ cho FFM trước ra mắt (27/9/2013)", "EIDM và Hub đều có ATO 3 năm trước ra mắt", "SPI(t) mốc ATO"),
    ("G5", "Ngân sách 464 triệu USD chi theo đường S (Beta(2,2)) trong 30 tháng 10/2011-3/2014", "Nguồn chỉ có tổng ước tính ban đầu, không có phân bổ theo thời gian",
     "Đường tuyến tính: SPI 0,75 thay vì 0,67"),
    ("G6", "EV tại 1/10/2013 = 60% phạm vi ban đầu", "Ra mắt với phạm vi tối thiểu; cắt SHOP, tiếng Tây Ban Nha, anonymous shopper, một phần E&E; chưa kiểm thử end-to-end",
     "50-70%: CPI 0,35-0,66; SPI 0,56-0,88"),
    ("G7", "AC tại 1/10/2013 = 70% của 824 triệu USD", "Nguồn chỉ có giá trị cập nhật đầu 2014; phần còn lại chi cho sửa lỗi 10/2013-2/2014", "60-80%: xem bảng độ nhạy EVM"),
    ("G8", "Tỷ lệ FFM/SBM cuối kỳ 1 (2,075) là mức bình thường", "Dùng SBM làm nhóm đối chứng để ước lượng thô số người FFM bị hụt khi website lỗi", "Chỉ minh họa; SBM cũng có trục trặc riêng"),
    ("G9", "Thời lượng PERT (a, m, b) của 9 hoạt động A-H", "Hiệu chỉnh theo thời lượng thực tế trong OIG", "x0,9 / x1,1; phân phối tam giác"),
    ("G10", "Xác suất và tác động của 3 sự kiện rủi ro R1, R3, R4", "Lấy từ các rủi ro đã được cảnh báo trong OIG", "x0,5 / x1,5"),
    ("G11", "Mức hiệu quả của 6 biện pháp C1-C6", "Suy từ bài học OIG; không có số liệu đo trực tiếp", "Hiệu quả 75% và 50%"),
    ("G12", "Điểm P, I của rủi ro; quyền lực, quan tâm của các bên", "Đánh giá định tính của báo cáo từ mô tả trong OIG", "Không định lượng; nêu như hạn chế"),
    ("G13", "Cây quyết định: chi phí khắc phục khi sập R = 207 - 58 - 28 = 121 triệu USD; chi phí duy trì B = 824/30 = 27,5 triệu USD/tháng",
     "Suy từ số nguồn (OIG tr. 42, 79); không có số tiền sửa lỗi trong nguồn", "R, B x0,5 / x1,5"),
    ("G14", "Chi phí uy tín, chính trị quy đổi của một lần sập công khai K = 100 triệu USD; công bố lùi hạn tốn 0,5K",
     "Không đo được; đặt cùng bậc với R", "K = 0 và K = 300"),
    ("G15", "P(sập | ra mắt đầy đủ 1/10/2013) = 0,8", "Chưa kiểm thử end-to-end; kiểm thử tải 26/9 không đạt (OIG tr. 27, 29); Monte Carlo cho P(sẵn sàng) < 0,01%",
     "Quét p từ 0 đến 1; điểm hòa vốn"),
    ("G16", "Ra mắt theo giai đoạn: p_b = 0,5p, hậu quả 50%, chắc chắn mất 0,5 tháng B; lùi 2 tháng: p_c = 0,5p, hậu quả R/2 + 1 tháng B + K",
     "Mở dần theo nhóm người dùng giới hạn tải và phạm vi lỗi", "p_b = 0,75p; p_b = p; p_b = p và hậu quả như (a)"),
    ("G17", "Nén tối đa và chi phí nén từng hoạt động (tối đa 25% thời lượng); năng suất người mới: tháng đầu năng lực 0,8, sau đó người mới đạt 50%",
     "Schwalbe tr. 243 (khó nén quá 25%); Brooks (Schwalbe tr. 392); OIG tr. 25 (learning curve)", "Kịch bản lý tưởng x111/51"),
    ("G18", "Fast tracking: kiểm thử G chồng lấn tối đa 1 tháng với các nhánh trước; mỗi tháng chồng lấn thêm 0,3 tháng làm lại, 5 triệu USD",
     "Fast tracking làm tăng rủi ro làm lại (Schwalbe tr. 243)", "So sánh có và không fast tracking"),
    ("G19", "Mã hóa 50 phát hiện OIG theo 6 nhóm nguyên nhân và miền tri thức; sơ đồ đầu mối cho số kênh truyền thông",
     "Đánh giá của báo cáo; bảng mã hóa công khai để kiểm chứng", "Tính lại có miền phụ (trọng số 0,5)"),
    ("G20", "Điểm tổng hợp miền = trung bình 3 chỉ số chuẩn hóa, trọng số bằng nhau",
     "Không có cơ sở để ưu tiên chỉ số nào", "Xếp hạng Borda; bỏ lần lượt từng chỉ số"),
]

XANH = PatternFill("solid", fgColor="DDEBF7")
VANG = PatternFill("solid", fgColor="FFF2CC")
VIEN = Border(*(Side(style="thin", color="BFBFBF"),) * 4)


def ghi_bang(ws, df, hang=1, tieu_de=None, rong=None):
    if tieu_de:
        ws.cell(hang, 1, tieu_de).font = Font(bold=True, size=12)
        hang += 1
    for j, c in enumerate(df.columns, 1):
        o = ws.cell(hang, j, c)
        o.font = Font(bold=True)
        o.fill = XANH
        o.border = VIEN
        o.alignment = Alignment(wrap_text=True, vertical="top")
    for i, r in enumerate(df.itertuples(index=False), hang + 1):
        for j, v in enumerate(r, 1):
            if isinstance(v, float) and pd.isna(v):
                v = None
            o = ws.cell(i, j, v)
            o.border = VIEN
            o.alignment = Alignment(wrap_text=True, vertical="top")
    for j, c in enumerate(df.columns, 1):
        w = rong[j - 1] if rong else min(60, max(10, int(df[c].astype(str).str.len().quantile(0.9)) + 2, len(c) + 2))
        ws.column_dimensions[get_column_letter(j)].width = w
    ws.freeze_panes = ws.cell(hang + 1, 1)
    return hang + len(df) + 2


def doc(ten):
    return pd.read_csv(BANG / f"{ten}.csv")


def main():
    gd = luu_bang(pd.DataFrame(GIA_DINH, columns=["ma", "gia_dinh", "ly_do", "do_nhay"]), "gia_dinh")
    wb = Workbook()
    ws = wb.active
    ws.title = "Charter"
    ghi_bang(ws, doc("project_charter"), tieu_de="Project Charter - HealthCare.gov (dựng lại từ OIG)", rong=[22, 90, 22])

    ghi_bang(wb.create_sheet("Stakeholder"), doc("stakeholder_register"), tieu_de="Stakeholder Register")
    ghi_bang(wb.create_sheet("WBS"), doc("wbs_lich"), tieu_de="WBS và lịch kế hoạch/thực tế")
    ws = wb.create_sheet("Do tre moc")
    ghi_bang(ws, doc("do_tre_moc"), tieu_de="Độ trễ các mốc")
    ghi_bang(wb.create_sheet("Risk Register"), doc("risk_register"), tieu_de="Risk Register (P, I: đánh giá của báo cáo)")

    # Cost / EVM có công thức
    ws = wb.create_sheet("Cost-EVM")
    ws["A1"] = "Hợp đồng (triệu USD) - nguồn OIG tr. 42-43"
    ws["A1"].font = Font(bold=True, size=12)
    tieu = ["Hợp đồng", "Nhà thầu", "BAC (ban đầu)", "EAC (đầu 2014)", "Tăng", "Tăng %", "CPI hàm ý = BAC/EAC", "VAC"]
    for j, t in enumerate(tieu, 1):
        o = ws.cell(2, j, t)
        o.font, o.fill, o.border = Font(bold=True), XANH, VIEN
    hd = doc("chi_phi_hop_dong")
    for i, r in enumerate(hd.itertuples(), 3):
        ws.cell(i, 1, r.hop_dong)
        ws.cell(i, 2, r.nha_thau)
        if i == 5:   # 4 hợp đồng còn lại = tổng - FFM - Hub
            ws.cell(i, 3, "=C6-C3-C4")
            ws.cell(i, 4, "=D6-D3-D4")
        else:
            ws.cell(i, 3, r.BAC_trieu_usd).fill = VANG
            ws.cell(i, 4, r.EAC_dau_2014_trieu_usd).fill = VANG
        ws.cell(i, 5, f"=D{i}-C{i}")
        ws.cell(i, 6, f"=E{i}/C{i}").number_format = "0.0%"
        ws.cell(i, 7, f"=C{i}/D{i}").number_format = "0.000"
        ws.cell(i, 8, f"=C{i}-D{i}")
        for j in range(1, 9):
            ws.cell(i, j).border = VIEN
    ws["A9"] = "EVM tại 1/10/2013 (ô vàng là giả định G5-G7, đổi để xem độ nhạy)"
    ws["A9"].font = Font(bold=True, size=12)
    dong = [("BAC", "=C6", ""), ("EAC báo cáo đầu 2014", "=D6", ""),
            ("Tháng tại ngày ra mắt / tổng tháng kế hoạch", 24, "G5"), ("Tổng số tháng kế hoạch", 30, "G5"),
            ("PV (đường S Beta(2,2))", "=B10*(3*(B12/B13)^2-2*(B12/B13)^3)", "G5"),
            ("EV % phạm vi", 0.6, "G6"), ("AC % của 824", 0.7, "G7"),
            ("EV", "=B15*B10", ""), ("AC", "=B16*B11", ""),
            ("CV = EV - AC", "=B17-B18", "(3.x)"), ("SV = EV - PV", "=B17-B14", ""),
            ("CPI = EV/AC", "=B17/B18", ""), ("SPI = EV/PV", "=B17/B14", ""),
            ("EAC = BAC/CPI", "=B10/B21", ""), ("EAC = AC + (BAC - EV)", "=B18+(B10-B17)", ""),
            ("EAC = AC + (BAC - EV)/(CPI*SPI)", "=B18+(B10-B17)/(B21*B22)", ""), ("VAC = BAC - EAC(BAC/CPI)", "=B10-B23", "")]
    for i, (ten, ct, gc) in enumerate(dong, 10):
        ws.cell(i, 1, ten).border = VIEN
        o = ws.cell(i, 2, ct)
        o.border = VIEN
        o.number_format = "0.000" if ten.startswith(("CPI", "SPI")) else ("0%" if "%" in ten else "0.0")
        if gc.startswith("G") and not str(ct).startswith("="):
            o.fill = VANG
        ws.cell(i, 3, gc)
    ws.column_dimensions["A"].width = 42
    ws.column_dimensions["B"].width = 16
    for c in "CDEFGH":
        ws.column_dimensions[c].width = 16
    ws2 = wb.create_sheet("EVM do nhay")
    r = ghi_bang(ws2, doc("evm_do_nhay"), tieu_de="Độ nhạy EVM theo G5-G7")
    r = ghi_bang(ws2, doc("spi_t_earned_schedule"), hang=r, tieu_de="SPI(t) theo Earned Schedule")
    ghi_bang(ws2, doc("cost_baseline_quy"), hang=r, tieu_de="Đường cơ sở chi phí theo quý (G5)")

    ghi_bang(wb.create_sheet("Communication"), doc("communication_matrix"), tieu_de="Communication Matrix")
    ghi_bang(wb.create_sheet("Resource"), doc("resource_plan"), tieu_de="Resource Plan")
    ws = wb.create_sheet("Monte Carlo")
    r = ghi_bang(ws, doc("mc_dau_vao"), tieu_de="Đầu vào PERT (tháng từ 30/9/2011; hạn 1/10/2013 = 24,03)")
    r = ghi_bang(ws, doc("mc_su_kien_rui_ro"), hang=r, tieu_de="Sự kiện rủi ro")
    r = ghi_bang(ws, doc("mc_bien_phap"), hang=r, tieu_de="Biện pháp cải tiến")
    r = ghi_bang(ws, doc("cpm"), hang=r, tieu_de="CPM (thời lượng mode)")
    r = ghi_bang(ws, doc("mc_ket_qua"), hang=r, tieu_de="Kết quả Monte Carlo (20.000 lần)")
    r = ghi_bang(ws, doc("mc_chi_so_gang"), hang=r, tieu_de="Chỉ số găng, tương quan hạng")
    ghi_bang(ws, doc("mc_do_nhay"), hang=r, tieu_de="Độ nhạy theo giả định")
    ws = wb.create_sheet("Dashboard so lieu")
    r = ghi_bang(ws, doc("dang_ky_phan_tich"), tieu_de="Số người chọn gói (ASPE) và chỉ số dẫn xuất")
    r = ghi_bang(ws, doc("toc_do_dang_ky"), hang=r, tieu_de="Tốc độ trước/sau 1/12/2013")
    r = ghi_bang(ws, doc("nang_luc_he_thong"), hang=r, tieu_de="Năng lực hệ thống (OIG)")
    ghi_bang(ws, doc("rui_ro_theo_muc"), hang=r, tieu_de="Số rủi ro theo mức")
    ghi_bang(wb.create_sheet("Gia dinh"), gd, tieu_de="Bảng giả định của báo cáo", rong=[6, 60, 70, 45])
    wb.save(QLDA / "quan-ly-du-an.xlsx")
    print("Đã ghi", QLDA / "quan-ly-du-an.xlsx", wb.sheetnames)


if __name__ == "__main__":
    main()
