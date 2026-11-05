# Chạy lại mô hình trên SmartPLS 4

Thư mục có hai file dữ liệu, đã sẵn sàng để nhập vào SmartPLS:

| File | Số phiếu | Nội dung |
|---|---|---|
| `aceh_68_phieu.csv` | 68 | Dữ liệu thật Aceh (Rauzana, 2021), đã bỏ 5 câu loading thấp (X8.1, X10.6, X6.1, X9.2, X9.6) |
| `mo_phong_314_phieu.csv` | 314 | Dữ liệu mô phỏng theo tham số bài báo Kassem (điểm tác động), đã bỏ EF3 như tác giả |

Các cột có tiền tố `INT_` và `EXT_` là bản sao của câu hỏi, dùng để dựng biến bậc 2 theo cách **lặp chỉ báo**:
- `INT_...`: toàn bộ câu hỏi của các nhóm nội bộ.
- `EXT_...`: toàn bộ câu hỏi của các nhóm bên ngoài.

## 1. Tạo dự án và nhập dữ liệu

1. Mở SmartPLS 4 và chọn **New project**, đặt tên, ví dụ `Aceh`.
2. Nhập dữ liệu: kéo thả file CSV vào cửa sổ dự án, hoặc bấm **Import data file**.
3. Kiểm tra dữ liệu: dấu phân cách là dấu phẩy, không có giá trị thiếu, có 68 dòng (hoặc 314 dòng).

## 2. Vẽ mô hình

1. Bấm **Create model**, chọn **PLS-SEM**.
2. Dùng công cụ **Latent variable** để thêm các biến (vòng tròn), rồi đổi tên.
3. Gán câu hỏi: ở khung **Indicators**, chọn các cột rồi kéo thả vào biến tương ứng.
4. Dùng công cụ **Connect** để vẽ mũi tên theo bảng dưới.

### Mô hình Aceh

| Biến | Câu hỏi gán vào |
|---|---|
| X1, X2, X3, X5, X6, X7, X10 (nội bộ) | Các cột `X1.x`, `X2.x`… của nhóm đó |
| X4, X8, X9 (bên ngoài) | Các cột `X4.x`, `X8.x`, `X9.x` |
| INT | Toàn bộ 41 cột `INT_...` |
| EXT | Toàn bộ 14 cột `EXT_...` |
| Y | Y1, Y2, Y3, Y4 |

Mũi tên: X1, X2, X3, X5, X6, X7, X10 → INT; X4, X8, X9 → EXT; INT → Y; EXT → Y.

### Mô hình mô phỏng (giống Kassem)

| Biến | Câu hỏi gán vào |
|---|---|
| CL, CO, CN, FD, TC, RM, MR | CL1–CL6, CO1–CO3, … |
| EC, PO, LP, EN, SE, FM | EC1–EC4, PO1–PO4, … |
| INT | Toàn bộ 31 cột `INT_...` |
| EXT | Toàn bộ 20 cột `EXT_...` |
| EF | EF1, EF2, EF4, EF5 |

Mũi tên: 7 nhóm nội bộ → INT; 6 nhóm bên ngoài → EXT; INT → EF; EXT → EF.

## 3. Chạy PLS-SEM

**Calculate → PLS-SEM algorithm**, đặt như sau (thường là mặc định):
- Weighting scheme: **Path**
- Maximum iterations: 3000
- Stop criterion: 10⁻⁷
- Initial weights: 1.0

Xem các bảng kết quả:
- **Path coefficients:** β.
- **R-square:** R².
- **Construct reliability and validity:** α, CR, AVE.
- **Discriminant validity:** Fornell–Larcker, HTMT.
- **f-square:** f².

## 4. Chạy bootstrap

**Calculate → Bootstrapping**, đặt:
- Subsamples: **5000**
- Kiểm định hai phía (two-tailed), mức ý nghĩa 0,05

Xem bảng **Path coefficients**, các cột Original sample (β), Standard deviation (SE), T statistics, P values. Bootstrap rút mẫu ngẫu nhiên, nên SE và t lệch nhẹ so với bảng dưới là bình thường.

Lưu ý: SmartPLS 4 có thể không còn mục Blindfolding (Q²) như SmartPLS 3. Thay vào đó dùng **PLSpredict**.

## 5. Kết quả để đối chiếu (từ chương trình Python)

### Aceh

| Đường | β | SE | t |
|---|---|---|---|
| INT → Y | 0,432 | 0,173 | 2,50 |
| EXT → Y | 0,448 | 0,147 | 3,06 |
| X1 → INT | 0,630 | | |
| X5 → INT | 0,464 | | |
| X7 → INT | 0,362 | | |
| X8 → EXT | 0,804 | | |
| X9 → EXT | 0,359 | | |
| X4 → EXT | 0,285 | | |

R²(Y) = 0,432. R²(INT), R²(EXT) gần bằng 1, do dùng cách lặp chỉ báo.

### Mô phỏng 314 phiếu

| Đường | β | SE | t |
|---|---|---|---|
| INT → EF | 0,302 | 0,064 | 4,7 |
| EXT → EF | 0,492 | 0,064 | 7,7 |
| CL, CO, CN, FD, TC, RM, MR → INT | 0,174; 0,131; 0,107; 0,203; 0,148; 0,181; 0,219 | 0,004–0,007 | 25–42 |
| EC, PO, LP, EN, SE, FM → EXT | 0,237; 0,234; 0,168; 0,173; 0,172; 0,165 | 0,004–0,006 | 33–44 |

R²(EF) = 0,581.
