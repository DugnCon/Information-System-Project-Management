"""Sổ đăng ký rủi ro (risk register) và ma trận xác suất - tác động (PIM) cho HealthCare.gov.

Rủi ro và bằng chứng lấy từ OIG OEI-06-14-00350. Điểm xác suất (P) và tác động (I) thang 1-5 là ĐÁNH GIÁ CỦA
BÁO CÁO, đặt ở góc nhìn đầu 2012 (sau khi ký hợp đồng), dựa trên các dấu hiệu đã có trong nguồn tại thời điểm đó.
Chạy: python src/rui_ro.py
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from chung import MAU, luu_bang, luu_hinh

# ma, rui ro, mien tri thuc, dau hieu/canh bao co trong nguon (trang OIG), P, I, chien luoc, bien phap, chu so huu,
# da xay ra?, lien ket mo phong
RR = [
    ("R01", "Yêu cầu nghiệp vụ, chính sách chậm chốt và thay đổi liên tục", "Phạm vi",
     "CGI báo hằng tuần từ 2/2012; chính sách chốt 2/2013 và 6/2013 (tr. 19, 21)", 5, 5, "Giảm thiểu",
     "Chủ dự án duy nhất ký duyệt yêu cầu; khóa yêu cầu theo đợt phát hành; CCB họp định kỳ", "CCIIO (chủ nghiệp vụ)",
     "Có", "C1 (hoạt động B, E2)"),
    ("R02", "Không có chủ dự án và đầu mối ra quyết định thống nhất", "Tích hợp",
     "Không có 'business owner'; nhân viên kể ra 4 bộ phận dẫn dự án (tr. 10, 22)", 5, 5, "Né tránh",
     "Bổ nhiệm giám đốc dự án/CEO sàn có quyền hạn, công bố chính thức", "Administrator CMS",
     "Có", "C1"),
    ("R03", "Nhà thầu thiếu kinh nghiệm với nền tảng NoSQL được chỉ định", "Chất lượng",
     "CGI cảnh báo 1-2/2012, đề nghị phương án dự phòng (tr. 16-17)", 4, 3, "Giảm thiểu",
     "Thử nghiệm khái niệm, đào tạo, giữ phương án nền tảng thay thế", "OIS; CGI Federal", "Có", "R1, C5"),
    ("R04", "Chất lượng code kém, nhiều lỗi, quản lý cấu hình yếu", "Chất lượng",
     "TurningPoint 2/2013; kiểm tra tại chỗ 8/2013; Account Lite 105 lỗi (tr. 22-24)", 4, 4, "Giảm thiểu",
     "Kiểm định độc lập theo sprint; Corrective Action Plan; tiêu chí nghiệm thu", "OIS (GTL); CO", "Có", "R3, C2"),
    ("R05", "Không có đơn vị tích hợp hệ thống; giao diện EIDM-FFM-Hub-bên ngoài", "Tích hợp",
     "Cố vấn khuyến nghị thuê nhà tích hợp; CMS tự coi mình làm vai trò này (tr. 22)", 4, 5, "Chuyển giao",
     "Thuê đơn vị tích hợp ngay từ đầu (thực tế chỉ thuê 24/10/2013)", "OIS; OAGM", "Có", "C2"),
    ("R06", "Không đủ thời gian kiểm thử end-to-end", "Chất lượng",
     "Thành phần đến muộn; nhà bảo hiểm thiếu môi trường kiểm thử (tr. 27)", 5, 5, "Giảm thiểu",
     "Môi trường kiểm thử sớm; kiểm thử tích hợp liên tục; tiêu chí go/no-go", "OIS; đơn vị tích hợp", "Có", "C3"),
    ("R07", "Năng lực tải không đủ khi ra mắt", "Chất lượng",
     "Top 10 Risks 4/2013; kiểm thử hiệu năng 26/9/2013 (tr. 21, 29)", 4, 5, "Giảm thiểu",
     "Dự báo tải, kiểm thử hiệu năng sớm, hạ tầng co giãn, hàng đợi (waiting room)", "OIS; Terremark", "Có",
     "R4, C3, C6"),
    ("R08", "Kiểm thử bảo mật chưa xong, FFM chưa đủ điều kiện ATO", "Chất lượng",
     "CISO cảnh báo 24/9/2013; ATO tạm 27/9/2013 (tr. 25, 29)", 3, 4, "Chấp nhận có kế hoạch",
     "ATO tạm 6 tháng kèm kế hoạch giảm thiểu, giám sát liên tục", "CIO/CISO CMS", "Có", "C3 (hoạt động H)"),
    ("R09", "Hạn ra mắt cố định do cam kết chính trị", "Tiến độ",
     "Không có thảo luận chính thức về lùi hạn từ 1/2013 (tr. 28, EN 67)", 5, 4, "Giảm thiểu",
     "Ra mắt theo giai đoạn với phạm vi tối thiểu; nói rõ hạn luật định là 1/1/2014", "Nhà Trắng; HHS", "Có", "C4"),
    ("R10", "Thiếu nhân sự quản lý, biến động vị trí chủ chốt", "Nguồn lực",
     "Tới 30/45 vị trí Director/Deputy CCIIO từng trống (tr. 12)", 4, 3, "Giảm thiểu",
     "Kế hoạch nhân sự, điều động sớm thay vì tăng 117% hai tháng cuối", "CMS; CCIIO", "Có", ""),
    ("R11", "Quản lý hợp đồng yếu, phát sinh chi phí ngoài kiểm soát", "Mua sắm",
     "SOW chung chung; cost-plus-fixed-fee; unauthorized commitment 28 triệu USD (tr. 14-19, 79)", 4, 3,
     "Giảm thiểu", "Chiến lược mua sắm; COR chỉ định bằng văn bản; Change Order thay vì TDL", "OAGM (CO/COR)",
     "Có", ""),
    ("R12", "Cảnh báo không đến được người ra quyết định", "Truyền thông",
     "18 cảnh báo 7/2011-7/2013 không được chia sẻ rộng (tr. 21-22, 25)", 5, 4, "Giảm thiểu",
     "Ma trận truyền thông; dashboard chung; kênh báo cáo độc lập lên lãnh đạo", "Văn phòng QLDA (CIISG)", "Có",
     ""),
    ("R13", "Số bang dùng sàn liên bang lớn hơn dự kiến", "Phạm vi",
     "2010 dự tính khoảng 8 bang; 1/2013 là 34/36 bang (tr. 6, 21)", 3, 4, "Chấp nhận chủ động",
     "Thiết kế co giãn theo số bang; điểm kiểm soát 12/2012", "CCIIO", "Có", ""),
    ("R14", "Không có phương án dự phòng khi hệ thống lỗi", "Rủi ro",
     "Phương án duy nhất là đơn giấy qua tổng đài (tr. 36, 65)", 4, 4, "Giảm thiểu",
     "Hệ thống dư thừa, cổng đăng nhập dự phòng, kênh nộp đơn thay thế", "OIS; OC", "Có", ""),
    ("R15", "Sự cố hạ tầng của nhà cung cấp", "Mua sắm",
     "Hai lần sập thiết bị Terremark cuối 10/2013, ngừng 24 và 36 giờ (tr. 38)", 3, 4, "Giảm thiểu",
     "Nhiều trung tâm dữ liệu, SLA có chế tài", "OIS; Terremark", "Có", ""),
    ("R16", "Gián đoạn ngoài kiểm soát (đóng cửa chính phủ)", "Nguồn lực",
     "1-16/10/2013 nhân sự chủ chốt còn khoảng 1/3 (tr. 34)", 2, 3, "Chấp nhận", "Danh sách nhân sự thiết yếu",
     "CMS", "Có", ""),
]


def muc(diem):
    return "Cao" if diem >= 15 else ("Trung bình" if diem >= 8 else "Thấp")


def main():
    df = pd.DataFrame(RR, columns=["ma", "rui_ro", "mien_tri_thuc", "dau_hieu_trong_nguon", "P", "I",
                                   "chien_luoc", "bien_phap_ung_pho", "chu_so_huu", "da_xay_ra",
                                   "lien_ket_mo_phong"])
    df["diem"] = df.P * df.I
    df["muc"] = df.diem.map(muc)
    df = df.sort_values(["diem", "ma"], ascending=[False, True])
    luu_bang(df, "risk_register")
    tk = df.groupby("muc").size().reindex(["Cao", "Trung bình", "Thấp"]).fillna(0).astype(int)
    luu_bang(tk.rename("so_rui_ro").reset_index(), "rui_ro_theo_muc")
    print(df[["ma", "P", "I", "diem", "muc", "chien_luoc"]].to_string(index=False))
    print(tk)

    # PIM 5x5
    fig, ax = plt.subplots(figsize=(6.6, 5.4))
    for p in range(1, 6):
        for i in range(1, 6):
            d = p * i
            mau = "#f4a6a6" if d >= 15 else ("#ffe08a" if d >= 8 else "#b8e0b0")
            ax.add_patch(plt.Rectangle((i - 0.5, p - 0.5), 1, 1, color=mau, ec="white", lw=2))
            ax.text(i + 0.42, p - 0.42, str(d), fontsize=6.5, color="#666", ha="right", va="bottom")
    for (p, i), g in df.groupby(["P", "I"]):
        ma = list(g.ma)
        dong = [", ".join(ma[k:k + 3]) for k in range(0, len(ma), 3)]
        ax.text(i, p, "\n".join(dong), ha="center", va="center", fontsize=7.5, weight="bold")
    ax.set_xlim(0.5, 5.5)
    ax.set_ylim(0.5, 5.5)
    ax.set_xticks(range(1, 6), ["1\nRất thấp", "2\nThấp", "3\nTrung bình", "4\nCao", "5\nRất cao"], fontsize=7.5)
    ax.set_yticks(range(1, 6), ["1 Hiếm", "2 Ít", "3 Có thể", "4 Nhiều khả năng", "5 Gần chắc chắn"], fontsize=7.5)
    ax.set_xlabel("Tác động (I)")
    ax.set_ylabel("Xác suất (P)")
    ax.set_title("Ma trận xác suất - tác động của 16 rủi ro")
    for s in ax.spines.values():
        s.set_visible(False)
    luu_hinh(fig, "pim_rui_ro")

    # Rủi ro theo miền tri thức
    fig, ax = plt.subplots(figsize=(6.5, 3))
    m = df.groupby(["mien_tri_thuc", "muc"]).size().unstack(fill_value=0).reindex(columns=["Cao", "Trung bình", "Thấp"],
                                                                                    fill_value=0)
    m = m.loc[m.sum(axis=1).sort_values().index]
    left = np.zeros(len(m))
    for cot, mau in zip(m.columns, ["#e06666", "#f1c232", "#93c47d"]):
        ax.barh(m.index, m[cot], left=left, color=mau, label=cot)
        left += m[cot].values
    ax.set_xlabel("Số rủi ro")
    ax.legend(fontsize=7.5)
    ax.set_title("Rủi ro theo miền tri thức và mức độ")
    luu_hinh(fig, "rui_ro_theo_mien")


if __name__ == "__main__":
    main()
