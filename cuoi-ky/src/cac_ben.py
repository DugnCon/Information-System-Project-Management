"""Hồ sơ quản lý dự án dựng từ OIG: Project Charter, Stakeholder Register (ma trận quyền lực - quan tâm),
Communication Matrix, Resource Plan.

Vai trò, đơn vị, nhà thầu và sự kiện lấy từ OIG OEI-06-14-00350. Mức quyền lực/quan tâm (1-5) và mức tham gia
hiện tại/mong muốn là ĐÁNH GIÁ CỦA BÁO CÁO dựa trên mô tả trong nguồn.
Chạy: python src/cac_ben.py
"""
import matplotlib.pyplot as plt
import pandas as pd

from chung import MAU, luu_bang, luu_hinh

CHARTER = [
    ("Tên dự án", "Xây dựng và vận hành sàn bảo hiểm liên bang (Federal Marketplace) - website HealthCare.gov", "OIG tr. 1"),
    ("Căn cứ", "Luật ACA ký 23/3/2010; mỗi bang phải có sàn hoạt động trước 1/1/2014, bang không tự lập thì liên bang vận hành thay", "OIG tr. 1"),
    ("Chủ quản / nhà tài trợ", "HHS; CMS chịu trách nhiệm từ 1/2011. Nguồn không dùng từ 'sponsor'; không có 'business owner' rõ ràng", "OIG tr. 1, 10, 67"),
    ("Giám đốc dự án", "Không được chỉ định chính thức; đầu 2013 COO được giao nhưng không công bố", "OIG tr. 10, 22"),
    ("Mục tiêu", "Đầu mối duy nhất để xem gói, xác định điều kiện (gồm Medicaid, tín dụng thuế) và mua bảo hiểm", "OIG tr. 1"),
    ("Phạm vi", "EIDM (tài khoản, định danh); FFM: Eligibility & Enrollment, Plan Management, Financial Management; Data Services Hub; website, đơn trực tuyến, SHOP, bản tiếng Tây Ban Nha", "OIG tr. 2, 13, 26, 71"),
    ("Ngoài phạm vi", "Sàn của 15 bang tự lập (SBM) - chỉ kết nối qua Hub", "OIG tr. 1-2, 27"),
    ("Mốc chính", "Ký hợp đồng 30/9/2011; ra mắt 1/10/2013 (ban đầu 1/7/2013); kỳ đăng ký 1: 1/10/2013-31/3/2014", "OIG tr. 1, 68, 80"),
    ("Ngân sách", "6 hợp đồng chính ước tính 464 triệu USD; quỹ thực thi ACA 1 tỷ USD, HHS nhường hơn một nửa", "OIG tr. 7, 42"),
    ("Tiêu chí thành công", "Ra mắt đúng hạn; xử lý được tải; đạt số đăng ký theo dự báo CBO 7 triệu năm 2014", "OIG tr. 28; ASPE-11 tr. 2"),
    ("Giả định / ràng buộc", "Hạn ra mắt cố định do cam kết công khai; đa số bang tự lập sàn (dự tính 2010: khoảng 8 bang dùng sàn liên bang)", "OIG tr. 6, 28"),
    ("Rủi ro cấp cao", "'High risk of failure': kỹ thuật phức tạp, hạn cố định, bất định về sứ mệnh, phạm vi, kinh phí", "OIG tr. i"),
    ("Nhà thầu chính", "CGI Federal (FFM, website), QSSI (Hub, EIDM, tích hợp từ 10/2013), Terremark (hạ tầng), Accenture (FFM từ 1/2014)", "OIG tr. 13, 67"),
]

# ten, vai tro, quyen luc, quan tam, thai do, tham gia hien tai, mong muon, chien luoc, nguon
CAC_BEN = [
    ("Nhà Trắng", "Định hướng chính sách, cam kết ngày ra mắt", 5, 5, "Ủng hộ", "Dẫn dắt", "Dẫn dắt",
     "Quản lý chặt; báo cáo trạng thái thật, kể cả tin xấu", "OIG tr. 11, 28, 35"),
    ("Bộ trưởng HHS", "Chủ quản; thuê McKinsey rà soát", 5, 4, "Ủng hộ", "Hỗ trợ", "Dẫn dắt",
     "Quản lý chặt; quyết định go/no-go", "OIG tr. 7, 21"),
    ("CMS Administrator", "Lãnh đạo cơ quan thực hiện; ký ATO tạm", 5, 5, "Ủng hộ", "Hỗ trợ", "Dẫn dắt",
     "Quản lý chặt; nhận cảnh báo trực tiếp", "OIG tr. 10, 29-30"),
    ("CCIIO", "Chính sách, yêu cầu nghiệp vụ", 4, 5, "Ủng hộ", "Hỗ trợ", "Dẫn dắt",
     "Quản lý chặt; chủ nghiệp vụ, ký duyệt yêu cầu", "OIG tr. 7-8, 15"),
    ("OIS / CIISG", "Kỹ thuật, văn phòng QLDA CNTT, giám sát kỹ thuật hợp đồng", 4, 5, "Ủng hộ", "Hỗ trợ",
     "Dẫn dắt", "Quản lý chặt; tích hợp với CCIIO", "OIG tr. 7-8, 14"),
    ("OAGM", "Ký và sửa hợp đồng (CO, COR)", 3, 2, "Trung lập", "Trung lập", "Hỗ trợ",
     "Giữ hài lòng; chiến lược mua sắm", "OIG tr. 13-14"),
    ("CGI Federal", "Nhà thầu FFM và website", 3, 5, "Ủng hộ", "Hỗ trợ", "Hỗ trợ",
     "Thông tin đầy đủ; kênh báo rủi ro thẳng lên chủ dự án", "OIG tr. 13, 19"),
    ("QSSI", "Nhà thầu Hub, EIDM; tích hợp hệ thống từ 10/2013", 3, 5, "Ủng hộ", "Hỗ trợ", "Hỗ trợ",
     "Thông tin đầy đủ", "OIG tr. 13, 36, 55"),
    ("Terremark", "Hạ tầng, năng lực tính toán", 2, 4, "Trung lập", "Trung lập", "Hỗ trợ",
     "Thông tin đầy đủ; dự báo tải sớm", "OIG tr. 29, 38, 67"),
    ("Các bang và cơ quan Medicaid bang", "Chọn mô hình sàn; kết nối dữ liệu", 4, 4, "Lo ngại", "Kháng cự",
     "Hỗ trợ", "Quản lý chặt; hướng dẫn sớm", "OIG tr. 11, 21"),
    ("Nhà bảo hiểm", "Cung cấp gói, nhận giao dịch đăng ký", 3, 5, "Lo ngại", "Trung lập", "Hỗ trợ",
     "Thông tin đầy đủ; môi trường kiểm thử sớm", "OIG tr. 27"),
    ("IRS, SSA và cơ quan liên bang", "Cung cấp dữ liệu qua Hub", 3, 2, "Trung lập", "Trung lập", "Hỗ trợ",
     "Giữ hài lòng; thỏa thuận giao diện", "OIG tr. 2, 7"),
    ("Quốc hội", "Giám sát; 10 phiên điều trần đến cuối 11/2013", 5, 3, "Phản đối một phần", "Kháng cự",
     "Trung lập", "Quản lý chặt; báo cáo định kỳ chính xác", "OIG tr. 37, 58"),
    ("Navigator, người hỗ trợ đăng ký", "Hỗ trợ người dân đăng ký", 1, 4, "Ủng hộ", "Không biết", "Hỗ trợ",
     "Thông tin đầy đủ; tài liệu và kênh hỗ trợ", "OIG tr. 1, 37"),
    ("Người dân, người mua bảo hiểm", "Người dùng cuối", 2, 5, "Trung lập", "Không biết", "Hỗ trợ",
     "Thông tin đầy đủ; truyền thông kỳ vọng", "OIG tr. 27, 32"),
    ("Đánh giá độc lập (TurningPoint, McKinsey, cố vấn)", "Cảnh báo rủi ro", 2, 3, "Lo ngại", "Hỗ trợ",
     "Hỗ trợ", "Thông tin đầy đủ; báo cáo trực tiếp lên chủ dự án", "OIG tr. 21-22"),
]

# thong tin, nguoi gui, nguoi nhan, kenh, tan suat, muc dich, thuc te (OIG)
TRUYEN_THONG = [
    ("Báo cáo trạng thái dự án (dashboard)", "Giám đốc dự án", "Administrator, HHS, Nhà Trắng", "Họp, dashboard",
     "Hằng tuần", "Cùng một bức tranh tiến độ, chi phí, rủi ro", "Báo cáo qua nhiều tầng; Nhà Trắng và lãnh đạo nhận tin lạc quan (tr. 10, 30)"),
    ("Yêu cầu nghiệp vụ đã ký duyệt", "CCIIO (chủ nghiệp vụ)", "OIS, nhà thầu", "Kho tài liệu có kiểm soát",
     "Đầu mỗi sprint", "Khóa yêu cầu trước khi làm", "Không có người duy nhất ký duyệt; yêu cầu không xác định đầu sprint (tr. 15-16)"),
    ("Yêu cầu thay đổi", "Mọi bên", "Change Control Board", "Phiếu yêu cầu thay đổi", "Khi phát sinh; CCB họp 2 tuần/lần",
     "Kiểm soát phạm vi", "CCB hay hủy họp; vài nghìn tài liệu không qua CCB (tr. 18)"),
    ("Sổ đăng ký rủi ro và cảnh báo độc lập", "Đánh giá độc lập, nhà thầu", "Giám đốc dự án, Administrator, CIO",
     "Báo cáo văn bản và họp", "Hằng tháng; ngay khi rủi ro cao", "Tin xấu lên được người quyết định",
     "18 cảnh báo, TurningPoint chỉ tới nhân viên kỹ thuật, McKinsey chỉ tới lãnh đạo (tr. 21-22)"),
    ("Chỉ đạo kỹ thuật và hợp đồng", "CO (qua COR)", "Nhà thầu", "Văn bản chính thức", "Khi phát sinh",
     "Một đầu mối chỉ đạo", "Nhà thầu nhận chỉ đạo không thống nhất từ nhiều đầu mối (tr. 14)"),
    ("Kết quả kiểm thử, go/no-go", "Đơn vị tích hợp, OIS", "Administrator, CIO, CISO", "Họp quyết định",
     "Các mốc kiểm thử; 1 tháng trước ra mắt", "Quyết định ra mắt dựa trên dữ liệu",
     "Không có thảo luận chính thức về lùi hạn; ngày 29/9 báo website sẵn sàng (tr. 28, 30)"),
    ("Hướng dẫn cho bang và nhà bảo hiểm", "CCIIO", "Bang, nhà bảo hiểm", "Văn bản, hội thảo", "Hằng tháng",
     "Bang và nhà bảo hiểm chuẩn bị kịp", "Hướng dẫn chậm; quy định giám sát sàn bang chốt muộn 10 tháng (tr. 11)"),
    ("Thông tin cho công chúng", "OC", "Người dân, báo chí", "Website, họp báo, tổng đài", "Trước và trong kỳ đăng ký",
     "Kỳ vọng đúng", "Họp báo hằng ngày sau sự cố; 62% người Mỹ không biết sàn mở 1/10 (tr. 27, 37)"),
    ("Sự cố vận hành", "XOC", "OECC, Executive On Call", "Open bridge, ứng trực 24 giờ", "Liên tục",
     "Phát hiện và xử lý nhanh", "Có từ sau ra mắt và kỳ 2 (tr. 36, 48, 55)"),
]

# vai tro, don vi, so luong/ghi chu, giai doan, nguon
NGUON_LUC = [
    ("Chính sách, yêu cầu nghiệp vụ", "CCIIO", "Tới 30/45 vị trí Director/Deputy từng trống", "2011-2015", "OIG tr. 12"),
    ("Quản lý kỹ thuật, văn phòng QLDA CNTT", "OIS / CIISG", "39 người được điều thêm từ OIS khoảng 2 tháng trước ra mắt", "2011-2015", "OIG tr. 7-8, 25"),
    ("Hợp đồng (CO, COR)", "OAGM", "Không có số liệu", "2011-2015", "OIG tr. 14"),
    ("Ngân sách", "OFM", "Không có số liệu", "2011-2015", "OIG tr. 8"),
    ("Truyền thông, tổng đài", "OC", "Thêm hàng nghìn nhân viên tổng đài sau sự cố", "2013-2014", "OIG tr. 37"),
    ("Đơn đăng ký chung Medicaid", "CMCS", "Không có số liệu", "2012-2013", "OIG tr. 8"),
    ("Xây FFM, website", "CGI Federal", "Hợp đồng 58 → 207 triệu USD", "9/2011-3/2014", "OIG tr. 13, 42, 67"),
    ("Xây Hub, EIDM; tích hợp hệ thống", "QSSI", "Hub 69 → 180 triệu USD; tích hợp 10/2013-10/2015", "9/2011-10/2015", "OIG tr. 13, 43, 67"),
    ("Hạ tầng, năng lực tính toán", "Terremark", "Tăng gấp đôi năng lực trong 72 giờ (26-29/9/2013)", "11/2012-", "OIG tr. 29, 67"),
    ("Xây và vận hành FFM", "Accenture", "Letter contract rồi sole source", "1/2014-", "OIG tr. 42, 67"),
    ("Đội công nghệ ad hoc (tech surge)", "CTO Mỹ, QSSI trả lương giờ", "Phần lớn tình nguyện", "10/2013-", "OIG tr. 34-35, 81"),
    ("Nhân sự CMS trực tiếp làm HealthCare.gov", "CMS", "51 người + 60 điều thêm (39 OIS, 21 nơi khác) = 111, tăng 117%", "8-9/2013", "OIG tr. 25-26"),
]


def main():
    luu_bang(pd.DataFrame(CHARTER, columns=["muc", "noi_dung", "nguon"]), "project_charter")
    sh = pd.DataFrame(CAC_BEN, columns=["ben_lien_quan", "vai_tro", "quyen_luc", "quan_tam", "thai_do",
                                        "tham_gia_hien_tai", "tham_gia_mong_muon", "chien_luoc", "nguon"])

    def o(r):
        if r.quyen_luc >= 3 and r.quan_tam >= 3:
            return "Quản lý chặt"
        if r.quyen_luc >= 3:
            return "Giữ hài lòng"
        if r.quan_tam >= 3:
            return "Thông tin đầy đủ"
        return "Theo dõi"
    sh["o_ma_tran"] = sh.apply(o, axis=1)
    luu_bang(sh, "stakeholder_register")
    luu_bang(pd.DataFrame(TRUYEN_THONG, columns=["thong_tin", "nguoi_gui", "nguoi_nhan", "kenh", "tan_suat",
                                                 "muc_dich", "thuc_te_OIG"]), "communication_matrix")
    luu_bang(pd.DataFrame(NGUON_LUC, columns=["vai_tro", "don_vi", "quy_mo", "giai_doan", "nguon"]), "resource_plan")
    print(sh[["ben_lien_quan", "quyen_luc", "quan_tam", "o_ma_tran"]].to_string(index=False))

    # Ma trận quyền lực - quan tâm
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.axhline(2.75, color="#999", lw=0.8)
    ax.axvline(2.75, color="#999", lw=0.8)
    for x, y, t in [(1.2, 5.35, "Giữ hài lòng"), (4.2, 5.35, "Quản lý chặt"), (1.2, 0.65, "Theo dõi"),
                    (4.2, 0.65, "Thông tin đầy đủ")]:
        ax.text(x, y, t, fontsize=10, color="#777", weight="bold")
    dem = {}
    mau_td = {"Ủng hộ": MAU["luc"], "Trung lập": MAU["xam"], "Lo ngại": MAU["cam"], "Phản đối một phần": MAU["do"]}
    for k, r in enumerate(sh.itertuples(), 1):
        key = (r.quan_tam, r.quyen_luc)
        n = dem.get(key, 0)
        dem[key] = n + 1
        x = r.quan_tam - 0.1 + (n % 3) * 0.26      # chỉ dịch sang phải từ T - 0,1: không vượt đường phân ô 2,75
        y = r.quyen_luc + (n // 3) * -0.28 + 0.1
        ax.scatter(x, y, s=170, color=mau_td[r.thai_do], alpha=0.85, edgecolor="white")
        ax.text(x, y, str(k), ha="center", va="center", fontsize=7, color="white", weight="bold")
    ax.set_xlim(0.5, 5.6)
    ax.set_ylim(0.4, 5.7)
    ax.set_xlabel("Mức quan tâm")
    ax.set_ylabel("Quyền lực")
    for td, m in mau_td.items():
        ax.scatter([], [], color=m, s=60, label=td)
    ax.legend(fontsize=7.5, loc="center left", title="Thái độ", title_fontsize=7.5)
    chu = "\n".join(f"{k}. {t}" for k, t in enumerate(sh.ben_lien_quan, 1))
    ax.text(5.75, 5.6, chu, fontsize=7, va="top")
    ax.set_title("Ma trận quyền lực - quan tâm của các bên liên quan")
    luu_hinh(fig, "ma_tran_cac_ben")


if __name__ == "__main__":
    main()
