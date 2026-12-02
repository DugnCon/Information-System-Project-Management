# Báo cáo cuối kỳ: phân tích dự án HealthCare.gov

## Thư mục

- `nguon/`: tài liệu gốc (OIG OEI-06-14-00350, báo cáo ASPE) và `du_kien.md`.
- `du-lieu/healthcare_gov.accdb`: Access, nơi lưu dữ liệu.
- `excel/`: Excel, nơi tính toán, ba tệp (xem mục Excel).
- `excel/google-sheets/`: bản để đăng Google Sheets của ba tệp trên; số liệu đã chuyển thành giá trị, mô phỏng và Solver chạy ở bản Excel.
- `quan-ly-du-an/`: lịch MS Project `healthcare_gov.mpp` (thực tế) và `ke_hoach_de_xuat.mpp` (đề xuất).
- `ket-qua/hinh/`: hình trong báo cáo.
- `report/`: mã LaTeX của báo cáo.
- `slides/`: slide thuyết trình (PPTX, PDF).
- `huong-dan-demo.md`: các bước demo.

## Access

11 bảng, chỉ chứa dữ liệu dự án lấy từ nguồn (OIG, ASPE, GAO, điều trần Quốc hội, Crossref/OpenAlex) và đánh giá của báo cáo; mỗi bảng có khóa chính và một cột `Nguon` (ví dụ `OIG tr.42`, `ASPE 3/2014 tr.3`):
`MocThoiGian`, `HopDong`, `DangKy`, `RuiRo`, `BenLienQuan`, `CongViecWBS`, `PhatHienOIG`, `NguonLuc`, `TaiLieuThamChieu`, `BaiTrichDan`, `SoLieuGAO` (số liệu kế hoạch, chi phí, chất lượng từ GAO-14-694, GAO-15-238 và các phiên điều trần 2013).

Tham số mô hình (`GiaDinh`, `ThamSo`, `HoatDongPERT`, `SuKienRuiRo`, `BienPhap`, `CayQuyetDinh`, `NenTienDo`, `LichDeXuat`) không phải dữ liệu dự án nên không lưu ở Access mà nhập tay ở các sheet `TS_` trong Excel.

## Excel

| Tệp | Nội dung | Sheet |
|---|---|---|
| `1-du-an-cua-ho.xlsx` | dự án của họ, chương 1–3 | `A1_`–`A34_`; `A18a`–`A18c` là đầu vào và kết quả Monte Carlo của kế hoạch gốc |
| `2-phuong-an-cua-minh.xlsx` | phương án đề xuất, chương 4 | `B1_ThamSo`, `B2_`–`B22_` (gồm `B14_CPM`), `B5_XLRisk_DonGian`, `B5b_KetQua_XLRisk`, `XLRisk` |
| `3-tai-lieu.xlsx` | tài liệu tham chiếu, bài trích dẫn | `C2_`–`C7_` |

Mỗi tệp có:

- `Muc luc`: sheet, bảng/hình dùng, dữ liệu lấy từ đâu.
- `Huong dan`: các bước dùng tệp.
- `Kiem tra`: số của báo cáo trong tệp đó so với số tính được.
- `DL_`: bảng nạp từ Access qua kết nối `Access_<Bảng>` của chính tệp đó.
- `TS_`: bảng tham số mô hình nhập tay (ô vàng), tên bảng `tbl<Bảng>` giữ như cũ. Tệp 1: `TS_GiaDinh`, `TS_HoatDongPERT`, `TS_SuKienRuiRo`, `TS_BienPhap`, `TS_ThamSo`, `TS_CayQuyetDinh`, `TS_NenTienDo`; tệp 2: `TS_HoatDongPERT`, `TS_SuKienRuiRo`, `TS_BienPhap`, `TS_ThamSo`, `TS_CayQuyetDinh`, `TS_LichDeXuat`; tệp 3: `TS_ThamSo`. Mỗi tệp giữ bản riêng, sửa tham số thì sửa ở từng tệp.

Không tệp nào liên kết công thức sang tệp khác. Dòng 1–2 của mỗi sheet tính ghi "Dữ liệu: ..." và "Dùng cho: Bảng/Hình ...". Ô vàng nhạt là số nhập tay.

## Kiểm tra lại số liệu

1. Mở từng tệp trong `excel/`, bấm Data > Refresh All.
2. Sheet `Kiem tra`, ô B3: tệp 1 là 47/47, tệp 2 là 14/14, tệp 3 là 3/3.

Kết nối dùng đường dẫn `C:\Esclipe_Web\Quan ly du an HTTT\cuoi-ky\du-lieu\healthcare_gov.accdb`. Nếu chuyển thư mục, sửa Data Source trong Data > Queries & Connections > Properties.

Solver (tệp 1): sheet `A25_NenTienDo`, Data > Solver > Solve. Goal Seek (tệp 2): sheet `B20_QuyetDinhCong3`. Monte Carlo (tệp 2): add-in XLRisk (https://github.com/pyscripter/XLRisk), mô hình `B5_XLRisk_DonGian`, thiết lập ở sheet `XLRisk`; kết quả 20.000 lần lặp lưu ở `B10_MC_KetQua`, `B11_MC_TongHop`, `B13_MC_LanLap`. Tệp 1 giữ bản chép giá trị của kết quả kế hoạch gốc ở `A18b_MC_TongHop`, `A18c_MC_LanLap`.

## Biên dịch báo cáo

```
cd report
pdflatex main && biber main && pdflatex main && pdflatex main
```
