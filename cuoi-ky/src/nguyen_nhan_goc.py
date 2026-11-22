"""Phân tích nguyên nhân gốc: mã hóa phát hiện của OIG, biểu đồ xương cá (Ishikawa) và Pareto.

Mỗi phát hiện là một nguyên nhân (không phải hệ quả) của sự cố ra mắt 1/10/2013, kèm trang OIG OEI-06-14-00350.
Việc xếp vào nhóm nguyên nhân (6 xương) và miền tri thức (chính, phụ) là MÃ HÓA CỦA BÁO CÁO (giả định G19).
Kỹ thuật theo Schwalbe (2019): biểu đồ nhân quả tr. 308, biểu đồ Pareto tr. 311.
Chạy: python src/nguyen_nhan_goc.py
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from chung import MAU, luu_bang, luu_hinh, so_vn

LD, CS, NT, KT, TT, NL = ("Lãnh đạo, tổ chức", "Chính sách, phạm vi", "Nhà thầu, mua sắm",
                          "Kỹ thuật, kiểm thử", "Truyền thông", "Nguồn lực")
NHOM = [LD, CS, NT, KT, TT, NL]

# ma, phát hiện (rút gọn), nhãn ngắn trên xương cá, trang OIG, nhóm, miền chính, miền phụ
PH = [
    ("N01", "Không có business owner; không quan chức nào dưới Administrator chịu trách nhiệm chung; nhân viên kể 4 bộ phận dẫn dự án",
     "Không có chủ dự án", "10", LD, "Tích hợp", "Các bên liên quan"),
    ("N02", "COO được giao dẫn dự án đầu 2013 nhưng không công bố, trách nhiệm không rõ; Deputy COO trống đến 11/2013",
     "COO dẫn dự án không chính thức", "22", LD, "Tích hợp", "Nguồn lực"),
    ("N03", "Chuyển dự án từ OCIIO sang CMS kém, gây đứt gãy truyền thông và triển khai phức tạp",
     "Chuyển giao OCIIO → CMS kém", "iii, 7", LD, "Tích hợp", "Truyền thông"),
    ("N04", "Chính sách và kỹ thuật tách rời; văn hóa start-up đối lập bộ máy quan liêu",
     "Chính sách tách kỹ thuật", "9", LD, "Tích hợp", ""),
    ("N05", "Không có đơn vị tích hợp; lãnh đạo coi CMS đang làm vai trò này; CGI làm việc ngoài hợp đồng",
     "Không có đơn vị tích hợp", "22", LD, "Tích hợp", "Mua sắm"),
    ("N06", "Đi theo lối mòn (path dependency): giữ kế hoạch và hạn cố định dù tiến độ kém",
     "Giữ hạn cố định (path dependency)", "iii, 28", LD, "Tiến độ", "Rủi ro"),
    ("N07", "Sửa chữa phút cuối yếu và muộn",
     "Sửa chữa yếu, muộn", "iii, 26", LD, "Tích hợp", "Tiến độ"),
    ("N08", "Phương án dự phòng gần như không có; duy nhất là nhận đơn giấy qua tổng đài",
     "Không có dự phòng", "36, 65", LD, "Rủi ro", ""),
    ("N09", "CCIIO và OIS có ngân sách riêng, không có quy trình ngân sách chung",
     "Ngân sách tách rời", "54", LD, "Chi phí", "Tích hợp"),
    ("N10", "Dành quá nhiều thời gian cho chính sách; chính sách chốt 2/2013 và 6/2013",
     "Chính sách chốt muộn", "i, 21", CS, "Phạm vi", "Tiến độ"),
    ("N11", "Yêu cầu nghiệp vụ không xác định đầu mỗi sprint; không có người duy nhất ký duyệt yêu cầu",
     "Yêu cầu không chốt theo sprint", "15-16", CS, "Phạm vi", "Tích hợp"),
    ("N12", "Kho vài nghìn tài liệu không có dấu hiệu CCB rà soát; CCB hay hủy họp",
     "CCB không hoạt động", "18", CS, "Tích hợp", "Phạm vi"),
    ("N13", "Cắt phạm vi 5-42 ngày trước ra mắt (CuidadoDeSalud, SHOP, anonymous shopper)",
     "Cắt phạm vi phút cuối", "26-27", CS, "Phạm vi", ""),
    ("N14", "Nhà Trắng là policy lead, tham gia sâu vào chính sách",
     "Nhà Trắng dẫn chính sách", "11", CS, "Các bên liên quan", "Phạm vi"),
    ("N15", "Tài liệu concept of operations 2011 không được phát hành do yêu cầu giản lược",
     "Không có concept of operations", "12", CS, "Tích hợp", "Phạm vi"),
    ("N16", "Dự tính 2010 khoảng 8 bang dùng sàn liên bang; thực tế 34/36 bang (1/2013)",
     "Ước lượng số bang sai", "6, 21", CS, "Phạm vi", ""),
    ("N17", "Nhầm tưởng hạn ra mắt 1/10 do luật định; luật chỉ yêu cầu bảo hiểm có hiệu lực 1/1/2014",
     "Hiểu sai hạn luật định", "28", CS, "Tiến độ", "Các bên liên quan"),
    ("N18", "Hướng dẫn cho bang chậm; quy định giám sát sàn bang chốt 10/2013",
     "Hướng dẫn bang chậm", "11", CS, "Các bên liên quan", ""),
    ("N19", "Không lập chiến lược mua sắm; đánh giá năng lực quá khứ tối thiểu",
     "Không có chiến lược mua sắm", "13-14", NT, "Mua sắm", ""),
    ("N20", "IDIQ chỉ cho 16 công ty; 4 đề xuất, chỉ CGI đạt kỹ thuật",
     "Cạnh tranh hạn chế (IDIQ)", "13", NT, "Mua sắm", ""),
    ("N21", "Hợp đồng cost-plus-fixed-fee ít động lực kiểm soát chi phí và chất lượng",
     "Hợp đồng cost-plus", "14", NT, "Chi phí", "Mua sắm"),
    ("N22", "SOW của FFM chỉ có yêu cầu kỹ thuật chung chung",
     "SOW chung chung", "14", NT, "Phạm vi", "Mua sắm"),
    ("N23", "GTL, CO, COR chỉ đạo nhà thầu không thống nhất; COR không luôn được chỉ định bằng văn bản",
     "Chỉ đạo hợp đồng không thống nhất", "14", NT, "Mua sắm", "Truyền thông"),
    ("N24", "Chỉ định MarkLogic qua TDL thay vì Contract Change Order",
     "Chỉ định nền tảng qua TDL", "17", NT, "Mua sắm", ""),
    ("N25", "Unauthorized commitment 3-12/2012, vượt chi 28 triệu USD",
     "Unauthorized commitment", "18, 79", NT, "Chi phí", "Mua sắm"),
    ("N26", "Ghi nhận CGI chậm, kém nhưng không ra Corrective Action Plan",
     "Không có Corrective Action Plan", "23", NT, "Mua sắm", "Chất lượng"),
    ("N27", "CGI trình ảnh chụp thay vì demo trực tiếp khoảng 1 tháng trước ra mắt",
     "Demo bằng ảnh chụp", "23", NT, "Chất lượng", "Mua sắm"),
    ("N28", "Nền tảng NoSQL MarkLogic, nhà thầu thiếu kinh nghiệm; cảnh báo và đề nghị dự phòng không được xử lý",
     "Nền tảng NoSQL mới", "16-17", KT, "Rủi ro", "Chất lượng"),
    ("N29", "Code sinh tự động (MDA) chiếm 60-70% bản build",
     "60-70% code sinh tự động", "17", KT, "Chất lượng", ""),
    ("N30", "TurningPoint 2/2013 phát hiện nhiều lỗi code",
     "Nhiều lỗi code (2/2013)", "22", KT, "Chất lượng", ""),
    ("N31", "Kiểm tra tại chỗ 8/2013: không ghi chép thay đổi, dùng code cũ, triển khai sai phiên bản",
     "Quản lý cấu hình kém", "22-23", KT, "Chất lượng", ""),
    ("N32", "Thao tác gọi CSDL hơn 100 lần; mô hình dữ liệu gấp 10 lần kích thước lý tưởng",
     "Thiết kế dữ liệu kém", "23", KT, "Chất lượng", ""),
    ("N33", "Account Lite ra mắt thất bại, 105 lỗi",
     "Account Lite 105 lỗi", "24", KT, "Chất lượng", "Phạm vi"),
    ("N34", "Không hoàn tất kiểm thử end-to-end; coi buổi ra mắt là một lần kiểm thử",
     "Không kiểm thử end-to-end", "27", KT, "Chất lượng", "Tiến độ"),
    ("N35", "Nhà bảo hiểm thiếu môi trường kiểm thử",
     "Thiếu môi trường kiểm thử", "27", KT, "Chất lượng", "Các bên liên quan"),
    ("N36", "Công cụ anonymous shopper kiểm thử 8-9/2013 cho kết quả sai",
     "Anonymous shopper lỗi", "27", KT, "Chất lượng", ""),
    ("N37", "Kiểm thử hiệu năng 26/9/2013 cho năng lực thấp hơn nhiều kế hoạch; tăng gấp đôi trong 72 giờ",
     "Kiểm thử tải 5 ngày trước", "29", KT, "Chất lượng", "Rủi ro"),
    ("N38", "Lập kế hoạch năng lực không đầy đủ, nằm trong Top 10 Risks 4/2013",
     "Kế hoạch năng lực yếu", "21", KT, "Rủi ro", "Chất lượng"),
    ("N39", "FFM chưa đạt yêu cầu bảo mật; ATO tạm 6 tháng ngày 27/9/2013",
     "Chỉ có ATO tạm", "29", KT, "Chất lượng", "Rủi ro"),
    ("N40", "18 cảnh báo bằng văn bản không được chia sẻ rộng; TurningPoint chỉ tới kỹ thuật, McKinsey chỉ tới lãnh đạo",
     "18 cảnh báo không chia sẻ", "21-22", TT, "Truyền thông", "Rủi ro"),
    ("N41", "Lãnh đạo desensitized to bad news; nhân viên ngại báo tin xấu",
     "Né tránh tin xấu", "25, 31", TT, "Truyền thông", "Rủi ro"),
    ("N42", "CGI giữ chain of command, không cảnh báo thẳng lên Administrator",
     "Nhà thầu không báo vượt cấp", "19", TT, "Truyền thông", "Mua sắm"),
    ("N43", "Kỹ thuật chưa từng bàn ngày ra mắt với lãnh đạo; không có thảo luận chính thức về lùi hạn",
     "Không bàn ngày ra mắt", "28", TT, "Truyền thông", "Tiến độ"),
    ("N44", "Lãnh đạo không được báo cáo đúng về tiến độ kiểm thử bảo mật",
     "Lãnh đạo thiếu thông tin", "25", TT, "Truyền thông", "Chất lượng"),
    ("N45", "Nhiều tầng báo cáo: people at my level had a lot of bosses",
     "Nhiều tầng báo cáo", "10, 12", TT, "Truyền thông", "Tích hợp"),
    ("N46", "CCIIO và OIS ngồi ở Bethesda, cách trụ sở CMS 45 phút",
     "Phân tán địa điểm", "8", TT, "Truyền thông", ""),
    ("N47", "Tới 30/45 vị trí Director/Deputy của CCIIO từng trống; một vị trí có 7 người lần lượt giữ",
     "30/45 vị trí trống", "12", NL, "Nguồn lực", ""),
    ("N48", "Thêm 60 người (tăng 117%) hai tháng trước ra mắt, quá muộn vì learning curve",
     "Thêm 60 người quá muộn", "25", NL, "Nguồn lực", "Tiến độ"),
    ("N49", "CTO, CIO CMS và phần lớn OIS không được huy động",
     "Không huy động CTO, CIO", "25", NL, "Nguồn lực", ""),
    ("N50", "Khoảng cách lớn giữa chi phí cần và tiền có (giữa 2012); HHS nhường hơn nửa quỹ 1 tỷ USD",
     "Thiếu kinh phí", "7, 12", NL, "Chi phí", ""),
]

MIEN = ["Tích hợp", "Phạm vi", "Tiến độ", "Chi phí", "Chất lượng", "Nguồn lực", "Truyền thông", "Rủi ro",
        "Mua sắm", "Các bên liên quan"]


def ve_xuong_ca(df):
    fig, ax = plt.subplots(figsize=(10.5, 6.2))
    ax.axis("off")
    ax.set_xlim(-0.5, 11.6)
    ax.set_ylim(-4.3, 4.3)
    ax.annotate("", xy=(9.6, 0), xytext=(-0.2, 0), arrowprops=dict(arrowstyle="-|>", lw=2.2, color="#333333"))
    ax.text(10.6, 0, "HealthCare.gov\nsập khi\nra mắt\n1/10/2013", ha="center", va="center", fontsize=9,
            fontweight="bold", bbox=dict(boxstyle="round", fc="#fde9d9", ec=MAU["do"]))
    vi_tri = [(1.4, 1), (4.6, 1), (7.8, 1), (1.4, -1), (4.6, -1), (7.8, -1)]
    for (x0, s), nhom in zip(vi_tri, NHOM):
        con = df[df.nhom == nhom]
        dau = (x0 + 1.4, 0)
        ngon = (x0, s * 3.9)
        ax.plot([ngon[0], dau[0]], [ngon[1], dau[1]], color=MAU["xanh"], lw=1.5)
        ax.text(ngon[0], ngon[1] + s * 0.12, f"{nhom} ({len(con)})", ha="center",
                va="bottom" if s > 0 else "top", fontsize=8.5, fontweight="bold", color=MAU["xanh"])
        n = len(con)
        for i, (_, r) in enumerate(con.iterrows()):
            t = (i + 0.7) / (n + 0.4)
            y = s * 3.75 * (1 - t)
            x = x0 + 1.4 * t
            ax.plot([x - 0.18, x], [y, y], color=MAU["xam"], lw=0.6)
            ax.text(x - 0.2, y, f"{r.nhan} ({r.trang_oig})", ha="right", va="center", fontsize=5.9)
    ax.text(11.6, -4.3, "Số trong ngoặc sau nhãn: trang OIG", ha="right", fontsize=6.5, color=MAU["xam"])
    luu_hinh(fig, "xuong_ca")


def pareto(dem, ten_cot):
    d = dem.sort_values(ascending=False)
    d = d[d > 0]
    tl = d / d.sum() * 100
    return pd.DataFrame({ten_cot: d.index, "so_phat_hien": d.values, "ty_le_pct": tl.round(1).values,
                         "luy_ke_pct": tl.cumsum().round(1).values})


def ve_pareto(bang, cot, ten):
    fig, ax = plt.subplots(figsize=(6.6, 3.2))
    x = np.arange(len(bang))
    mau = [MAU["xanh"] if l < 79.95 or i == 0 else MAU["nhat"]
           for i, l in enumerate(bang.luy_ke_pct.shift(1).fillna(0))]
    ax.bar(x, bang.so_phat_hien, color=mau)
    ax.set_xticks(x)
    ax.set_xticklabels(bang[cot], rotation=30, ha="right")
    ax.set_ylabel("Số phát hiện")
    ax2 = ax.twinx()
    ax2.plot(x, bang.luy_ke_pct, color=MAU["cam"], marker="o", ms=3)
    ax2.axhline(80, color=MAU["xam"], ls="--", lw=0.8)
    ax2.set_ylim(0, 105)
    ax2.set_ylabel("Lũy kế (%)")
    ax2.spines["right"].set_visible(True)
    for xi, v in zip(x, bang.luy_ke_pct):
        ax2.text(xi, v + 3, so_vn(v, 0), ha="center", fontsize=6.5, color=MAU["cam"])
    ax.set_title(ten)
    luu_hinh(fig, "pareto_nguyen_nhan")


def main():
    df = pd.DataFrame(PH, columns=["ma", "phat_hien", "nhan", "trang_oig", "nhom", "mien_chinh", "mien_phu"])
    assert set(df.mien_chinh) <= set(MIEN) and set(df.mien_phu) - {""} <= set(MIEN)
    luu_bang(df, "ma_hoa_nguyen_nhan")

    theo_nhom = pareto(df.nhom.value_counts(), "nhom")
    luu_bang(theo_nhom, "pareto_theo_nhom")
    theo_mien = pareto(df.mien_chinh.value_counts().reindex(MIEN, fill_value=0), "mien")
    # Kiểm tra độ vững: miền chính 1 điểm, miền phụ 0,5 điểm
    w = df.mien_chinh.value_counts().reindex(MIEN, fill_value=0).astype(float)
    w += 0.5 * df[df.mien_phu != ""].mien_phu.value_counts().reindex(MIEN, fill_value=0)
    theo_mien["diem_co_mien_phu"] = theo_mien.mien.map(w)
    xh = w.rank(ascending=False, method="min")
    theo_mien["hang_co_mien_phu"] = theo_mien.mien.map(xh).astype(int)
    luu_bang(theo_mien, "pareto_theo_mien")

    ve_xuong_ca(df)
    ve_pareto(theo_mien, "mien", f"Pareto các nguyên nhân OIG theo miền tri thức ({len(df)} phát hiện)")
    print(theo_nhom.to_string())
    print(theo_mien.to_string())


if __name__ == "__main__":
    main()
