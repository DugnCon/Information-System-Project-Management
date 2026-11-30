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
  - Sheet `C1_` đến `C4_`: phân tích theo chương của báo cáo (WBS, Gantt, độ trễ, SPI(t), EVM, CPM, nén tiến độ bằng Solver, số kênh truyền thông, sổ rủi ro, cây quyết định, Pareto, xương cá, đăng ký, tài liệu, Monte Carlo bằng XLRisk, kế hoạch đề xuất).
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

Với nén tiến độ, mở add-in Solver và bấm Solve trên sheet `C3_NenTienDo` (mô hình đã lưu trong sheet).

Với Monte Carlo, cài add-in XLRisk (miễn phí, mã nguồn mở: https://github.com/pyscripter/XLRisk), thiết lập ở sheet `XLRisk`, kết quả 20.000 lần lặp đã lưu ở `C4_MC_KetQua` và `C4_MC_TongHop`. Kết quả lặp lại được khi chạy trong một phiên Excel mới.

## Biên dịch báo cáo

```
cd report
pdflatex main && biber main && pdflatex main && pdflatex main
```
