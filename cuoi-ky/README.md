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
  - `rui-ro-quyet-dinh.xlsx`: ma trận rủi ro, cây quyết định EMV, Pareto, xương cá, bản đồ nhiệt các mốc, tổng hợp mười lĩnh vực.
  - `dang-ky-tai-lieu.xlsx`: số đăng ký, hồi quy gián đoạn (LINEST), thống kê tài liệu tham chiếu và trích dẫn, luật Bradford, kiểm định chi bình phương.
  - `monte-carlo.xlsx`: mô phỏng Monte Carlo tiến độ bằng add-in XLRisk (35 kịch bản, 20.000 lần lặp mỗi kịch bản).
  - `ke-hoach-de-xuat.xlsx`: kế hoạch quản lý đề xuất: mốc lịch theo tháng, ngân sách có dự phòng rủi ro (từ P80 của mô phỏng) và dự phòng quản lý, ngưỡng cảnh báo SPI(t) áp lên số liệu thực tế.
- `quan-ly-du-an/`:
  - `quan-ly-du-an.xlsx`: chín sản phẩm quản lý dự án và dashboard.
  - `healthcare_gov.mpp` (và bản `healthcare_gov.xml` cho ProjectLibre): lịch dự án thực tế lập trong Microsoft Project.
  - `ke_hoach_de_xuat.mpp` (và bản `.xml`): lịch đề xuất với sáu biện pháp, ba cổng quyết định và đệm tiến độ.
- `ket-qua/hinh/`: hình dùng trong báo cáo, xuất từ Excel, MS Project và VOSviewer.
- `ket-qua/vosviewer/`: tệp bản đồ VOSviewer.
- `report/`: mã LaTeX của báo cáo.

## Kiểm tra lại số liệu

Mở workbook tương ứng trong Excel; mọi ô tính toán hiển thị công thức.

Với nén tiến độ, mở add-in Solver và bấm Solve trên sheet `NenTienDo` của `tien-do-chi-phi.xlsx`.

Với Monte Carlo, cài add-in XLRisk (miễn phí, mã nguồn mở: https://github.com/pyscripter/XLRisk), mở `monte-carlo.xlsx` và làm theo ghi chú ở sheet `Tong hop` (chạy lần lượt hai lượt mô phỏng). Kết quả lặp lại được khi chạy trong một phiên Excel mới.

## Biên dịch báo cáo

```
cd report
pdflatex main && biber main && pdflatex main && pdflatex main
```
