# Hướng dẫn demo công cụ cho báo cáo cuối kỳ

Mỗi bảng, hình trong `report/main.pdf` được tính trong một tệp công cụ dưới đây. Đường dẫn tính từ thư mục `cuoi-ky/`.

| Viết tắt | Tệp |
|---|---|
| TDCP | `excel/tien-do-chi-phi.xlsx` |
| RRQD | `excel/rui-ro-quyet-dinh.xlsx` |
| DKTL | `excel/dang-ky-tai-lieu.xlsx` |
| MC | `excel/monte-carlo.xlsx` (cần add-in XLRisk) |
| KHDX | `excel/ke-hoach-de-xuat.xlsx` (sheet đầu `Muc luc demo` có liên kết tới mọi sheet) |
| QLDA | `quan-ly-du-an/quan-ly-du-an.xlsx` |
| MPP gốc | `quan-ly-du-an/healthcare_gov.mpp` |
| MPP đề xuất | `quan-ly-du-an/ke_hoach_de_xuat.mpp` |
| VOS | `ket-qua/vosviewer/` (VOSviewer 1.6.21) |

Quy ước màu trong các workbook: ô vàng (hoặc xanh lá nhạt ở TDCP, RRQD) là số nhập tay có ghi nguồn; ô trắng là công thức. Khi demo, sửa một ô nhập và chỉ cho người xem các ô công thức đổi theo. Mở workbook ở chế độ bình thường nhưng **không lưu** sau khi thử (hoặc bấm Undo).

## 1. Bảng, hình theo thứ tự trong báo cáo

### Chương 1

| Bảng / Hình | Tệp, sheet / view | Thao tác demo |
|---|---|---|
| Bảng 1.1 Thành phần hệ thống | Văn bản từ OIG (không có số) | Không cần demo |
| Bảng 1.2 Các mốc chính | RRQD, sheet `Mốc thời gian` (70 mốc từ `data/moc_thoi_gian.csv`) | Lọc cột Ngày để chỉ các mốc trong bảng |

### Chương 2

| Bảng / Hình | Tệp, sheet / view | Thao tác demo |
|---|---|---|
| Bảng 2.1 Điều lệ dự án | QLDA, `Project Charter` | Mở sheet |
| Bảng 2.2 Danh mục các bên liên quan | QLDA, `Stakeholder Register` (cột K: ô ma trận bằng công thức; U9: 10 bên "Quản lý chặt") | Đổi Q của một bên từ 2 lên 4, xem ô ma trận và U9 đổi |
| Hình 2.1 Ma trận quyền lực – quan tâm | QLDA, `Stakeholder Register` (biểu đồ) | Biểu đồ cập nhật theo thao tác trên |
| Hình 2.2 WBS | TDCP, `WBS` (sơ đồ vẽ bằng Shapes); QLDA, `WBS` (8 nhóm, 34 gói) | Cuộn sơ đồ; cột cấp WBS |
| Hình 2.3 Lịch dự án (Gantt theo dõi) | MPP gốc, view **Tracking Gantt** | Mở tệp, View > Tracking Gantt; chỉ thanh thực tế (trên) và baseline (dưới); Project > Set Baseline cho thấy Baseline và Baseline1 |
| Bảng 2.3 Độ trễ các mốc | TDCP, `DoTreMoc` (cột F = thực tế − kế hoạch) | Đổi ngày thực tế một mốc, xem cột Trễ. Bảng trong báo cáo đã bỏ dòng 3.2 (Các bang chốt mô hình sàn) vì 14/12/2012 và 1/1/2013 là hai hạn khác nhau; nếu sheet còn dòng này thì không dùng khi demo |
| Bảng 2.4 Giá trị 6 hợp đồng | TDCP, `ChiPhi` (A3:L7) | Chỉ công thức tính hiệu 4 hợp đồng còn lại, cột % khoản tăng |
| Hình 2.4 Đường S chi phí, EVM | TDCP, `EVM` (biểu đồ), `ChiPhi` A17:E28 (PV theo quý) | Đổi EV % (ThamSo), xem điểm EV trên biểu đồ |
| Bảng 2.5 Kế hoạch nguồn lực | QLDA, `Resource Plan` | Mở sheet |
| Bảng 2.6 Sổ đăng ký rủi ro | RRQD, `Rủi ro` (L = P×I, M = mức); cũng có ở QLDA `Risk Register` và KHDX `Rui ro top 5` | Đổi P của R16 từ 2 lên 4: S, mức, ma trận P-I đổi |
| Hình 2.5 Ma trận P – I | RRQD, `Rủi ro` S24:Y33 (TEXTJOIN + định dạng có điều kiện) | Tiếp thao tác trên, mã rủi ro chuyển ô |
| Bảng 2.7 Ma trận truyền thông | QLDA, `Communication Matrix` | Mở sheet |
| Hình 2.6 Bảng điều khiển dự án | QLDA, `Dashboard` (số liệu ở cột AA trở đi) | Chỉ từng ô KPI liên kết tới sheet nguồn |

### Chương 3

| Bảng / Hình | Tệp, sheet / view | Thao tác demo |
|---|---|---|
| Bảng 3.1 Giả định | QLDA, `Giả định`; TDCP, `GiaDinh` (G1–G20). G21 (dự phòng quản lý 5%) ở KHDX `Du phong` B13; G22 (ngưỡng 0,95/0,90) ở KHDX `Nguong EVM` C5, C7 | Mở sheet |
| Bảng 3.2 SPI(t) | TDCP, `SPIt` (F = ES, G = AT, H = F/G) | Đổi ngày thực tế website ổn định, xem SPI(t) |
| Bảng 3.3 Mạng công việc, PERT, CPM gốc | MC, `Dau vao` (a; m; b); TDCP, `CPM` A3:L17 (ES, EF, LS, LF, TF, đường găng) | Đổi m của F từ 10,5 xuống 9: kết thúc và đường găng (G17) đổi |
| Bảng 3.4 Sự kiện rủi ro | MC, `Dau vao` A15:J18 | Mở sheet |
| Hình 3.1 Độ nhạy theo hoạt động | MC, `Tong hop` A24:F33 (chỉ số găng, Spearman), `Bieu do` | Chỉ ρ của G = 0,71 |
| Bảng 3.5 EVM | TDCP, `EVM` A3:D19; độ nhạy 18 tổ hợp A21:H41 | Đổi AC % trong `ThamSo`, xem CPI, EAC |
| Hình 3.2 Xương cá | RRQD, `Xương cá` (Shapes, nhãn liên kết `Nguyên nhân OIG`) | Đổi nhóm của một phát hiện ở `Nguyên nhân OIG`, số trên xương đổi |
| Hình 3.3 Pareto | RRQD, `Pareto` (COUNTIF, sắp xếp, lũy kế; I16 = 6 lĩnh vực để đủ 80%) | Đổi ngưỡng B3 từ 80 sang 60 |
| Bảng 3.6 Nén tiến độ | TDCP, `NenTienDo` (Solver, bảng kết quả A22:L25; Brooks A48:Q53, ngày muộn nhất C56 = 22/2/2013) | Đặt B20 = 1, 2 hoặc 3, Data > Solver > Solve, xem B14 và B15. Dòng 3 của bảng ghi "nén tối đa 87,5; kịp hạn với 46,5 triệu USD": 87,5 là chi phí nén tối đa (K25, kết thúc 22,8), 46,5 là chi phí nhỏ nhất để kịp hạn 24,05 (L25) |
| Bảng 3.7 Số kênh | TDCP, `KenhTruyenThong` (K(n) = n(n−1)/2) | Đổi số người điều thêm B13, xem 6.105 kênh đổi. Dòng "6 đơn vị CMS + 60 hợp đồng (cận trên)" không còn trong báo cáo, chỉ còn trong sheet |
| Hình 3.4 Cây quyết định | RRQD, `Sơ đồ cây` (Shapes liên kết `Cây quyết định`) | Đổi p ở `Cây quyết định` B14, nhãn trên cây đổi |
| Bảng 3.8 EMV, p* | RRQD, `Cây quyết định` (G13:G17 EMV; G21:H23 p*; K35:Q44 kịch bản độ nhạy; S:V Data Table). Dòng cơ sở cũng ở KHDX `Quyet dinh Cong 3` | Đổi K (B13) từ 100 sang 300 |
| Bảng 3.9 Số người chọn gói | DKTL, `DangKy` A10:K17; tốc độ A23:F27 | Chỉ D27 = 3,7 lần |
| Bảng 3.10 Tổng hợp lĩnh vực | RRQD, `Tổng hợp lĩnh vực` (chuẩn hóa, S_m, RANK, Borda) | Chỉ cột S_m, Hạng và các cột xếp hạng bỏ từng chỉ số |

### Chương 4 (phần lớn nằm trong KHDX)

| Bảng / Hình | Tệp, sheet / view | Thao tác demo |
|---|---|---|
| Bảng 4.1 Cơ cấu điều hành | KHDX, `Dieu hanh` | Khối "Quy tắc kiểm soát thay đổi": đổi ngày đề xuất C22 sang 15/6/2012 (trước Cổng 1) và chi phí C24 = 6: kết quả chuyển sang "Trình Ban chỉ đạo" |
| Bảng 4.2 RACI | KHDX, `RACI` | Đổi C6 từ A sang R: dòng 6 và ô Kết luận B19 chuyển "Lỗi". Hai dòng "Lập, cập nhật lịch và EVM" và "Báo cáo rủi ro mức cao" không còn trong bảng của báo cáo, chỉ còn trong sheet |
| Bảng 4.3 Phạm vi hai đợt | KHDX, `Pham vi 2 dot` | Chỉ D22 (CMS hoãn 42 ngày = 6 tuần trước ra mắt) và D25 (đề xuất chốt trước 12 tháng) |
| Bảng 4.4 Sáu biện pháp | MC, `Bien phap` (tham số G11), `Kich ban` (cờ C1–C6) | Đổi hiệu quả q trong `Kich ban` |
| Bảng 4.5 Kết quả Monte Carlo, Hình 4.1 | MC, `Ket qua` (công thức trên từng lần lặp), `Tong hop` A5:K20, `Bieu do` | Xem mục 2 về chạy XLRisk |
| Bảng 4.6 Độ nhạy G9–G11 | MC, `Tong hop` A49:G59 (lượt 2) | Chỉ hàng "Hiệu quả biện pháp 50%" = 5,5% |
| Bảng 4.7 CPM kế hoạch đề xuất | TDCP, `CPM` A19:L47 (d cải tiến, ES, EF, TF); ngày ở KHDX `Lich` | Đổi hệ số C4 (F24) từ 0,85 sang 1, xem kết thúc G44 |
| Hình 4.2 Lịch đề xuất | MPP đề xuất, view **Gantt đề xuất** | Format > tick Critical Tasks (màu đỏ: A → D → Cổng 2 → G → H); đổi Duration của D thêm 20 ngày để thấy đệm bị dùng, rồi Undo |
| Bảng 4.8 Ngân sách đề xuất | KHDX, `Du phong` | Đổi P80 B11 hoặc tỉ lệ B13, xem B23–B27 |
| Bảng 4.9 Ngưỡng SPI(t) | KHDX, `Nguong EVM` | Đổi ngưỡng đỏ C7 từ 0,90 sang 0,85, xem F14 và G14 |
| Bảng 4.10 Ba cổng | KHDX, `Cong go-no-go` | Trạng thái mặc định là thực tế 9/2013, Cổng 3 = NO-GO. Đổi D11:D15 sang "Đạt": E21 chuyển GO. Ngày cổng theo MS Project: Cổng 1 = 29/9/2012, Cổng 2 = 30/5/2013, Cổng 3 = 3/9/2013 |
| Bảng 4.11 Ứng phó 5 rủi ro | KHDX, `Rui ro top 5` | Đặt C12 và D12 (R04) bằng 5: R04 lên hạng 4, R07 rời top 5, C32 báo khác, ô ứng phó R04 hiện "(chưa lập kế hoạch ứng phó)" |
| Quy tắc Cổng 3 (p* ≈ 7%) | KHDX, `Quyet dinh Cong 3` | Đổi p (B14) sang 0,05: phương án chọn G17 thành (a). Data > What-If Analysis > Goal Seek: Set cell G27, To value 0, By changing B14 → p ≈ 0,066 |
| Bảng 4.12 Bảng điều khiển đề xuất | KHDX, `Dashboard de xuat` | Đổi ngày trạng thái B4 sang 21/2/2013: SPI(t) và tỷ lệ yêu cầu chuyển đỏ. Nhập B46:E46 = 20, 25, 30, 35: chỉ số lỗi chuyển đỏ. Chỉ số "Rủi ro mức cao chưa có người phụ trách" không còn trong bảng của báo cáo, chỉ còn trong sheet |
| Bảng 4.16 Đối chiếu mười lĩnh vực | Văn bản tổng hợp | Không cần demo |
| Bảng 4.17 So sánh | KHDX, `So sanh` (mỗi ô liên kết sheet tính ra nó; cột E, F ghi nguồn) | Chọn ô C13, bấm Formulas > Trace Precedents |

### Chương 4, Mục 4.7 (phân tích tài liệu)

| Bảng / Hình | Tệp, sheet / view | Thao tác demo |
|---|---|---|
| Bảng 4.13 Đối chiếu OIG | Văn bản | Không cần demo |
| Hình 4.3 Tài liệu tham chiếu | DKTL, `ThamChieu` (O8:O16: 79 mục, trung vị 2008; tuổi 7,5 và chỉ số Price 38,2% chỉ còn trong sheet, không còn trong báo cáo), `BieuDo` | Chỉ các ô thống kê |
| Bảng 4.14 Bảy tài liệu | Văn bản | Không cần demo |
| Hình 4.4 Bài trích dẫn | DKTL, `TrichDan` (409 bài, cột T, AA), `BieuDo` | Chỉ đếm theo năm |
| Luật Bradford (không còn trong báo cáo, chỉ còn trong sheet) | DKTL, `Bradford` | Chỉ ba vùng 27 / 109 / 130 nơi đăng, nếu được hỏi |
| Kiểm định χ² hướng × giai đoạn (báo cáo chỉ còn một câu kết quả ở Mục 4.7.3, bảng và công thức không còn trong báo cáo, chỉ còn trong sheet) | DKTL, `HuongGiaiDoan` (B14 χ² = 18,99; B16 p = 0,004; B19 V = 0,22) | Chỉ CHISQ.TEST |
| Hình 4.5 Bản đồ đồng xuất hiện | VOS: `chu_de_map.txt` + `chu_de_network.txt` | Xem mục 2 |
| Hình 4.6 Mạng ghép cặp | VOS: `ghep_cap_map.txt` + `ghep_cap_network.txt` | Xem mục 2 |
| Bảng 4.15 Bảy bài tiêu biểu | DKTL, `TrichDan` (số lần được trích) | Lọc theo tên tác giả |

## 2. Thao tác với công cụ chuyên dụng

**XLRisk (Monte Carlo).** Mở MC, add-in XLRisk đã được cài tại `%APPDATA%\Microsoft\AddIns\XLRisk.xlam` và tự bật khi mở Excel (nếu không thấy tab XLRisk: File > Options > Add-ins > Excel Add-ins > Go, tick XLRisk). Tham số mô phỏng ở sheet `XLRisk` (Simulation Settings: 20.000 lần lặp, seed 2013, Latin Hypercube). Một lượt 15 kịch bản mất khoảng 10 phút, nên khi demo trực tiếp nên đặt số lần lặp 1.000 rồi chạy (tab XLRisk > Simulate), sau đó chỉ kết quả mới và giải thích rằng kết quả chính thức 20.000 lần nằm ở `Ket qua` và `Tong hop`. Không lưu tệp sau khi chạy thử. Sheet `Tong hop` mục 3 cho thấy từ khoảng 5.000 lần lặp P(kịp hạn) đã ổn định.

**Microsoft Project.** `healthcare_gov.mpp`: View > Tracking Gantt (42 công việc, hai đường cơ sở). `ke_hoach_de_xuat.mpp`: chọn view "Gantt đề xuất" (View > Other Views nếu không thấy), Format > Critical Tasks để tô đường găng, chỉ Cổng 3 ngày 3/9/2013 và thanh "Dự trữ tiến độ" 73 ngày.

**Excel Solver.** TDCP, sheet `NenTienDo`: Data > Solver (mô hình đã lưu trong sheet), chọn Simplex LP, Solve.

**VOSviewer.** Mở VOSviewer 1.6.21 > File > Open > tab "VOSviewer files": Map file = `ket-qua/vosviewer/chu_de_map.txt`, Network file = `ket-qua/vosviewer/chu_de_network.txt` > OK. Chỉ 3 cụm (24, 21, 10 thuật ngữ), bật Overlay visualization theo năm. Làm lại với `ghep_cap_map.txt` và `ghep_cap_network.txt` (152 bài, 7 cụm). Muốn cho thấy phân cụm do VOSviewer tính, bấm Update Layout / Update Clustering ở tab Analysis.

## 3. Kịch bản demo 5–7 phút

1. **(0:00–0:40) Mở đầu.** Mở KHDX sheet `Muc luc demo`: mỗi bảng chương 4 có một sheet; ô vàng là đầu vào, ô trắng là công thức.
2. **(0:40–1:40) Chẩn đoán dự án gốc.** MPP gốc, Tracking Gantt: ra mắt đúng ngày nhưng các mốc thực chất trễ. Chuyển sang TDCP `SPIt` (SPI(t) 0,63–0,92) và `CPM` (đường găng F → G → H, kết thúc tháng 27,5).
3. **(1:40–2:40) Monte Carlo.** MC `Tong hop`: kế hoạch gốc P(kịp hạn) < 0,01%, đề xuất 73,4%. Chạy XLRisk với 1.000 lần lặp để người xem thấy phân phối được tính lại.
4. **(2:40–3:30) Lịch đề xuất.** MPP đề xuất, view Gantt đề xuất, bật Critical Tasks: đường găng A → D → G → H, đệm 73 ngày, ba cổng. Chuyển KHDX `Du phong`: ngân sách 529,9 tính từ P80.
5. **(3:30–4:30) Cổng 3 và quyết định.** KHDX `Cong go-no-go`: với trạng thái thực tế 9/2013, Cổng 3 là NO-GO. Sang `Quyet dinh Cong 3`: EMV (a) −221, (b) −69, (c) −180; đổi p xuống 0,05 để thấy quyết định đổi, Goal Seek ra p* ≈ 0,07.
6. **(4:30–5:30) Kiểm soát.** `Dashboard de xuat`: đổi ngày trạng thái sang 21/2/2013, SPI(t) mốc khóa yêu cầu chuyển đỏ (khớp ngày báo đỏ 19/2/2013 ở `Nguong EVM`, 223 ngày trước ra mắt). `RACI`: đổi một ô để thấy kiểm tra "đúng một A".
7. **(5:30–6:30) Tổng kết và tài liệu.** `So sanh`: mọi số liên kết sheet tính ra nó. Nếu còn thời gian, mở VOSviewer với `chu_de_map.txt` để chỉ ba cụm chủ đề.

Sau buổi demo đóng các workbook bằng "Don't Save" để giữ nguyên số liệu khớp báo cáo.
