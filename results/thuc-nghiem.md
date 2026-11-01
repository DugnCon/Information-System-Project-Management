# Thực nghiệm bổ sung

File này do `src/thuc_nghiem.py` sinh ra. Dữ liệu mô phỏng chỉ sinh trong bộ nhớ, không ghi đè `data/simulated/`.

## 1. Tính tay RII và Cronbach's α trên Excel

File `quan-ly-du-an/thuc-nghiem-tinh-tay.xlsx`. Mọi ô kết quả là công thức Excel, không dán số.

Ví dụ 5 người: RII tác động = 21/(5×5) = 0.84; RII xác suất = 18/(5×5) = 0.72; RII tổng = 0.6048.

RII của 4 câu trên dữ liệu thật Aceh (n = 68), tính từ bảng tần suất:

|      |   tong_diem |   rii | noi_dung                                    |
|:-----|------------:|------:|:--------------------------------------------|
| X8.5 |         327 | 0.962 | Chậm phê duyệt ngân sách                    |
| X3.2 |         319 | 0.938 | Chủ đầu tư chậm thanh toán                  |
| X8.6 |         318 | 0.935 | Tổ chức quần chúng phản đối vì lợi ích nhóm |
| X8.1 |         234 | 0.688 | Tin tức bất lợi trên báo chí                |

Cronbach's α của nhóm Tài chính (4 câu): α = 0.916. α nếu bỏ từng câu:

|      |   alpha_neu_bo |
|:-----|---------------:|
| X3.1 |          0.85  |
| X3.2 |          0.9   |
| X3.3 |          0.969 |
| X3.4 |          0.85  |

## 2. Đổi tham số mô phỏng và chạy lại PLS-SEM

### 2.1. Đổi seed (n = 314, cùng cấu trúc mô hình)

|   seed |   beta_INT |   beta_EXT |   R2_EF |   htmt_max |   so_cap_htmt_085 |
|-------:|-----------:|-----------:|--------:|-----------:|------------------:|
|   2022 |      0.302 |      0.492 |   0.581 |      0.872 |                 3 |
|      1 |      0.383 |      0.432 |   0.604 |      0.869 |                 2 |
|      7 |      0.287 |      0.513 |   0.593 |      0.894 |                 6 |
|     42 |      0.261 |      0.522 |   0.569 |      0.871 |                 2 |
|   2026 |      0.181 |      0.611 |   0.586 |      0.853 |                 1 |

Qua 5 seed, β bên ngoài luôn lớn hơn β nội bộ (5/5 lần). β nội bộ dao động 0.181–0.383, β bên ngoài 0.432–0.611, R² 0.569–0.604.

### 2.2. Đổi cỡ mẫu (seed 2022, bootstrap 1000 lần)

|    n |   beta_INT |   se_INT |   t_INT |   beta_EXT |   se_EXT |   t_EXT |   R2_EF |
|-----:|-----------:|---------:|--------:|-----------:|---------:|--------:|--------:|
|   68 |      0.372 |    0.095 |   3.905 |      0.442 |    0.102 |   4.35  |   0.577 |
|  100 |      0.211 |    0.12  |   1.749 |      0.573 |    0.116 |   4.935 |   0.572 |
|  314 |      0.302 |    0.063 |   4.808 |      0.492 |    0.063 |   7.81  |   0.581 |
| 1000 |      0.177 |    0.039 |   4.555 |      0.585 |    0.036 |  16.159 |   0.546 |
| 3000 |      0.192 |    0.021 |   9.118 |      0.568 |    0.02  |  28.159 |   0.539 |

Độ dốc log(sai số) theo log(n) = -0,45 (lý thuyết −0,5). Muốn sai số chuẩn chỉ còn 0,006 cần n ≈ 34.500; còn 0,003 thì cần n ≈ 138.200. Bài báo có 314 phiếu.

## 3. Kịch bản trễ và kịch bản ứng phó (dự án HTTT mẫu)

### 3.1. Mỗi công việc trễ 5 ngày (thời lượng khả dĩ, kế hoạch 90 ngày)

| viec   | ten                             |   du_tru_ngay |   ket_thuc_khi_tre_5 |   du_an_tre_them |
|:-------|:--------------------------------|--------------:|---------------------:|-----------------:|
| T1     | Khảo sát, thu thập yêu cầu      |             0 |                   95 |                5 |
| T2     | Phân tích, đặc tả yêu cầu       |             0 |                   95 |                5 |
| T3     | Thiết kế kiến trúc và CSDL      |             0 |                   95 |                5 |
| T4     | Thiết kế giao diện (UI/UX)      |            15 |                   90 |                0 |
| T5     | Phát triển back-end             |             0 |                   95 |                5 |
| T6     | Phát triển front-end            |            15 |                   90 |                0 |
| T7     | Tích hợp với hệ thống hiện có   |             0 |                   95 |                5 |
| T8     | Kiểm thử hệ thống, kiểm thử tải |             0 |                   95 |                5 |
| T9     | Kiểm thử chấp nhận (UAT)        |             0 |                   95 |                5 |
| T10    | Đào tạo người dùng              |             0 |                   95 |                5 |
| T11    | Chuyển đổi dữ liệu              |            16 |                   90 |                0 |
| T12    | Triển khai chính thức           |             0 |                   95 |                5 |

Kiểm tra trên MS Project: mở `vi-du-httt-T5-tre.xml` (T5 trễ 5 ngày) và `vi-du-httt-T6-tre.xml` (T6 trễ 5 ngày), so ngày kết thúc với `vi-du-httt.xml`.

### 3.2. Giảm xác suất rủi ro (Monte Carlo 10.000 lần, cùng chuỗi số ngẫu nhiên)

|                        |   trung_binh |     P50 |     P80 |     P90 |   kip_han_95 |   P80_giam |
|:-----------------------|-------------:|--------:|--------:|--------:|-------------:|-----------:|
| Gốc                    |      118.855 | 118.215 | 128.224 | 134.109 |        0.007 |      0     |
| Giảm R1 (0,40 → 0,15)  |      116.271 | 115.565 | 125.227 | 130.737 |        0.01  |      2.997 |
| Giảm R11 (0,40 → 0,15) |      116.903 | 116.227 | 126.099 | 131.628 |        0.01  |      2.125 |
| Giảm R4 (0,35 → 0,15)  |      118.838 | 118.208 | 128.224 | 134.109 |        0.007 |      0     |
| Giảm cả R1 và R11      |      114.327 | 113.607 | 122.928 | 128.116 |        0.016 |      5.296 |
