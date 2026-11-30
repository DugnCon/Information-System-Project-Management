# Báo cáo cuối kỳ: phân tích dự án HealthCare.gov

## Cấu trúc

- `nguon/`: tài liệu gốc và `du_kien.md`.
  - Tài liệu gốc gồm OIG OEI-06-14-00350 và các báo cáo ASPE.
  - `du_kien.md` ghi các dữ kiện kèm số trang.
- `data/`: dữ liệu gõ lại từ nguồn (CSV), đã nạp vào cơ sở dữ liệu Access.
  - Từ OIG và ASPE: `moc_thoi_gian.csv`, `hop_dong.csv`, `dang_ky.csv`.
  - Dữ liệu tài liệu từ Crossref và OpenAlex.
- `du-lieu/healthcare_gov.accdb`: Microsoft Access, công cụ **lưu** dữ liệu.
  - 22 bảng, mỗi bảng có khóa chính và cột nguồn (trang OIG, báo cáo ASPE hoặc mã giả định G): `MocThoiGian`, `HopDong`, `DangKy`, `RuiRo`, `BenLienQuan`, `CongViecWBS`, `PhatHienOIG`, `HoatDongPERT`, `SuKienRuiRo`, `BienPhap`, `GiaDinh`, `ThamSo`, `CayQuyetDinh`, `NenTienDo`, `NhanSu`, `KenhTruyenThong`, `NguonLuc`, `NguoiDungDongThoi`, `LichDeXuat`, `TaiLieuThamChieu`, `ThamChieuOpenAlex`, `BaiTrichDan`.
  - Ba truy vấn chỉ lọc dữ liệu (`q_...`), không tính toán.
- `excel/phan-tich.xlsx`: Microsoft Excel, công cụ **tính**. Một workbook duy nhất thay cho sáu workbook trước đây.
  - Sheet `Muc luc`: mọi sheet, nội dung, bảng/hình của báo cáo mà sheet tính ra, bảng Access mà sheet đọc.
  - Sheet `Huong dan`: Refresh All, chạy XLRisk, chạy Solver, ô còn nhập trong Excel.
  - Sheet `Kiem tra`: 62 số chính của báo cáo so với giá trị tính trong tệp (phải là 62/62).
  - Các sheet còn lại chia 4 phần, mỗi phần mở đầu bằng một sheet ngăn (danh sách sheet có liên kết) và có màu tab riêng:
    - Phần A, dự án của họ (`A0_DuAnCuaHo`, `A1_` đến `A33_`, tab xanh dương): phân tích dự án HealthCare.gov thực tế theo chương 1–3 (mốc, điều lệ, các bên, WBS, Gantt, độ trễ, chi phí, nguồn lực, sổ rủi ro, truyền thông, dashboard, giả định, SPI(t), CPM, EVM, nén tiến độ bằng Solver, số kênh truyền thông, cây quyết định, Pareto, xương cá, đăng ký, tổng hợp lĩnh vực) và `A18_MonteCarloGoc` (kết quả Monte Carlo của kế hoạch gốc).
    - Phần B, phương án của mình (`B0_PhuongAnCuaMinh`, `B1_` đến `B22_` và `XLRisk`, tab xanh lá): kế hoạch quản lý đề xuất theo chương 4 (điều hành, RACI, phạm vi hai đợt, lịch, dự phòng, ngưỡng EVM, cổng go/no-go, top 5 rủi ro, Cổng 3, dashboard đề xuất, so sánh); `B5_` đến `B13_` và `XLRisk` là mô hình Monte Carlo chung (chạy cả gốc và đề xuất), `B14_MonteCarloDeXuat` là kết quả của phương án đề xuất.
    - Phần C, tài liệu (`C0_TaiLieu`, `C1_` đến `C7_`, tab cam): từ khóa, tài liệu tham chiếu, bài trích dẫn, Bradford, kiểm định chi bình phương.
    - Phần D, dữ liệu (`D0_DuLieu`, tab xám): các sheet `DL_` bên dưới.
  - Sheet `DL_`: 22 bảng Excel nạp từ Access qua kết nối OLE DB (`Access_<Bảng>`). Ô đầu vào của các sheet phân tích là công thức tới các bảng này, nên sửa số trong Access rồi Data > Refresh All thì mọi kết quả tính lại.
- `quan-ly-du-an/`:
  - `healthcare_gov.mpp` (và bản `healthcare_gov.xml` cho ProjectLibre): lịch dự án thực tế lập trong Microsoft Project.
  - `ke_hoach_de_xuat.mpp` (và bản `.xml`): lịch đề xuất với sáu biện pháp, ba cổng quyết định và đệm tiến độ.
- `ket-qua/hinh/`: hình dùng trong báo cáo, xuất từ Excel, MS Project và VOSviewer.
- `ket-qua/vosviewer/`: tệp bản đồ VOSviewer.
- `report/`: mã LaTeX của báo cáo.

## Kiểm tra lại số liệu

1. Mở `excel/phan-tich.xlsx`, Data > Refresh All để nạp lại dữ liệu từ `du-lieu/healthcare_gov.accdb`.
2. Mở sheet `Kiem tra`: ô B3 phải là 62/62.

Kết nối dùng đường dẫn tuyệt đối tới `C:\Esclipe_Web\Quan ly du an HTTT\cuoi-ky\du-lieu\healthcare_gov.accdb`. Nếu chuyển thư mục, sửa Data Source trong Data > Queries & Connections > Properties > Definition của từng kết nối. Khi không có Access, tệp vẫn mở được với dữ liệu lần nạp cuối.

Với nén tiến độ, mở add-in Solver và bấm Solve trên sheet `A25_NenTienDo` (mô hình đã lưu trong sheet).

Với Monte Carlo, cài add-in XLRisk (miễn phí, mã nguồn mở: https://github.com/pyscripter/XLRisk), thiết lập ở sheet `XLRisk`, kết quả 20.000 lần lặp đã lưu ở `B10_MC_KetQua` và `B11_MC_TongHop`. Kết quả lặp lại được khi chạy trong một phiên Excel mới.

## Biên dịch báo cáo

```
cd report
pdflatex main && biber main && pdflatex main && pdflatex main
```
