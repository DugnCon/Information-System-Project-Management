# Dữ liệu mô phỏng 314 phiếu

Bài báo Kassem (2022) không công bố dữ liệu gốc. Thư mục này chứa 314 phiếu **giả lập**, sinh ra từ chính các con số bài báo đã in. Mục đích là để chạy lại đúng quy trình PLS-SEM của tác giả. Dữ liệu này **không** dùng để chứng minh bài báo đúng hay sai.

## Sinh lại dữ liệu

```bash
pip install -r requirements.txt
python src/mo_phong.py
```

Hạt giống ngẫu nhiên cố định `SEED = 2022` nên chạy lại cho ra **đúng các file hiện có**. Muốn thử bộ khác thì đổi `SEED` hoặc `N` ở đầu [src/mo_phong.py](../../src/mo_phong.py).

## Các file

| File | Nội dung |
|---|---|
| `tac_dong.csv` | 314 dòng; 51 câu rủi ro (điểm **tác động** 1–5) và 5 hậu quả EF1–EF5 |
| `xac_suat.csv` | 314 dòng; 51 câu rủi ro (điểm **xác suất** 1–5) |
| `muc_tieu.csv` | RII mục tiêu (tác động, xác suất) đã dùng để sinh từng câu |

## Số liệu đầu vào lấy từ bài báo

| Tham số | Lấy từ | Dùng để |
|---|---|---|
| Tương quan giữa 13 nhóm | Bảng 9 (phần dưới đường chéo) | Sinh điểm ẩn của 13 nhóm có quan hệ giống bài báo |
| Loading của 51 câu và 5 hậu quả | Bảng 8 | Quyết định mỗi câu gắn với nhóm chặt đến đâu |
| β nội bộ = 0,200; β bên ngoài = 0,673 | Bảng 11 | Sinh biến kết quả EF |
| RII tác động, xác suất của 10 rủi ro hàng đầu | Bảng 7 | Đặt mức điểm trung bình của 10 câu này |
| Điểm trung bình 5 hậu quả (3,917; 2,755; 2,755; 3,420; 2,975) | Mục 5.2 | Đặt mức điểm trung bình của EF1–EF5 |

## Cách sinh (5 bước)

1. **Điểm ẩn 13 nhóm.** Sinh 314 bộ số ngẫu nhiên theo phân phối chuẩn nhiều chiều, có ma trận tương quan đúng như Bảng 9 (đường chéo đặt bằng 1).
2. **Hai khối bậc 2.** Rủi ro nội bộ là trung bình 7 nhóm nội bộ, rủi ro bên ngoài là trung bình 6 nhóm bên ngoài, rồi chuẩn hóa.
3. **Biến kết quả EF.**
   - EF = 0,200 × nội bộ + 0,673 × bên ngoài + nhiễu.
   - Độ lớn nhiễu chọn sao cho R² lý thuyết ≈ 0,72 như bài báo. Với tương quan nội bộ – bên ngoài r = 0,840 suy ra từ Bảng 9: 0,200² + 0,673² + 2 × 0,200 × 0,673 × 0,840 = 0,719.
4. **Điểm từng câu hỏi.** Với câu có loading λ thuộc nhóm F:
   - z = λ × F + √(1 − λ²) × nhiễu, nên tương quan giữa câu và nhóm đúng bằng λ.
   - Điểm xác suất của cùng câu tương quan 0,5 với điểm tác động.
5. **Đổi sang thang Likert 1–5.**
   - Điểm = làm tròn(trung bình mục tiêu + 0,95 × z), chặn trong khoảng 1–5.
   - Trung bình mục tiêu = 5 × RII mục tiêu. Với 10 rủi ro hàng đầu, RII mục tiêu lấy từ Bảng 7. Với 41 câu còn lại, RII mục tiêu chọn ngẫu nhiên (tác động 0,55–0,72; xác suất 0,58–0,80; tích < 0,50) để các câu này không vượt top 10.

## Giới hạn

- Dữ liệu chỉ tái tạo **tương quan và mức điểm trung bình** mà bài báo đã in. Nó không phải câu trả lời thật của người khảo sát.
- Kết quả trên dữ liệu này trả lời câu hỏi: *"nếu số liệu bài báo đúng, quy trình chuẩn với 314 phiếu sẽ ra kết quả gì?"*
- Chuyển điểm liên tục sang thang 1–5 làm mất một phần thông tin. Vì vậy loading và R² tính lại thường **thấp hơn** số đầu vào một chút: R² mô phỏng là 0,581, bài báo là 0,720.

## Chạy lại các phân tích dùng dữ liệu này

```bash
python src/phan_tich_mo_phong.py 5000   # PLS-SEM, bootstrap 5000 lần -> results/mo-phong.md, results/tables/mp_*.csv
python src/thuc_nghiem.py 300           # đổi seed, đổi cỡ mẫu -> results/thuc-nghiem.md
python src/xuat_smartpls.py             # xuất CSV để chạy trên SmartPLS -> demo_smartpls/
```

Các kết quả chính đưa vào slide 18:
- Hệ số nhóm → khối có t = 25–44, cùng độ lớn với Bảng 11.
- Tổng hiệu ứng nhóm → thành công dự án là 0,03–0,12 (t = 4,6–7,8).
- Sai số chuẩn của hai đường khối → thành công ≈ 0,064.
- Q² lần lượt 0,345 / 0,567 / 0,505.
- HTMT có 3 cặp nhóm vượt 0,85.
