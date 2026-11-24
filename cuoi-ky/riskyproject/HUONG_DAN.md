# Chạy Monte Carlo tiến độ bằng RiskyProject 8

Tham số của mô hình nằm trong `excel/monte-carlo-riskyproject.xlsx`:

- sheet `Dau vao`: mạng 9 hoạt động, thời lượng ba điểm, 3 sự kiện rủi ro;
- sheet `Bien phap`: tham số các biện pháp C1–C6;
- sheet `Kich ban`: 8 kịch bản;
- sheet `Xuat RiskyProject`: đổi sang ngày và tính CPM.

Từ workbook này đã xuất sẵn `dau-vao/KBn.xml` (lịch trình theo định dạng MS Project XML, thời lượng thấp/khả dĩ/cao ở Duration1/2/3) và `dau-vao/KBn-rui-ro.xlsx` (sự kiện rủi ro theo mẫu nhập của RiskyProject).

| Tệp | Kịch bản |
|---|---|
| KB0 | Kế hoạch gốc |
| KB1–KB6 | Kế hoạch gốc + một biện pháp C1 … C6 |
| KB7 | Kế hoạch cải tiến C1–C6 |

## Thiết lập một lần

1. **File > Options > Calculation**:
   - Maximum number of simulations = 20000;
   - bỏ chọn dừng sớm theo hội tụ (convergence), để số lần lặp như nhau ở mọi kịch bản;
   - chọn **Critical Path Calculation** để có chỉ số găng.
2. **Export-Import > Import Settings > Map MS Project Fields**: kiểm tra Low Duration = Duration1, Base Duration = Duration2, High Duration = Duration3 (đây là mặc định).

## Với mỗi kịch bản KBn (làm KB0 trước để thử)

1. **File > Open**, chọn kiểu tệp XML, mở `dau-vao/KBn.xml`. Kiểm tra lịch: 9 công việc A–H, lịch 7 ngày. Hoạt động H của KB0 kết thúc 14/1/2014 (CPM tất định).
2. Chọn cả 9 công việc, chuột phải > **Set Low/High Duration** (hoặc tab Distributions của Task Information) và đặt phân phối **BetaPert** cho thời lượng.
3. **Export-Import > Import Risks > Risks from Excel**, chọn `dau-vao/KBn-rui-ro.xlsx`. Kiểm tra trong Risk Register có 3 rủi ro: R1 gắn vào E1, R3 gắn vào G, R4 gắn vào F.
4. Bấm **Calculate** (chạy mô phỏng).
5. Ở Project View, chọn công việc **H**, rồi **Export-Import > Export > Statistics to CSV File**, lưu thành `ket-qua/KBn.csv`.
6. **Chỉ với KB0 và KB7**, làm thêm:
   - mở Crucial Tasks Chart và Sensitivity View;
   - **Export-Import > Export > Microsoft Excel** bảng độ nhạy và chỉ số găng, lưu thành `ket-qua/KBn-do-nhay.xlsx`;
   - chụp biểu đồ Crucial Tasks và Project Summary, lưu thành `ket-qua/KBn-*.png`.
7. **File > Save As** thành `KBn.alm` trong thư mục này.

Sau đó `excel/monte-carlo-riskyproject.xlsx` đọc các tệp CSV ở bước 5. Excel tính bằng công thức xác suất xong trước 1/10/2013, P50, P80 và đường hội tụ.
