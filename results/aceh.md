# Áp dụng quy trình của Kassem (2022) trên dữ liệu thật: chậm trễ dự án xây dựng ở Aceh

File này do `src/du_lieu_that_aceh.py` sinh ra. Dữ liệu: Rauzana (2021), Mendeley Data, doi:10.17632/2wckhrzz5j.1, CC BY 4.0. n = 68 nhà thầu, 60 yếu tố, 10 nhóm, biến kết quả Y (4 câu). Các bước làm theo đúng thứ tự trong bài báo: (1) thống kê mô tả và Cronbach's α, (2) RII, (3) ma trận xác suất – tác động, (4) PLS-SEM theo Bảng 3 của bài báo, bootstrapping 5000 lần.

## Bước 1. Thống kê mô tả và độ tin cậy Cronbach's α

Mười yếu tố có điểm trung bình cao nhất (thang 1–5):

|      | yeu_to                                      | nhom      |   trung_binh |   do_lech_chuan |   hang |
|:-----|:--------------------------------------------|:----------|-------------:|----------------:|-------:|
| X8.5 | Chậm phê duyệt ngân sách                    | Chính trị |        4.809 |           0.396 |      1 |
| X3.2 | Chủ đầu tư chậm thanh toán                  | Tài chính |        4.691 |           0.465 |      2 |
| X8.6 | Tổ chức quần chúng phản đối vì lợi ích nhóm | Chính trị |        4.676 |           0.471 |      3 |
| X3.1 | Tình hình tài chính kém khi thi công        | Tài chính |        4.662 |           0.477 |      4 |
| X3.4 | Chi phí vận hành, quản lý của nhà thầu cao  | Tài chính |        4.662 |           0.477 |      4 |
| X6.3 | Lỗi thiết kế của đơn vị lập kế hoạch        | Thực hiện |        4.632 |           0.571 |      6 |
| X8.3 | Ý kiến cơ quan khác làm thay đổi thiết kế   | Chính trị |        4.603 |           0.493 |      7 |
| X2.1 | Thiết bị hỏng                               | Thiết bị  |        4.588 |           0.525 |      8 |
| X6.4 | Phát sinh khối lượng                        | Thực hiện |        4.588 |           0.579 |      8 |
| X1.4 | Vật tư hư hỏng khi lưu kho                  | Vật tư    |        4.574 |           0.498 |     10 |

Theo nhóm:

|     | nhom           |   so_cau |   trung_binh |   alpha |
|:----|:---------------|---------:|-------------:|--------:|
| X1  | Vật tư         |        9 |        4.422 |   0.943 |
| X2  | Thiết bị       |        3 |        4.549 |   0.819 |
| X3  | Tài chính      |        4 |        4.592 |   0.916 |
| X4  | Môi trường     |        5 |        4.232 |   0.903 |
| X5  | Lao động       |        8 |        4.34  |   0.944 |
| X6  | Thực hiện      |        4 |        4.401 |   0.787 |
| X7  | Quản lý        |        8 |        4.373 |   0.937 |
| X8  | Chính trị      |        6 |        4.39  |   0.638 |
| X9  | Tội phạm       |        6 |        4.35  |   0.913 |
| X10 | Giám đốc dự án |        7 |        4.082 |   0.902 |
| Y   | Y (chậm trễ)   |        4 |        4.507 |   0.946 |

- Kiểm tra đọc dữ liệu so với bài gốc (Rauzana & Dharma, 2022): α thấp nhất Chính trị 0.638 (bài gốc: Chính trị 0,638); cao nhất Lao động 0.944 (bài gốc: Lao động 0,944); tổng điểm cao nhất X8.5 = 327 (bài gốc: X8.5 = 327), thấp nhất X8.1 = 234 (bài gốc: X8.1 = 234).
- α của toàn bộ 60 yếu tố: 0.791; của Y1–Y4: 0.946. Mọi nhóm có α > 0,6; 9/10 nhóm đạt ngưỡng 0,7 như bài báo.

## Bước 2. RII theo mức ảnh hưởng (RII = ΣW / (A × N), A = 5)

| 9    | yeu_to                                      | nhom      |   rii |   hang |
|:-----|:--------------------------------------------|:----------|------:|-------:|
| X8.5 | Chậm phê duyệt ngân sách                    | Chính trị | 0.962 |      1 |
| X3.2 | Chủ đầu tư chậm thanh toán                  | Tài chính | 0.938 |      2 |
| X8.6 | Tổ chức quần chúng phản đối vì lợi ích nhóm | Chính trị | 0.935 |      3 |
| X3.4 | Chi phí vận hành, quản lý của nhà thầu cao  | Tài chính | 0.932 |      4 |
| X3.1 | Tình hình tài chính kém khi thi công        | Tài chính | 0.932 |      4 |
| X6.3 | Lỗi thiết kế của đơn vị lập kế hoạch        | Thực hiện | 0.926 |      6 |
| X8.3 | Ý kiến cơ quan khác làm thay đổi thiết kế   | Chính trị | 0.921 |      7 |
| X6.4 | Phát sinh khối lượng                        | Thực hiện | 0.918 |      8 |
| X2.1 | Thiết bị hỏng                               | Thiết bị  | 0.918 |      8 |
| X1.4 | Vật tư hư hỏng khi lưu kho                  | Vật tư    | 0.915 |     10 |

RII trung bình theo nhóm: Tài chính 0.918, Thiết bị 0.910, Vật tư 0.884, Thực hiện 0.880, Chính trị 0.878, Quản lý 0.875, Tội phạm 0.870, Lao động 0.868, Môi trường 0.846, Giám đốc dự án 0.816.

Vì RII = trung bình / 5, thứ hạng theo RII trùng với thứ hạng theo điểm trung bình ở bước 1.

## Bước 3. Ma trận xác suất – tác động

Không thực hiện được: bảng hỏi của Rauzana chỉ hỏi mức ảnh hưởng, không hỏi xác suất xảy ra, nên không có RII xác suất để xếp rủi ro vào ma trận 5 × 5 như Bảng 6 của bài báo.

## Bước 4. PLS-SEM

### 4.1. Mô hình đo lường

Ban đầu 14/64 câu có loading < 0,708. Loại câu theo quy tắc của Hair và cộng sự (tài liệu bài báo trích cho Bảng 3), giống cách bài báo loại EF3: luôn loại câu có loading < 0,4; câu có loading 0,4–0,708 chỉ loại khi nhóm của nó chưa đạt AVE ≥ 0,5 hoặc CR ≥ 0,7. Mỗi lần loại một câu thấp nhất rồi ước lượng lại.

Đã loại 5 câu:

| cau   | noi_dung                                | nhom           |   loading | ly_do                                             |
|:------|:----------------------------------------|:---------------|----------:|:--------------------------------------------------|
| X8.1  | Tin tức bất lợi trên báo chí            | Chính trị      |    -0.35  | loading < 0,4                                     |
| X10.6 | Không thúc đẩy cả đội làm việc hết mình | Giám đốc dự án |    -0.013 | loading < 0,4                                     |
| X6.1  | Chậm cấp phép                           | Thực hiện      |     0.29  | loading < 0,4                                     |
| X9.2  | Phá hoại dụng cụ, vật tư, công trình    | Tội phạm       |     0.331 | loading < 0,4                                     |
| X9.6  | Công nhân đánh nhau                     | Tội phạm       |     0.45  | 0,4 ≤ loading < 0,708 và AVE/CR của nhóm chưa đạt |

Sau khi loại:

| khoi   | nhom           |   so_cau |   loading_min |   alpha |    cr |   ave |
|:-------|:---------------|---------:|--------------:|--------:|------:|------:|
| X1     | Vật tư         |        9 |         0.704 |   0.943 | 0.949 | 0.677 |
| X2     | Thiết bị       |        3 |         0.731 |   0.819 | 0.886 | 0.725 |
| X3     | Tài chính      |        4 |         0.683 |   0.916 | 0.947 | 0.821 |
| X4     | Môi trường     |        5 |         0.783 |   0.903 | 0.938 | 0.753 |
| X5     | Lao động       |        8 |         0.779 |   0.944 | 0.958 | 0.74  |
| X6     | Thực hiện      |        3 |         0.93  |   0.964 | 0.975 | 0.928 |
| X7     | Quản lý        |        8 |         0.724 |   0.937 | 0.947 | 0.69  |
| X8     | Chính trị      |        5 |         0.598 |   0.895 | 0.917 | 0.694 |
| X9     | Tội phạm       |        4 |         0.605 |   0.885 | 0.875 | 0.643 |
| X10    | Giám đốc dự án |        6 |         0.645 |   0.927 | 0.934 | 0.707 |
| Y      | Y (chậm trễ)   |        4 |         0.913 |   0.946 | 0.967 | 0.879 |

- Còn 7 câu có loading 0,4–0,708 được giữ lại vì nhóm đã đạt AVE và CR. Tất cả 11 nhóm có CR ≥ 0,7: có; AVE ≥ 0,5: có.
- Cross-loading: 59/59 câu tải cao nhất lên đúng nhóm của mình.
- Fornell–Larcker: 0 cặp vi phạm (tương quan ≥ √AVE).
- HTMT (bổ sung, bài báo không làm): lớn nhất 0.490; 0/55 cặp > 0,85.

### 4.2. Mô hình cấu trúc bậc 2 như bài báo (nội bộ / bên ngoài → Y)

Nội bộ: Vật tư, Thiết bị, Tài chính, Lao động, Thực hiện, Quản lý, Giám đốc dự án. Bên ngoài: Môi trường, Chính trị, Tội phạm. Bậc 2 dựng bằng cách lặp chỉ báo như bài báo.

Hệ số đường dẫn (tương ứng Bảng 11 của bài báo):

| tu             | den   |   beta |    se |      t |     p |   ci_2.5% |   ci_97.5% |
|:---------------|:------|-------:|------:|-------:|------:|----------:|-----------:|
| INT            | Y     |  0.432 | 0.173 |  2.497 | 0.013 |     0.005 |      0.695 |
| EXT            | Y     |  0.448 | 0.147 |  3.056 | 0.002 |     0.052 |      0.631 |
| Vật tư         | INT   |  0.63  | 0.129 |  4.875 | 0     |     0.157 |      0.73  |
| Thiết bị       | INT   |  0.101 | 0.048 |  2.121 | 0.034 |    -0.014 |      0.17  |
| Tài chính      | INT   | -0.017 | 0.099 | -0.177 | 0.86  |    -0.151 |      0.262 |
| Lao động       | INT   |  0.464 | 0.143 |  3.241 | 0.001 |     0.058 |      0.598 |
| Thực hiện      | INT   |  0.02  | 0.077 |  0.267 | 0.79  |    -0.094 |      0.201 |
| Quản lý        | INT   |  0.362 | 0.173 |  2.099 | 0.036 |     0.014 |      0.684 |
| Giám đốc dự án | INT   | -0.02  | 0.109 | -0.181 | 0.856 |    -0.176 |      0.276 |
| Môi trường     | EXT   |  0.285 | 0.288 |  0.988 | 0.323 |    -0.435 |      0.787 |
| Chính trị      | EXT   |  0.804 | 0.132 |  6.091 | 0     |     0.335 |      0.89  |
| Tội phạm       | EXT   |  0.359 | 0.135 |  2.659 | 0.008 |     0.033 |      0.506 |

- R²(Y) = 0.432; R²(INT) = 0.998; R²(EXT) = 0.999
- f² nội bộ = 0.324; f² bên ngoài = 0.348
- Q²(Y) = 0.359 (blindfolding, D = 7)
- GoF = √(AVE trung bình × R² trung bình) = 0.570

Kiểm định giả thuyết H1–H10 (tổng hiệu ứng của từng nhóm lên Y, giống cách bài báo đặt H1–H13):

| gia_thuyet   | nhom           | khoi      |   tong |      t |     p | ket_luan   |
|:-------------|:---------------|:----------|-------:|-------:|------:|:-----------|
| H1           | Vật tư         | Nội bộ    |  0.272 |  2.592 | 0.01  | Chấp nhận  |
| H2           | Thiết bị       | Nội bộ    |  0.044 |  1.627 | 0.104 | Bác bỏ     |
| H3           | Tài chính      | Nội bộ    | -0.008 | -0.162 | 0.871 | Bác bỏ     |
| H4           | Môi trường     | Bên ngoài |  0.128 |  1.016 | 0.31  | Bác bỏ     |
| H5           | Lao động       | Nội bộ    |  0.201 |  2.28  | 0.023 | Chấp nhận  |
| H6           | Thực hiện      | Nội bộ    |  0.009 |  0.232 | 0.816 | Bác bỏ     |
| H7           | Quản lý        | Nội bộ    |  0.157 |  1.437 | 0.151 | Bác bỏ     |
| H8           | Chính trị      | Bên ngoài |  0.36  |  3.087 | 0.002 | Chấp nhận  |
| H9           | Tội phạm       | Bên ngoài |  0.161 |  2.488 | 0.013 | Chấp nhận  |
| H10          | Giám đốc dự án | Nội bộ    | -0.008 | -0.167 | 0.867 | Bác bỏ     |

- Số giả thuyết được chấp nhận (p < 0,05): 4/10.

### 4.3. Mở rộng: mô hình bậc 1 (10 nhóm → Y trực tiếp)

| nhom           |   beta |    se |     t |     p |
|:---------------|-------:|------:|------:|------:|
| Chính trị      |  0.315 | 0.087 | 3.634 | 0     |
| Giám đốc dự án |  0.253 | 0.086 | 2.942 | 0.003 |
| Tài chính      |  0.235 | 0.086 | 2.731 | 0.006 |
| Quản lý        |  0.228 | 0.077 | 2.955 | 0.003 |
| Lao động       |  0.223 | 0.097 | 2.307 | 0.021 |
| Vật tư         |  0.2   | 0.099 | 2.02  | 0.043 |
| Thiết bị       |  0.159 | 0.085 | 1.862 | 0.063 |
| Môi trường     |  0.157 | 0.081 | 1.95  | 0.051 |
| Tội phạm       |  0.091 | 0.148 | 0.614 | 0.54  |
| Thực hiện      |  0.091 | 0.072 | 1.265 | 0.206 |

- R²(Y) = 0.663; Q²(Y) = 0.559; GoF = 0.705
- Số nhóm có ý nghĩa (p < 0,05): 6/10 (Chính trị, Giám đốc dự án, Tài chính, Quản lý, Lao động, Vật tư).

## So sánh với Kassem (2022)

| Chỉ số | Kassem – Yemen (công bố) | Aceh – dữ liệu thật (tính lại) |
|---|---|---|
| Cỡ mẫu | 314 | 68 |
| Số câu bị loại ở mô hình đo lường | 1 (EF3) | 5 |
| R² của biến kết quả (bậc 2) | 0,720 | 0.432 |
| β nội bộ / bên ngoài | 0,200 / 0,673 | 0.432 / 0.448 |
| t nội bộ / bên ngoài | 3,1 / 10,5 | 2.5 / 3.1 |
| f² nội bộ / bên ngoài | 0,042 / 0,471 | 0.324 / 0.348 |
| Q² của biến kết quả | 0,369 | 0.359 |
| GoF | 0,638 | 0.570 |
| Giả thuyết được chấp nhận | 13/13 | 4/10 |
