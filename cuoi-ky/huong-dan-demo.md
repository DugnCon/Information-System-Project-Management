# Hướng dẫn demo

Access lưu dữ liệu, Excel tính. Đường dẫn tính từ `cuoi-ky/`.

- DB: `du-lieu/healthcare_gov.accdb` (11 bảng dữ liệu dự án: `MocThoiGian`, `HopDong`, `DangKy`, `RuiRo`, `BenLienQuan`, `CongViecWBS`, `PhatHienOIG`, `NguonLuc`, `TaiLieuThamChieu`, `BaiTrichDan`, `SoLieuGAO`).
- T1: `excel/1-du-an-cua-ho.xlsx` (dự án của họ, sheet `A…`, chương 1–3).
- T2: `excel/2-phuong-an-cua-minh.xlsx` (phương án đề xuất, sheet `B…`, Monte Carlo, XLRisk, chương 4).
- T3: `excel/3-tai-lieu.xlsx` (tài liệu, sheet `C…`).
- Mỗi tệp có `Muc luc`, `Huong dan`, `Kiem tra` riêng và kết nối riêng tới DB; không tệp nào liên kết sang tệp khác.
- MPP gốc: `quan-ly-du-an/healthcare_gov.mpp`. MPP đề xuất: `quan-ly-du-an/ke_hoach_de_xuat.mpp`.

Luồng dữ liệu: bảng DB → kết nối `Access_<Bảng>` → bảng ở sheet `DL_<Bảng>` → sheet tính. Sửa số trong DB, về tệp Excel bấm Data > Refresh All. Tham số mô hình (`GiaDinh`, `ThamSo`, `HoatDongPERT`, `SuKienRuiRo`, `BienPhap`, `CayQuyetDinh`, `NenTienDo`, `LichDeXuat`) không ở DB mà ở sheet `TS_<Bảng>` của từng tệp Excel: "Đổi `ThamSo.EVpt`" nghĩa là sửa cột `GiaTri` dòng `EVpt` ở sheet `TS_ThamSo`, không cần Refresh. Ô vàng là số nhập tay. Sau khi thử, trả lại số cũ và đóng tệp bằng "Don't Save".

## 1. Bảng, hình và sheet

| Bảng / Hình | Sheet (A: T1, B: T2, C: T3) | Bảng DB hoặc `TS_` | Thử khi demo |
|---|---|---|---|
| Bảng 1.2 | `A1_MocThoiGian` | `MocThoiGian` | |
| Bảng 2.1 | `A2_DieuLe` | - | |
| Bảng 2.2, Hình 2.1 | `A3_CacBen` | `BenLienQuan`, `ThamSo` | Đổi `QuyenLuc` một bên từ 2 lên 4, Refresh All |
| Bảng 2.3, Hình 2.2 | `A4_WBS` | `CongViecWBS` | |
| Hình 2.3 | MPP gốc, Tracking Gantt | - | |
| Bảng 2.4 | `A7_DoTreMoc` | `CongViecWBS` | Đổi ngày thực tế một mốc, Refresh All |
| Bảng 2.5, Hình 2.4 | `A8_ChiPhi`, `A19_EVM` | `HopDong`, `ThamSo` | Đổi `ThamSo.EVpt`, xem điểm EV |
| Bảng 2.6 | `A9_NguonLuc` | `NguonLuc`, `ThamSo` | |
| Bảng 2.7, Hình 2.5 | `A10_SoRuiRo` | `RuiRo`, `ThamSo` | Đổi `P` của R16 từ 2 lên 4 |
| Bảng 2.8 | `A12_TruyenThong` | - | |
| Hình 2.6 | `A13_Dashboard` | qua các sheet tính | Bảng trạng thái tại ngày dữ liệu 1/10/2013: cột Trạng thái Xanh/Vàng/Đỏ so thực tế với mục tiêu và ngưỡng vàng (cột L); cột "Lấy từ ô" chỉ ô nguồn |
| Bảng 3.1 | `A14_GiaDinh` | `GiaDinh` | |
| Bảng 3.2 | `A16_SPIt` | `CongViecWBS` | Xem mục 3, bước 3 |
| Bảng 3.3 | `A18a_MC_DauVao`, `A17_CPM` | `HoatDongPERT` | Đổi `m` của F từ 10,5 xuống 9 |
| Bảng 3.4 | `A18a_MC_DauVao` | `SuKienRuiRo` | |
| Hình 3.1 | `A18_MonteCarloGoc` (dữ liệu `A18b_MC_TongHop`, `A18c_MC_LanLap`: kết quả XLRisk 20.000 lần, chép từ T2) | - | |
| Hình 3.3 | `A8_ChiPhi` | `HopDong` | |
| Bảng 3.5 | `A19_EVM` | `ThamSo`, `HopDong` | Đổi `ThamSo.ACpt` |
| Hình 3.4, Bảng A.1 | `A23_XuongCa` (dữ liệu `A22_NguyenNhanOIG`) | `PhatHienOIG` | |
| Hình 3.5 | `A24_Pareto` | `PhatHienOIG`, `ThamSo` | Đổi `ThamSo.NguongPareto` |
| Bảng 3.8 | `A25_NenTienDo` | `NenTienDo`, `ThamSo` | Đặt B21 = 1, 2, 3, chạy Solver |
| Hình 3.7 | `A26_KenhTruyenThong` | `ThamSo` | Đổi `ThamSo.DieuThem_OIS` |
| Bảng 3.9, Hình 3.8 | `A27_CayQuyetDinh`, `A28_SoDoCay` | `CayQuyetDinh`, `HopDong` | Đổi `CayQuyetDinh.K` |
| Hình 3.9, Bảng 3.10 | `A29_DangKy` | `DangKy`, `ThamSo` | |
| Bảng 3.11 | `A33_TongHopLinhVuc` | qua sheet tính | |
| - | `A34_DoiChieuGAO`: đối chiếu kế hoạch GAO với giả định báo cáo và thực tế; số liệu chất lượng, tải | `SoLieuGAO`, `CongViecWBS`, `ThamSo` | |
| Bảng 4.2 | `B2_DieuHanh` | - | |
| Bảng 4.3 | `B3_RACI` | - | Đổi C6 từ A sang R: ô kết luận báo Lỗi |
| Bảng 4.4 | `B4_PhamVi2Dot` | - | |
| Bảng 4.5 | `B6_MC_BienPhap`, `B7_MC_KichBan` | `BienPhap` | |
| Bảng 4.6, Hình 4.1 | `B5_XLRisk_DonGian`, `B5b_KetQua_XLRisk` | `HoatDongPERT`, `SuKienRuiRo`, `BienPhap` | Chạy XLRisk (mục 2) |
| Bảng 4.6, 4.7, Hình 4.1 | `B10_MC_KetQua`, `B11_MC_TongHop`, `B12_MC_BieuDo` | qua mô hình | |
| Bảng 4.8, Hình 4.2 | `B14_CPM`, `B15_Lich`; MPP đề xuất | `BienPhap`, `LichDeXuat` | |
| Bảng 4.9 | `B16_DuPhong` | `HopDong`, `ThamSo` | Đổi `ThamSo.DuPhongQL` |
| Bảng 4.10 | `B17_NguongEVM` | `ThamSo`, `CongViecWBS` | Đổi `ThamSo.NguongDo`; bảng độ nhạy ngày báo đỏ theo G1 ở A20:F25 (G1 sớm/muộn 3 tháng: báo đỏ 9/11/2012 và 30/5/2013) |
| Bảng 4.11 | `B18_CongGoNoGo` | - | Đổi D11:D15 sang "Đạt" |
| Bảng 4.12 | `B19_RuiRoTop5` | `RuiRo` | Đặt P, I của R04 bằng 5 |
| Bảng 4.13 | `B21_DashboardDeXuat` | `ThamSo` | Đổi ngày trạng thái B4 sang 21/2/2013 |
| Bảng 4.15 | `B22_SoSanh` | qua sheet tính | Formulas > Trace Precedents |
| Hình 4.4 | `C3_ThamChieu`, `C7_BieuDoTaiLieu` | `TaiLieuThamChieu` | |
| Hình 4.5 | `C4_TrichDan`, `C7_BieuDoTaiLieu` | `BaiTrichDan` | |

Bảng 1.1, 3.6, 3.7, 4.1, 4.14, 4.16 là văn bản, không có sheet. Hình 1.1, 1.2 là sơ đồ; Hình 3.2, 3.6, 3.10, 3.11 và 4.3 là hình gốc của OIG; các hình này không có sheet.

## 2. Công cụ

- **Refresh All:** trong từng tệp, Data > Refresh All (Ctrl+Alt+F5).
- **XLRisk (T2):** mô hình chạy bằng Simulate là sheet `B5_XLRisk_DonGian` (ô cam = hàm Risk, ô xanh = 4 đầu ra). Khi demo đặt Iterations = 1.000 (ô trên ribbon XLRisk); bản lưu 2.000 lần ở `B5b_KetQua_XLRisk` (số báo cáo 20.000 lần ở `B10_MC_KetQua`). Số liệu độ nhạy (Bảng 4.7) lưu ở `B11_MC_TongHop`. Không lưu tệp sau khi chạy thử.
- Trước khi demo XLRisk: mở Excel, kiểm tra tab XLRisk đã hiện (nếu không, File > Options > Add-ins), rồi mới tính lại file 2.
- **Solver (T1):** sheet `A25_NenTienDo`, Data > Solver > Solve (Simplex LP).
- **Goal Seek (T2):** sheet `B20_QuyetDinhCong3`, Set cell G27 = 0, By changing B14 (p* ≈ 0,066).
- **MS Project:** MPP gốc: View > Tracking Gantt. MPP đề xuất: view "Gantt đề xuất", Format > Critical Tasks.

## 3. Kịch bản 5–7 phút

1. Mở DB (11 bảng, cột `Nguon`) và T1 (`Muc luc`).
2. MPP gốc, Tracking Gantt: ra mắt đúng ngày nhưng các mốc trễ.
3. Sửa DB: bảng `CongViecWBS`, WBS 6.2, `BatDauThucTe` 01/12/2013 → 15/01/2014. T1: Refresh All, `A16_SPIt` H5 từ 0,92 xuống 0,87, `A13_Dashboard` (ngày dữ liệu 1/10/2013) dòng SPI(t) chuyển từ Vàng sang Đỏ, `Kiem tra` báo LỆCH. Trả lại ngày cũ, Refresh All.
4. `A18_MonteCarloGoc`: P(kịp hạn) < 0,01%, P80 20/5/2014.
5. `A25_NenTienDo` (Solver), `A26_KenhTruyenThong`, `A27_CayQuyetDinh`.
6. T2: `B2_DieuHanh`, `B3_RACI`, `B4_PhamVi2Dot`. Monte Carlo: mở `B5_XLRisk_DonGian`, chỉ ô cam (vd. B28 `=RiskPert(E9,F9,G9)`, B39 `=RiskBernoulli(D21)`), đặt Iterations = 1000 trên ribbon XLRisk, bấm Simulate (khoảng 30 giây). Sheet `Risk Results n` mới mở ra: xem histogram "Output Distributions" và bảng Simulation Statistics, Mean của "Kịp hạn gốc" ≈ 0, của "Kịp hạn đề xuất" ≈ 0,73 = P(kịp hạn). So với mục 5 của `B5_XLRisk_DonGian` (bản lưu 2.000 lần: 73,6%; báo cáo 20.000 lần: 73,4%). Xóa sheet `Risk Results n` hoặc đóng không lưu.
7. MPP đề xuất: đường găng, đệm 73 ngày, ba cổng. `B16_DuPhong`: 529,9 triệu USD. `B17_NguongEVM`: mốc khóa yêu cầu báo đỏ 19/2/2013; bảng độ nhạy theo G1 (A20:F25) cho thấy báo đỏ vẫn đến trước ngày chốt thực tế 30/6/2013.
8. `B18_CongGoNoGo`, `B20_QuyetDinhCong3` (Goal Seek), `B21_DashboardDeXuat` (đổi ngày trạng thái).
9. `B22_SoSanh` và `Kiem tra` của từng tệp (B3: T1 48/48, T2 14/14, T3 3/3).
