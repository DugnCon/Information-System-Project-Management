# Báo cáo cuối kỳ: phân tích dự án HealthCare.gov

## Cấu trúc

- `nguon/`: tài liệu gốc (OIG OEI-06-14-00350, báo cáo ASPE) và `du_kien.md` (dữ kiện kèm trang).
- `data/`: dữ liệu gõ lại từ nguồn (`moc_thoi_gian.csv`, `hop_dong.csv`, `dang_ky.csv`, dữ liệu trích dẫn).
- `src/`: script phân tích.
- `ket-qua/bang/`, `ket-qua/hinh/`: bảng CSV và hình PNG (dpi 200) do script sinh ra.
- `quan-ly-du-an/`: `healthcare_gov.xml` (MS Project XML, mở được bằng MS Project, ProjectLibre, RiskyProject) và `quan-ly-du-an.xlsx`.
- `report/`: mã LaTeX của báo cáo.

## Chạy lại

```
pip install numpy pandas scipy matplotlib openpyxl
python src/chay_tat_ca.py
```

`chay_tat_ca.py` chạy theo thứ tự: `tien_do.py` → `mo_phong_tien_do.py` → `chi_phi.py` → `rui_ro.py` → `cac_ben.py` → `ket_qua.py` → `excel_qlda.py`. Có thể chạy riêng từng script theo đúng thứ tự đó (`ket_qua.py` và `excel_qlda.py` đọc bảng do các script trước sinh ra). Mô phỏng Monte Carlo dùng seed cố định 2013 nên kết quả lặp lại được. Trên Windows nên đặt `PYTHONIOENCODING=utf-8` để in tiếng Việt ra console.

Phân tích tài liệu (chương 4): `python src/phan_tich_tai_lieu.py`.

## Biên dịch báo cáo

```
cd report
pdflatex main && biber main && pdflatex main && pdflatex main
```

## Giả định

Mọi số do báo cáo ước lượng (không có trong nguồn) được ghi trong bảng giả định G1–G12 (`ket-qua/bang/gia_dinh.csv`, sheet "Gia dinh" của file Excel, Bảng 3.3 của báo cáo).
