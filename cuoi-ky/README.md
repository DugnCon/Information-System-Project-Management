# Báo cáo cuối kỳ: phân tích dự án HealthCare.gov

## Thư mục

- `nguon/`: tài liệu gốc (OIG OEI-06-14-00350, báo cáo ASPE) và `du_kien.md`.
- `data/`: dữ liệu gõ lại từ nguồn (CSV).
- `du-lieu/healthcare_gov.accdb`: Access, nơi lưu dữ liệu.
- `excel/phan-tich.xlsx`: Excel, nơi tính toán.
- `quan-ly-du-an/`: lịch MS Project `healthcare_gov.mpp` (thực tế) và `ke_hoach_de_xuat.mpp` (đề xuất).
- `ket-qua/hinh/`: hình trong báo cáo.
- `report/`: mã LaTeX của báo cáo.

## Access

22 bảng, mỗi bảng có khóa chính và cột nguồn (trang OIG, báo cáo ASPE hoặc mã giả định G):
`MocThoiGian`, `HopDong`, `DangKy`, `RuiRo`, `BenLienQuan`, `CongViecWBS`, `PhatHienOIG`, `HoatDongPERT`, `SuKienRuiRo`, `BienPhap`, `GiaDinh`, `ThamSo`, `CayQuyetDinh`, `NenTienDo`, `NguonLuc`, `NhanSu`, `KenhTruyenThong`, `NguoiDungDongThoi`, `LichDeXuat`, `TaiLieuThamChieu`, `ThamChieuOpenAlex`, `BaiTrichDan`. Ba truy vấn `q_...` chỉ lọc. Bảng `ThamChieuOpenAlex` không còn dùng trong Excel.

## Excel

- `Muc luc`: mỗi sheet dùng cho bảng/hình nào và lấy dữ liệu từ đâu.
- `Huong dan`: Refresh All, XLRisk, Solver, Goal Seek.
- `Kiem tra`: các số chính của báo cáo so với số trong tệp.
- `A1_`–`A33_` (tab xanh dương): dự án của họ, chương 1–3.
- `B2_`–`B22_` và `XLRisk` (tab xanh lá): phương án đề xuất, chương 4.
- `C2_`–`C7_` (tab cam): tài liệu.
- `DL_` (tab xám): bảng nạp từ Access qua kết nối `Access_<Bảng>`.

Dòng 1–2 của mỗi sheet tính ghi "Dữ liệu: ..." và "Dùng cho: Bảng/Hình ...".

## Kiểm tra lại số liệu

1. Mở `excel/phan-tich.xlsx`, bấm Data > Refresh All.
2. Sheet `Kiem tra`: ô B3 phải là 59/59.

Kết nối dùng đường dẫn `C:\Esclipe_Web\Quan ly du an HTTT\cuoi-ky\du-lieu\healthcare_gov.accdb`. Nếu chuyển thư mục, sửa Data Source trong Data > Queries & Connections > Properties.

Solver: sheet `A25_NenTienDo`, Data > Solver > Solve. Monte Carlo: add-in XLRisk (https://github.com/pyscripter/XLRisk), sheet `XLRisk`; kết quả 20.000 lần lặp lưu ở `B10_MC_KetQua`, `B11_MC_TongHop`.

## Biên dịch báo cáo

```
cd report
pdflatex main && biber main && pdflatex main && pdflatex main
```
