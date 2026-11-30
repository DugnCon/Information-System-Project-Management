# Hướng dẫn demo công cụ cho báo cáo cuối kỳ

Ý chính khi demo: **Access là công cụ lưu dữ liệu, Excel là công cụ tính.** Mỗi bảng, hình trong `report/main.pdf` được tính trong một sheet của `excel/phan-tich.xlsx`; số liệu gốc của sheet đó nằm trong một bảng của `du-lieu/healthcare_gov.accdb`. Đường dẫn tính từ thư mục `cuoi-ky/`.

| Viết tắt | Tệp |
|---|---|
| DB | `du-lieu/healthcare_gov.accdb` (Access: 22 bảng có khóa chính và cột nguồn) |
| PT | `excel/phan-tich.xlsx` (Excel: sheet `Muc luc`, `Huong dan`, `Kiem tra`, các sheet `C1_` đến `C4_` theo chương, 22 sheet `DL_` nạp từ DB; Monte Carlo cần add-in XLRisk) |
| MPP gốc | `quan-ly-du-an/healthcare_gov.mpp` |
| MPP đề xuất | `quan-ly-du-an/ke_hoach_de_xuat.mpp` |
| VOS | `ket-qua/vosviewer/` (VOSviewer 1.6.21) |

Luồng dữ liệu: bảng DB → kết nối `Access_<Bảng>` (Data > Queries & Connections) → bảng `tbl<Bảng>` ở sheet `DL_<Bảng>` → ô đầu vào của sheet phân tích là công thức `INDEX/MATCH` tới bảng đó → các ô tính. Sửa một số trong DB, về PT bấm Data > Refresh All (Ctrl+Alt+F5), mọi kết quả đổi theo. Ô vàng còn là hằng số trong PT chỉ là tham số thiết kế kịch bản hoặc đầu vào thao tác khi demo (danh sách ở sheet `Huong dan`). Sau khi thử, sửa lại số trong DB và Refresh All; đóng PT bằng "Don't Save". Sheet `Kiem tra` (ô B3 = 62/62) cho biết số nào trong báo cáo không còn khớp.

## 1. Bảng, hình theo thứ tự trong báo cáo

### Chương 1

| Bảng / Hình | PT, sheet / view | Bảng DB | Thao tác demo |
|---|---|---|---|
| Bảng 1.1 Thành phần hệ thống | Văn bản từ OIG (không có số) | - | Không cần demo |
| Bảng 1.2 Các mốc chính | `C1_MocThoiGian` (70 mốc, cột A-F là công thức tới `DL_MocThoiGian`) | `MocThoiGian` | Lọc cột Ngày để chỉ các mốc trong bảng |

### Chương 2

| Bảng / Hình | PT, sheet / view | Bảng DB | Thao tác demo |
|---|---|---|---|
| Bảng 2.1 Điều lệ dự án | `C2_DieuLe` | - | Mở sheet |
| Bảng 2.2 Danh mục các bên liên quan | `C2_CacBen` (cột D-H đọc DB; cột K: ô ma trận bằng công thức; U9: 10 bên "Quản lý chặt") | `BenLienQuan`; ngưỡng ở `ThamSo` (NguongQT) | Trong DB đổi `QuyenLuc` của một bên từ 2 lên 4, Refresh All: ô ma trận và U9 đổi |
| Hình 2.1 Ma trận quyền lực – quan tâm | `C2_CacBen` (biểu đồ) | `BenLienQuan` | Biểu đồ cập nhật theo thao tác trên |
| Hình 2.2 WBS | `C2_WBS` (sơ đồ vẽ bằng Shapes; bảng có ngày); `C2_WBS_HoSo` (8 nhóm, 34 gói) | `CongViecWBS` | Cuộn sơ đồ; cột cấp WBS |
| Hình 2.3 Lịch dự án (Gantt theo dõi) | MPP gốc, view **Tracking Gantt** | - | Mở tệp, View > Tracking Gantt; chỉ thanh thực tế (trên) và baseline (dưới); Project > Set Baseline cho thấy Baseline và Baseline1 |
| Bảng 2.3 Độ trễ các mốc | `C2_DoTreMoc` (cột F = thực tế − kế hoạch; ngày lấy từ `C2_WBS`) | `CongViecWBS` | Trong DB đổi ngày thực tế một mốc, Refresh All, xem cột Trễ. Bảng trong báo cáo đã bỏ dòng 3.2 (Các bang chốt mô hình sàn) vì 14/12/2012 và 1/1/2013 là hai hạn khác nhau; sheet còn dòng này thì không dùng khi demo |
| Bảng 2.4 Giá trị 6 hợp đồng | `C2_ChiPhi` (A3:L7, đọc `DL_HopDong`) | `HopDong` | Chỉ công thức tính hiệu 4 hợp đồng còn lại, cột % khoản tăng |
| Hình 2.4 Đường S chi phí, EVM | `C3_EVM` (biểu đồ), `C2_ChiPhi` A17:E28 (PV theo quý) | `ThamSo` (EVpt, ACpt, BetaA, BetaB, ThangKH) | Trong DB đổi `ThamSo.EVpt` (0,6), Refresh All, xem điểm EV trên biểu đồ |
| Bảng 2.5 Kế hoạch nguồn lực | `C2_NguonLuc` | `NguonLuc`, `NhanSu` | Mở sheet |
| Bảng 2.6 Sổ đăng ký rủi ro | `C2_SoRuiRo` (L = P×I, M = mức); cũng có ở `C2_SoRuiRo_HoSo` và `C4_RuiRoTop5` | `RuiRo`; ngưỡng ở `ThamSo` | Trong DB đổi `P` của R16 từ 2 lên 4, Refresh All: S, mức, ma trận P-I đổi ở cả ba sheet |
| Hình 2.5 Ma trận P – I | `C2_SoRuiRo` S24:Y33 (TEXTJOIN + định dạng có điều kiện) | `RuiRo` | Tiếp thao tác trên, mã rủi ro chuyển ô |
| Bảng 2.7 Ma trận truyền thông | `C2_TruyenThong` | - | Mở sheet |
| Hình 2.6 Bảng điều khiển dự án | `C2_Dashboard` (số liệu ở cột AA trở đi; ảnh `ket-qua/hinh/dashboard.png`) | `DangKy`, `NguoiDungDongThoi`, `ThamSo`; các ô khác là công thức tới `C2_WBS_HoSo`, `C2_ChiPhi`, `C3_SPIt`, `C2_SoRuiRo_HoSo`, `C4_MC_TongHop` | Chỉ từng ô KPI liên kết tới sheet nguồn; ô kết quả là 4,80 triệu chọn gói qua sàn liên bang |

### Chương 3

| Bảng / Hình | PT, sheet / view | Bảng DB | Thao tác demo |
|---|---|---|---|
| Bảng 3.1 Giả định | `C3_GiaDinh` (G1–G22), `DL_GiaDinh`. G21 dùng ở `C4_DuPhong` B13; G22 ở `C4_NguongEVM` C5, C7 | `GiaDinh`; giá trị G21, G22 ở `ThamSo` (DuPhongQL, NguongXanh, NguongDo) | Mở sheet |
| Bảng 3.2 SPI(t) | `C3_SPIt` (F = ES, G = AT, H = F/G) | `CongViecWBS` | **Demo chính**, xem mục 3 |
| Bảng 3.3 Mạng công việc, PERT, CPM gốc | `C4_MC_DauVao` (a; m; b); `C3_CPM` A3:L17 (ES, EF, LS, LF, TF, đường găng; đọc `DL_HoatDongPERT`) | `HoatDongPERT` | Trong DB đổi `m` của F từ 10,5 xuống 9, Refresh All: kết thúc và đường găng (`C3_CPM` G17) đổi |
| Bảng 3.4 Sự kiện rủi ro | `C4_MC_DauVao` A15:J18 | `SuKienRuiRo` | Mở sheet |
| Hình 3.1 Độ nhạy theo hoạt động | `C4_MC_TongHop` A24:F33 (chỉ số găng, Spearman), `C4_MC_BieuDo` | - (kết quả XLRisk) | Chỉ ρ của G = 0,71 (D32) |
| Bảng 3.5 EVM | `C3_EVM` A3:D19; độ nhạy 18 tổ hợp A21:H41 | `ThamSo` (ACpt), `HopDong` | Trong DB đổi `ThamSo.ACpt` (0,7), Refresh All, xem CPI, EAC |
| Hình 3.2 Xương cá | `C3_XuongCa` (Shapes, nhãn liên kết `C3_NguyenNhanOIG`) | `PhatHienOIG` | Trong DB đổi `NhomNguyenNhan` của một phát hiện, Refresh All, số trên xương đổi |
| Hình 3.3 Pareto | `C3_Pareto` (COUNTIF, sắp xếp, lũy kế; I16 = 6 lĩnh vực để đủ 80%) | `PhatHienOIG`; ngưỡng ở `ThamSo` (NguongPareto) | Trong DB đổi `ThamSo.NguongPareto` từ 80 sang 60, Refresh All |
| Bảng 3.6 Nén tiến độ | `C3_NenTienDo` (Solver, bảng kết quả A22:L25; Brooks A48:Q53, ngày muộn nhất C56 = 22/2/2013) | `NenTienDo` (nén tối đa, chi phí nén), `ThamSo` | Đặt B20 = 1, 2 hoặc 3, Data > Solver > Solve, xem B14 và B15. Dòng 3 của bảng ghi "nén tối đa 87,5; kịp hạn với 46,5 triệu USD": 87,5 là chi phí nén tối đa (K25, kết thúc 22,8), 46,5 là chi phí nhỏ nhất để kịp hạn 24,05 (L25) |
| Bảng 3.7 Số kênh | `C3_KenhTruyenThong` (K(n) = n(n−1)/2) | `NhanSu` (51 + 39 + 21), `KenhTruyenThong` | Trong DB đổi `NhanSu.SoNguoi` của DieuThem_OIS, Refresh All, xem 6.105 kênh đổi. Dòng "6 đơn vị CMS + 60 hợp đồng (cận trên)" không còn trong báo cáo, chỉ còn trong sheet |
| Hình 3.4 Cây quyết định | `C3_SoDoCay` (Shapes liên kết `C3_CayQuyetDinh`) | `CayQuyetDinh` | Trong DB đổi `CayQuyetDinh.p`, Refresh All, nhãn trên cây đổi |
| Bảng 3.8 EMV, p* | `C3_CayQuyetDinh` (G13:G17 EMV; G21:H23 p*; K35:Q44 kịch bản độ nhạy; S:V Data Table). Dòng cơ sở cũng ở `C4_QuyetDinhCong3` | `CayQuyetDinh` (K, p, T, ...), `HopDong` (58, 207, 28, 824) | Trong DB đổi `CayQuyetDinh.K` từ 100 sang 300, Refresh All |
| Bảng 3.9 Số người chọn gói | `C3_DangKy` A10:K17; tốc độ A23:F27 | `DangKy`; CBO và các ngày ở `ThamSo` | Chỉ D27 = 3,7 lần |
| Bảng 3.10 Tổng hợp lĩnh vực | `C3_TongHopLinhVuc` (chuẩn hóa, S_m, RANK, Borda; cột B liên kết `C4_MC_TongHop`) | qua `PhatHienOIG`, `RuiRo` | Chỉ cột S_m, Hạng và các cột xếp hạng bỏ từng chỉ số |

### Chương 4

| Bảng / Hình | PT, sheet / view | Bảng DB | Thao tác demo |
|---|---|---|---|
| Bảng 4.1 Cơ cấu điều hành | `C4_DieuHanh` | - | Khối "Quy tắc kiểm soát thay đổi": đổi ngày đề xuất C22 sang 15/6/2012 (trước Cổng 1) và chi phí C24 = 6: kết quả chuyển sang "Trình Ban chỉ đạo" |
| Bảng 4.2 RACI | `C4_RACI` | - | Đổi C6 từ A sang R: dòng 6 và ô Kết luận B19 chuyển "Lỗi". Hai dòng "Lập, cập nhật lịch và EVM" và "Báo cáo rủi ro mức cao" không còn trong bảng của báo cáo, chỉ còn trong sheet |
| Bảng 4.3 Phạm vi hai đợt | `C4_PhamVi2Dot` | - | Chỉ D22 (CMS hoãn 42 ngày = 6 tuần trước ra mắt) và D25 (đề xuất chốt trước 12 tháng) |
| Bảng 4.4 Sáu biện pháp | `C4_MC_BienPhap` (tham số G11), `C4_MC_KichBan` (cờ C1–C6) | `BienPhap` | Đổi hiệu quả q trong `C4_MC_KichBan` |
| Bảng 4.5 Kết quả Monte Carlo, Hình 4.1 | `C4_MC_KetQua` (công thức trên từng lần lặp ở `C4_MC_LanLap`), `C4_MC_TongHop` A5:K20, `C4_MC_BieuDo` | đầu vào: `HoatDongPERT`, `SuKienRuiRo`, `BienPhap` | Xem mục 2 về chạy XLRisk |
| Bảng 4.6 Độ nhạy G9–G11 | `C4_MC_TongHop` A49:G59 (lượt 2) | - | Chỉ hàng "Hiệu quả biện pháp 50%" = 5,5% |
| Bảng 4.7 CPM kế hoạch đề xuất | `C3_CPM` A19:L47 (d cải tiến, ES, EF, TF); ngày ở `C4_Lich` | `BienPhap` (hệ số), `LichDeXuat` | Trong DB đổi `BienPhap.GiaTri` dòng STT 10 (hệ số C4) từ 0,85 sang 1, Refresh All, xem kết thúc `C3_CPM` G44 |
| Hình 4.2 Lịch đề xuất | MPP đề xuất, view **Gantt đề xuất** | - | Format > tick Critical Tasks (màu đỏ: A → D → Cổng 2 → G → H); đổi Duration của D thêm 20 ngày để thấy đệm bị dùng, rồi Undo |
| Bảng 4.8 Ngân sách đề xuất | `C4_DuPhong` (P50, P80, P(kịp) liên kết `C4_MC_TongHop` dòng L1.15) | `HopDong`, `ThamSo` (DuPhongQL) | Trong DB đổi `ThamSo.DuPhongQL` từ 0,05 sang 0,1, Refresh All, xem B23–B27 |
| Bảng 4.9 Ngưỡng SPI(t) | `C4_NguongEVM` (ngày kế hoạch, thực tế đọc `CongViecWBS`) | `ThamSo` (NguongXanh, NguongDo), `CongViecWBS` | Trong DB đổi `ThamSo.NguongDo` từ 0,90 sang 0,85, Refresh All, xem F14 và G14 |
| Bảng 4.10 Ba cổng | `C4_CongGoNoGo` | - | Trạng thái mặc định là thực tế 9/2013, Cổng 3 = NO-GO. Đổi D11:D15 sang "Đạt": E21 chuyển GO. Ngày cổng theo MS Project: Cổng 1 = 29/9/2012, Cổng 2 = 30/5/2013, Cổng 3 = 3/9/2013 |
| Bảng 4.11 Ứng phó 5 rủi ro | `C4_RuiRoTop5` | `RuiRo` (P, I, tên ngắn, chủ sở hữu đề xuất) | Trong DB đặt `P` và `I` của R04 bằng 5, Refresh All: R04 lên hạng 4, R07 rời top 5, C32 báo khác, ô ứng phó R04 hiện "(chưa lập kế hoạch ứng phó)" |
| Quy tắc Cổng 3 (p* ≈ 7%) | `C4_QuyetDinhCong3` | `CayQuyetDinh`, `HopDong` (trừ B14) | Đổi p (B14, ô nhập tay để Goal Seek) sang 0,05: phương án chọn G17 thành (a). Data > What-If Analysis > Goal Seek: Set cell G27, To value 0, By changing B14 → p ≈ 0,066 |
| Bảng 4.12 Bảng điều khiển đề xuất | `C4_DashboardDeXuat` | `NguoiDungDongThoi`, `ThamSo` | Đổi ngày trạng thái B4 sang 21/2/2013: SPI(t) và tỷ lệ yêu cầu chuyển đỏ. Nhập B46:E46 = 20, 25, 30, 35: chỉ số lỗi chuyển đỏ. Chỉ số "Rủi ro mức cao chưa có người phụ trách" không còn trong bảng của báo cáo, chỉ còn trong sheet |
| Bảng 4.16 Đối chiếu mười lĩnh vực | Văn bản tổng hợp | - | Không cần demo |
| Bảng 4.17 So sánh | `C4_SoSanh` (mỗi ô liên kết sheet tính ra nó; cột C, E, F ghi nguồn) | qua các sheet tính | Chọn ô C13, bấm Formulas > Trace Precedents |

### Chương 4, Mục 4.7 (phân tích tài liệu)

| Bảng / Hình | PT, sheet / view | Bảng DB | Thao tác demo |
|---|---|---|---|
| Bảng 4.13 Đối chiếu OIG | Văn bản | - | Không cần demo |
| Hình 4.3 Tài liệu tham chiếu | `C4_ThamChieu` (O5:O19: 79 mục, trung vị khoảng 2008; tuổi 7,5 và chỉ số Price 38,2% chỉ còn trong sheet), `C4_BieuDoDKTL` | `TaiLieuThamChieu`, `ThamChieuOpenAlex` | Chỉ các ô thống kê |
| Bảng 4.14 Bảy tài liệu | Văn bản | - | Không cần demo |
| Hình 4.4 Bài trích dẫn | `C4_TrichDan` (409 bài, cột T, AA), `C4_BieuDoDKTL` | `BaiTrichDan` | Chỉ đếm theo năm |
| Luật Bradford (không còn trong báo cáo) | `C4_Bradford` | `BaiTrichDan` | Chỉ ba vùng 27 / 109 / 130 nơi đăng, nếu được hỏi |
| Kiểm định χ² hướng × giai đoạn (báo cáo chỉ còn một câu kết quả ở Mục 4.7.3) | `C4_HuongGiaiDoan` (B14 χ² = 18,99; B16 p = 0,004; B19 V = 0,22) | `BaiTrichDan` | Chỉ CHISQ.TEST |
| Hình 4.5 Bản đồ đồng xuất hiện | VOS: `chu_de_map.txt` + `chu_de_network.txt` | - | Xem mục 2 |
| Hình 4.6 Mạng ghép cặp | VOS: `ghep_cap_map.txt` + `ghep_cap_network.txt` | - | Xem mục 2 |
| Bảng 4.15 Bảy bài tiêu biểu | `C4_TrichDan` (số lần được trích) | `BaiTrichDan` | Lọc theo tên tác giả |

## 2. Thao tác với công cụ chuyên dụng

**Access (lưu dữ liệu).** Mở `du-lieu/healthcare_gov.accdb`. Mỗi bảng có khóa chính và cột nguồn (`Nguon` hoặc `nguon`: trang OIG, báo cáo ASPE, mã giả định G). Ba truy vấn `q_RuiRoTrongMoHinh`, `q_MocTruocRaMat`, `q_GoiViecChuaHoanTat` chỉ lọc, không tính. Sửa một ô rồi rời dòng là Access tự lưu.

**Excel Refresh All (nạp dữ liệu).** Trong PT: Data > Refresh All (Ctrl+Alt+F5). 22 kết nối `Access_<Bảng>` dùng OLE DB `Microsoft.ACE.OLEDB.12.0` với đường dẫn tuyệt đối `C:\Esclipe_Web\Quan ly du an HTTT\cuoi-ky\du-lieu\healthcare_gov.accdb`; nếu chuyển thư mục, sửa Data Source trong Data > Queries & Connections > Properties > Definition.

**XLRisk (Monte Carlo).** Mở PT, add-in XLRisk đã được cài tại `%APPDATA%\Microsoft\AddIns\XLRisk.xlam` và tự bật khi mở Excel (nếu không thấy tab XLRisk: File > Options > Add-ins > Excel Add-ins > Go, tick XLRisk). Tham số mô phỏng ở sheet `XLRisk` (Simulation Settings: 20.000 lần lặp, seed 2013, Latin Hypercube). Một lượt 15 kịch bản mất khoảng 10 phút, nên khi demo trực tiếp nên đặt số lần lặp 1.000 rồi chạy (tab XLRisk > Simulate), sau đó chỉ kết quả mới và giải thích rằng kết quả chính thức 20.000 lần nằm ở `C4_MC_KetQua` và `C4_MC_TongHop`. Không lưu tệp sau khi chạy thử. Sheet `C4_MC_TongHop` mục 3 cho thấy từ khoảng 5.000 lần lặp P(kịp hạn) đã ổn định.

**Microsoft Project.** `healthcare_gov.mpp`: View > Tracking Gantt (42 công việc, hai đường cơ sở). `ke_hoach_de_xuat.mpp`: chọn view "Gantt đề xuất" (View > Other Views nếu không thấy), Format > Critical Tasks để tô đường găng, chỉ Cổng 3 ngày 3/9/2013 và thanh "Dự trữ tiến độ" 73 ngày.

**Excel Solver.** PT, sheet `C3_NenTienDo`: Data > Solver (mô hình đã lưu trong sheet: mục tiêu B15, biến F4:G12 và B16, 7 ràng buộc), chọn Simplex LP, Solve. Nếu hộp thoại Solver trống, nhập lại theo các ô trên rồi bấm Save Model.

**VOSviewer.** Mở VOSviewer 1.6.21 > File > Open > tab "VOSviewer files": Map file = `ket-qua/vosviewer/chu_de_map.txt`, Network file = `ket-qua/vosviewer/chu_de_network.txt` > OK. Chỉ 3 cụm (24, 21, 10 thuật ngữ), bật Overlay visualization theo năm. Làm lại với `ghep_cap_map.txt` và `ghep_cap_network.txt` (152 bài, 7 cụm). Muốn cho thấy phân cụm do VOSviewer tính, bấm Update Layout / Update Clustering ở tab Analysis.

## 3. Kịch bản demo 5–7 phút

1. **(0:00–0:40) Mở đầu: Access lưu, Excel tính.** Mở DB, chỉ danh sách 22 bảng và cột nguồn của bảng `CongViecWBS`. Mở PT, sheet `Muc luc`: mỗi sheet ghi bảng/hình của báo cáo và bảng Access mà nó đọc.
2. **(0:40–1:40) Chẩn đoán dự án gốc, sửa dữ liệu trong Access.** MPP gốc, Tracking Gantt: ra mắt đúng ngày nhưng các mốc thực chất trễ. Sang PT `C3_SPIt`: SPI(t) 0,63–0,92. **Sửa một số trong Access:** bảng `CongViecWBS`, dòng WBS 6.2 (Website hoạt động ổn định), đổi `BatDauThucTe` từ 01/12/2013 thành 15/01/2014, rời dòng. **Về Excel: Data > Refresh All → SPI(t) đổi**: `C3_SPIt` H4 từ 0,92 xuống 0,87, ô SPI(t) trên `C2_Dashboard` đổi theo, `Kiem tra` dòng 1 chuyển LỆCH. Sửa lại 01/12/2013 trong Access, Refresh All, mọi số trở về như báo cáo (`Kiem tra` B3 = 62/62). Chỉ thêm `C3_CPM` (đường găng F → G → H, kết thúc tháng 27,5).
3. **(1:40–2:40) Monte Carlo.** `C4_MC_TongHop`: kế hoạch gốc P(kịp hạn) < 0,01%, đề xuất 73,4%. Chạy XLRisk với 1.000 lần lặp để người xem thấy phân phối được tính lại.
4. **(2:40–3:30) Lịch đề xuất.** MPP đề xuất, view Gantt đề xuất, bật Critical Tasks: đường găng A → D → G → H, đệm 73 ngày, ba cổng. Chuyển PT `C4_DuPhong`: ngân sách 529,9 tính từ P80.
5. **(3:30–4:30) Cổng 3 và quyết định.** `C4_CongGoNoGo`: với trạng thái thực tế 9/2013, Cổng 3 là NO-GO. Sang `C4_QuyetDinhCong3`: EMV (a) −221, (b) −69, (c) −180; đổi p xuống 0,05 để thấy quyết định đổi, Goal Seek ra p* ≈ 0,07.
6. **(4:30–5:30) Kiểm soát.** `C4_DashboardDeXuat`: đổi ngày trạng thái sang 21/2/2013, SPI(t) mốc khóa yêu cầu chuyển đỏ (khớp ngày báo đỏ 19/2/2013 ở `C4_NguongEVM`, 223 ngày trước ra mắt). `C4_RACI`: đổi một ô để thấy kiểm tra "đúng một A".
7. **(5:30–6:30) Tổng kết và tài liệu.** `C4_SoSanh`: mọi số liên kết sheet tính ra nó; `Kiem tra`: 62 số của báo cáo đều OK. Nếu còn thời gian, mở VOSviewer với `chu_de_map.txt` để chỉ ba cụm chủ đề.

Sau buổi demo trả lại số trong Access (nếu đã sửa), Refresh All và đóng PT bằng "Don't Save" để giữ nguyên số liệu khớp báo cáo.
