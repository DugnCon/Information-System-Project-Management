# Báo cáo cuối kỳ: phân tích dự án HealthCare.gov

## Cấu trúc

- `nguon/`: tài liệu gốc và `du_kien.md`.
  - Tài liệu gốc gồm OIG OEI-06-14-00350 và các báo cáo ASPE.
  - `du_kien.md` ghi các dữ kiện kèm số trang.
- `data/`: dữ liệu gõ lại từ nguồn.
  - Từ OIG và ASPE: `moc_thoi_gian.csv`, `hop_dong.csv`, `dang_ky.csv`.
  - Dữ liệu tài liệu từ Crossref và OpenAlex.
- `excel/`: các workbook tính toán. Mọi số tính ra đều là công thức Excel; ô nền vàng là số nhập từ nguồn hoặc giả định, có ghi trang hoặc mã G.
  - `tien-do-chi-phi.xlsx`: WBS, Gantt, độ trễ mốc, SPI(t), EVM, đường cơ sở chi phí, CPM, nén tiến độ (giải bằng Solver), số kênh truyền thông.
  - `rui-ro-quyet-dinh.xlsx`: ma trận rủi ro, cây quyết định EMV, Pareto, xương cá, bản đồ nhiệt các mốc, tổng hợp mười miền.
  - `dang-ky-tai-lieu.xlsx`: số đăng ký, hồi quy gián đoạn (LINEST), thống kê tài liệu tham chiếu và trích dẫn, luật Bradford, kiểm định chi bình phương.
  - `monte-carlo-riskyproject.xlsx`: tham số các kịch bản Monte Carlo và CPM tất định.
- `quan-ly-du-an/`:
  - `quan-ly-du-an.xlsx`: chín sản phẩm quản lý dự án và dashboard.
  - `healthcare_gov.mpp` (và bản `healthcare_gov.xml` cho ProjectLibre): lịch dự án lập trong Microsoft Project.
- `riskyproject/`: mô phỏng Monte Carlo bằng RiskyProject 8.
  - Hướng dẫn chạy: `HUONG_DAN.md`.
  - Tệp đầu vào: `dau-vao/`.
  - Kết quả: `ket-qua/`.
- `ket-qua/hinh/`: hình dùng trong báo cáo, xuất từ Excel, RiskyProject và VOSviewer.
- `ket-qua/vosviewer/`: tệp bản đồ VOSviewer.
- `report/`: mã LaTeX của báo cáo.

## Kiểm tra lại số liệu

Mở workbook tương ứng trong Excel; mọi ô tính toán hiển thị công thức.

Với nén tiến độ, mở add-in Solver và bấm Solve trên sheet `NenTienDo` của `tien-do-chi-phi.xlsx`.

## Biên dịch báo cáo

```
cd report
pdflatex main && biber main && pdflatex main && pdflatex main
```
