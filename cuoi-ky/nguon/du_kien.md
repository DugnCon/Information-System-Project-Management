# Dữ kiện có nguồn — HealthCare.gov (2010–2015)

## Ký hiệu nguồn

| Mã | Tài liệu | File |
|---|---|---|
| OIG | HHS OIG, *HealthCare.gov: Case Study of CMS Management of the Federal Marketplace*, OEI-06-14-00350, 02/2016 | `oei-06-14-00350.pdf`, `oig.txt` |
| ASPE-11 | ASPE Issue Brief, *Health Insurance Marketplace: November Enrollment Report*, 13/11/2013 (giai đoạn 1/10–2/11/2013) | `ib_2013nov_enrollment.pdf`, `aspe_2013nov.txt` |
| ASPE-12 | ASPE, *December Enrollment Report*, 11/12/2013 (1/10–30/11/2013) | `ib_2013dec_enrollment.pdf`, `aspe_2013dec.txt` |
| ASPE-01 | ASPE, *January Enrollment Report*, 13/1/2014 (1/10–28/12/2013) | `ib_2014jan_enrollment.pdf`, `aspe.txt` |
| ASPE-02 | ASPE, *February Enrollment Report*, 12/2/2014 (1/10/2013–1/2/2014) | `ib_2014feb_enrollment.pdf`, `aspe_2014feb.txt` |
| ASPE-03 | ASPE, *March Enrollment Report*, 11/3/2014 (1/10/2013–1/3/2014) | `ib_2014mar_enrollment.pdf`, `aspe_2014mar.txt` |
| ASPE-05 | ASPE, *Summary Enrollment Report for the Initial Annual Open Enrollment Period*, 1/5/2014 (1/10/2013–31/3/2014, cộng SEP đến 19/4/2014) | `ib_2014apr_enrollment.pdf`, `aspe_2014apr.txt` |

Số trang:
- OIG: lấy số in ở chân trang ("OEI-06-14-00350 … <số>"). Trang La Mã i–iv là phần tóm tắt, trang 78–84 là chú thích cuối (endnote, ghi "EN").
- ASPE: lấy số "Page N" ở đầu trang.
- Phụ lục D (OIG tr. 75–76) là bản scan dạng ảnh, pdftotext không trích được chữ. Tôi đọc bằng cách render trang (PDF trang 83–84) rồi xem ảnh.

URL tải PDF ASPE (tải bằng curl ngày 18/11/2026):
- 11/2013: https://aspe.hhs.gov/sites/default/files/migrated_legacy_files//139251/rpt_enrollment.pdf
- 12/2013: https://aspe.hhs.gov/sites/default/files/migrated_legacy_files//44076/ib_2013dec_enrollment.pdf
- 02/2014: https://www.aspe.hhs.gov/sites/default/files/migrated_legacy_files//138226/ib_2014feb_enrollment.pdf
- 03/2014: https://aspe.hhs.gov/sites/default/files/migrated_legacy_files//44156/ib_2014mar_enrollment.pdf
- 05/2014: https://www.aspe.hhs.gov/sites/default/files/migrated_legacy_files/44226/ib_2014Apr_enrollment.pdf

---

## A. Mục tiêu, phạm vi, nhà tài trợ, hạn chót

- **Mục tiêu đánh giá của OIG:** đánh giá việc HHS/CMS triển khai và quản lý Federal Marketplace, chủ yếu là website HealthCare.gov (OIG tr. 1).
- **Căn cứ pháp lý:**
  - ACA được ký ngày 23/3/2010.
  - Luật yêu cầu mỗi bang có một sàn bảo hiểm hoạt động "on or before January 1, 2014".
  - Bang nào không tự lập sàn thì Chính phủ liên bang vận hành thay (OIG tr. 1).
- **Chức năng của sàn:**
  - Là đầu mối duy nhất để xem gói bảo hiểm, xác định điều kiện và mua bảo hiểm.
  - Xác định điều kiện hưởng Medicaid, tín dụng thuế phí bảo hiểm và giảm chia sẻ chi phí (OIG tr. 1).
- **Thành phần hệ thống** (OIG tr. 2; Phụ lục C tr. 71):
  - **EIDM:** tạo tài khoản và xác minh danh tính. Được xây để phục vụ nhiều hệ thống CMS (kể cả Medicare).
  - **FFM:** lõi của hệ thống, gồm 3 phân hệ:
    - Eligibility & Enrollment: xác định điều kiện, gửi giao dịch đăng ký cho nhà bảo hiểm.
    - Plan Management: phối hợp với nhà bảo hiểm về gói.
    - Financial Management: theo dõi đăng ký đã đóng phí, thanh toán trợ cấp và ổn định phí.
  - **Data Services Hub:** chuyển yêu cầu dữ liệu giữa sàn liên bang/bang, cơ quan Medicaid/CHIP và các cơ quan liên bang như IRS, SSA.
- **Phạm vi việc của CGI Federal:** xây FFM (3 phân hệ), giao diện website và đơn đăng ký trực tuyến (OIG tr. 13).
- **Phạm vi việc của QSSI:** xây Hub và EIDM (OIG tr. 13).
- **Phạm vi tối thiểu khi cắt giảm 8/2013:** chỉ còn nhận thông tin, xác định điều kiện, chọn gói (OIG tr. 26). Phụ lục C ghi "minimum essential capabilities" gồm tạo tài khoản, xem thông tin gói, xin trợ cấp, mua gói (OIG tr. 72).
- **Số bang dùng Federal Marketplace:**
  - Kỳ đăng ký 1: 36 bang (gồm 7 bang đối tác); 15 bang tự lập sàn (OIG tr. 27, cột bên; Hình 5 tr. 52).
  - Kỳ đăng ký 2: 37 bang (OIG tr. 49; Hình 5 tr. 52).
  - Lúc OIG hoàn tất báo cáo: 38 bang (OIG tr. 1).
- **Dự tính của HHS năm 2010:** đa số bang sẽ tự lập sàn, chỉ khoảng 8 bang dùng sàn liên bang (OIG tr. 6).
- **Nhà tài trợ / chủ dự án:**
  - Luật giao HHS phát triển Federal Marketplace (OIG Phụ lục A tr. 67).
  - CMS chịu trách nhiệm từ 1/2011 (OIG tr. 1).
  - CMS "never declared a clear 'business owner'". Không có quan chức nào dưới Administrator chịu trách nhiệm chung (OIG tr. 10).
  - Từ "nhà tài trợ" (sponsor) không xuất hiện trong nguồn.
- **Vai trò Nhà Trắng:**
  - "There was constant contact with the White House. The White House was in charge." — một Phó Giám đốc CCIIO (OIG tr. 11).
  - Nhân viên Nhà Trắng là "the clear policy leads" (OIG tr. 11).
- **Hạn 1/10/2013:**
  - Ngày ra mắt ban đầu là 1/7/2013, được dời sang 1/10 vào khoảng giữa 2012. Từ 1/2013 đến 10/2013 không có thảo luận chính thức nào về việc lùi hạn (OIG EN 67, tr. 80).
  - Một số nhân viên CMS và nhà thầu tưởng nhầm hạn ra mắt website là do luật định. Thực tế ACA chỉ yêu cầu bảo hiểm bắt đầu có hiệu lực từ 1/1/2014 (OIG tr. 28).
  - CGI không xin lùi hạn vì tin rằng CMS sẽ không lùi, do Nhà Trắng đã cam kết công khai ra mắt ngày 1/10/2013 (OIG tr. 28).
  - Kỳ đăng ký đầu do luật/quy định ấn định: 1/10/2013–31/3/2014 (6 tháng) (OIG tr. 1).
- **Khó khăn ngay từ đầu:** "a high risk of failure, given the technical complexity required, the fixed deadline, and a high degree of uncertainty about mission, scope, and funding" (OIG tr. i).

## B. Dòng thời gian

### B1. Phụ lục B (OIG tr. 68–69)

| Ngày | Sự kiện |
|---|---|
| 23/3/2010 | ACA được ký |
| 19/4/2010 | HHS lập OCIIO |
| 1/7/2010 | HHS ra mắt website Plan Finder |
| 26/1/2011 | HHS chuyển Federal Marketplace từ OCIIO sang CMS |
| 30/9/2011 | CMS thuê CGI Federal xây FFM và QSSI xây Hub |
| 3/1/2012 | CMS chỉ định MarkLogic cho CGI qua TDL |
| 18/6/2012 | CMS thuê QSSI xây EIDM |
| 28/6/2012 | Tòa Tối cao giữ nguyên quy định bắt buộc mua bảo hiểm |
| 7/9/2012 | TurningPoint phát hành báo cáo đầu tiên trong 11 báo cáo đánh giá |
| 14/12/2012 | Hạn chót để bang nộp kế hoạch tự lập sàn |
| 1/1/2013 | Hạn chót CMS phê duyệt (hoặc phê duyệt có điều kiện) sàn bang |
| 22/3/2013 | CIO CMS ký ATO 3 năm cho EIDM |
| 30/4/2013 | CMS chốt đơn đăng ký HealthCare.gov và gửi cho các bang |
| 5/2013 | CMS yêu cầu CGI làm Account Lite |
| 26/7/2013 | Quản lý kỹ thuật xin trợ giúp từ các bộ phận khác |
| 30/7/2013 | Account Lite ra mắt thất bại |
| 8/2013 | CMS kiểm tra tại chỗ CGI, phát hiện cách quản lý kém |
| 20/8/2013 | CGI trình ảnh chụp phần mềm thay vì demo trực tiếp |
| 20–23/8/2013 | Họp cắt phạm vi, gồm CuidadoDeSalud.gov |
| 6/9/2013 | CIO ký ATO 3 năm cho Hub |
| 20/9/2013 | Họp cắt phạm vi, gồm công cụ anonymous shopper |
| 26/9/2013 | CMS yêu cầu tăng gấp đôi năng lực tính toán |
| 27/9/2013 | Administrator ký ATO tạm 6 tháng cho FFM |
| 1/10/2013 | Bắt đầu kỳ đăng ký 1; ra mắt HealthCare.gov |
| 1–16/10/2013 | Chính phủ đóng cửa |
| 24/10/2013 | CMS thuê QSSI làm tích hợp hệ thống |
| 1/12/2013 | CMS cải thiện hiệu năng HealthCare.gov |
| 11/1/2014 | Accenture bắt đầu làm nhà thầu FFM |
| 12/3/2014 | CIO ký ATO 1 năm cho FFM |
| 31/3/2014 | Kết thúc kỳ đăng ký 1 |
| 8–10/4/2014 | Họp ưu tiên hóa cho kỳ đăng ký 2 |
| 20/6/2014 | Thuê Principal Deputy Administrator mới |
| 5/8/2014 | CMS xác định các vấn đề cần quan tâm tại XOC |
| 26/8/2014 | Thuê Marketplace CEO |
| 9/2014 | Lập OECC |
| 7/9/2014 | Soft launch App 2.0 |
| 27/9/2014 | Ra mắt IMAS |
| 7/10/2014 | "Pens Down"; bắt đầu kiểm thử end-to-end FFM |
| 15/11/2014 | Bắt đầu kỳ đăng ký 2 |
| 16/12/2014 | Bắt đầu tự động tái đăng ký |
| 2/2015 | Thay đổi lớn cơ cấu tổ chức |
| 15/2/2015 | Kết thúc kỳ đăng ký 2 |
| 21/2/2015 | Ra mắt SLS |
| 15/3–30/4/2015 | SEP cho người không hiểu hệ quả tiền phạt thuế |
| 25/6/2015 | Tòa Tối cao cho phép tín dụng thuế ở mọi sàn |
| 1/11/2015 | Bắt đầu kỳ đăng ký 3 (đóng 31/1/2016) |

### B2. Các mốc khác trong thân bài OIG

**Giai đoạn 2010–2011**
- 4/2010: lập OCIIO (tr. 5).
- 7/2010: Plan Finder ra mắt, làm trong 3 tháng, chi phí khoảng 17 triệu USD. Tháng 12/2010 được nâng cấp (tr. 4).
- 1/2011: dự án chuyển sang CMS sau 10 tháng nằm ở OCIIO (tr. 7).
- Năm 2011: CCIIO soạn tài liệu "concept of operations" nhưng không phát hành như dự kiến (tr. 12).
- 11–12/2011: CGI gặp MarkLogic để tìm hiểu nền tảng (tr. 16).
- Cuối 2011: CIO Nhà Trắng khuyến nghị bổ nhiệm CEO dự án (tr. 10).
- Cuối 2011: một quan chức CCIIO viết email: "our [marketplace] work is off track" (tr. 15).
- 12/2011: một quan chức kỹ thuật than phiền không có người duy nhất ký duyệt yêu cầu nghiệp vụ (tr. 15).

**Năm 2012**
- 1/2012: CGI trình bày rằng họ thiếu kinh nghiệm với MarkLogic và có thể chậm tiến độ (tr. 16).
- 2/2012: CGI nhắc lại lo ngại về MarkLogic (tr. 17).
- Từ 2/2012: CGI báo cáo hằng tuần rằng việc chậm chốt yêu cầu đang ảnh hưởng tiến độ (tr. 19).
- 3–12/2012: nhân viên không có thẩm quyền thêm hạng mục vào hợp đồng CGI ("unauthorized commitment") (tr. 18).
- Giữa 2012: ngân sách cho thấy khoảng cách lớn giữa chi phí cần và tiền hiện có (tr. 12).
- 6–10/2012: cố vấn kỹ thuật viết 6 báo cáo gửi Administrator và lãnh đạo CCIIO (tr. 21).
- 10/2012: Thống đốc một bang viết thư cho Bộ trưởng than phiền thiếu hướng dẫn (tr. 11).

**Năm 2013 trước ra mắt**
- 1/2013: CMS biết 34 trong tổng số 36 bang sẽ dùng sàn liên bang (tr. 21).
- Đầu 2013: COO được giao phụ trách dự án nhưng không công bố chính thức (tr. 22).
- Đầu 2013: Bộ trưởng thuê McKinsey rà soát (tr. 21).
- 2/2013: TurningPoint phát hiện FFM có nhiều lỗi code (tr. 22).
- 2/2013 và 6/2013: mới chốt chính sách về quyền lợi gói và đơn Medicaid hợp nhất (tr. 21).
- 4/2013: Giám đốc OAGM ra bản ghi nhớ hướng dẫn về "unauthorized commitments" (tr. 53).
- 4/2013: báo cáo TurningPoint nêu "Top 10 Risks" (tr. 21).
- Giữa 2013: kho trung tâm có vài nghìn tài liệu, không có dấu hiệu Change Control Board đã rà soát (tr. 18).
- Cuối 7/2013: quản lý kỹ thuật xin trợ giúp. Khoảng 2 tháng trước ra mắt, CMS điều thêm 60 người (tr. 25).
- 8/2013: COO tuyên bố "blame-free zone". CMS yêu cầu CGI lập kế hoạch cho "40 ngày cuối" (tr. 26).
- 3/9/2013: Administrator được báo về quyết định hoãn CuidadoDeSalud.gov (tr. 26).
- Giữa 9/2013: có ý kiến kêu gọi lập phương án dự phòng (tr. 25).
- 24/9/2013: Giám đốc An ninh Thông tin (CISO) nêu lo ngại về bảo mật FFM (tr. 29).
- 26/9/2013: CMS công bố hoãn SHOP sang 11/2013 (tr. 26–27).
- 29/9/2013: EIDM bị sập. Cùng ngày Administrator email cho CTO Mỹ rằng website sẵn sàng (tr. 30).
- 29–30/9/2013: báo cáo rằng năng lực tải "no longer a critical problem" (tr. 29).

**Từ ra mắt đến hết kỳ đăng ký 1**
- 22/10/2013: HHS công bố lãnh đạo mới cho việc sửa website. CTO Mỹ lập đội công nghệ ad hoc (tr. 34–35). Tên "tech surge" xuất hiện trong tiêu đề nguồn của EN 74: HHS, "A Technology Surge for HealthCare.gov", 22/10/2013 (tr. 81).
- Cuối 10/2013: hai lần sập thiết bị Terremark, website ngừng 24 giờ và 36 giờ (tr. 38).
- Cuối 10/2013: dời trung tâm chỉ huy về cơ sở QSSI ở Columbia, MD, sau này gọi là XOC (tr. 35).
- Đến cuối 11/2013: đã có 10 phiên điều trần trước Quốc hội (tr. 37).
- Giữa 11/2013: Terremark tăng năng lực tải đủ để công việc tăng tốc (tr. 39).
- 27/11/2013: công bố hoãn SHOP đến kỳ đăng ký 2 (tr. 39).
- 12/2013: kiểm thử bảo mật bổ sung (tr. 29). Accenture trình đề xuất (tr. 42). Cải tiến công cụ xem gói không cần tài khoản (tr. 39).
- Đầu 12/2013: CuidadoDeSalud.gov mới chạy được (tr. 26).
- Hạn đăng ký để có bảo hiểm từ 1/1/2014: dời từ 15/12 sang 24/12/2013 (tr. 40).
- 1–3/2014: chuyển giao CGI sang Accenture (tr. 42):
  - Tháng 2: CGI dẫn, Accenture hỗ trợ.
  - Tháng 3: Accenture dẫn.
  - Sau 31/3: Accenture làm toàn bộ.
- 2/2014: còn khoảng 2,6 triệu trong 2,9 triệu trường hợp dữ liệu không khớp chưa xử lý được (tr. 40).
- 3/2014: EIDM sập, người dùng phải chờ trong "waiting room" tới 45 phút (tr. 41).

**Kỳ đăng ký 2 trở đi**
- 1/4/2014: bắt đầu lập kế hoạch kỳ 2 (tr. 46).
- 4/2014: HHS ban hành hướng dẫn lập kế hoạch mua sắm mới (tr. 53).
- 6/2014: thuê Principal Deputy Administrator mới (tr. 52).
- Hè 2014: tạm dừng Plan Compare 2.0. SLS bị đánh giá chưa sẵn sàng (tr. 49).
- Giữa 2014: hacker xâm nhập máy chủ thử nghiệm (tr. 57).
- 8/2014: thuê Marketplace CEO (tr. 52).
- 9/2014: gia hạn hợp đồng tích hợp với QSSI (tr. 52).
- 9/2014: Administrator khai quá số người đăng ký trong lời khai trước Quốc hội (tr. 58).
- Kiểm thử chức năng báo nhà bảo hiểm bị lùi từ 8 sang 10/2014 (tr. 49).
- Đầu 2015: FFM gửi sai mẫu thuế (tr. 58).
- 2/2015: tái cơ cấu tổ chức (tr. 56). Lưu ý: Phụ lục A tr. 67 ghi "January 2015 reorganization".
- 1/2016: chuyển phần lớn nhà bảo hiểm sang EPS (tr. 58).
- Tính đến 1/2/2016: 9,6 triệu người đã chọn gói hoặc được tự động gia hạn (tr. i, 61).

### B3. Các báo cáo TurningPoint
- Chuỗi gồm 11 báo cáo kỹ thuật trong 2012–2013, nhận xét "scathing reviews" (OIG tr. 21).
- 7/9/2012: báo cáo đầu tiên (OIG tr. 68).
- 2/2013: phát hiện FFM có nhiều lỗi code (OIG tr. 22).
- 4/2013: báo cáo tiến độ nêu "Top 10 Risks". Chỉ 2 rủi ro được nêu tên: "inadequate planning for website capacity" và "deviation from IT architectural standards" (OIG tr. 21).
- Các báo cáo chỉ được trình cho nhân viên kỹ thuật CMS, ví dụ Deputy CIO (OIG tr. 22).
- **Không có trong nguồn:** ngày và nội dung từng báo cáo trong số 11 báo cáo, ngoài các ý trên.

## C. Chi phí

| Hạng mục | Số liệu | Nguồn |
|---|---|---|
| Plan Finder (2010) | khoảng 17 triệu USD | OIG tr. 4 |
| Quỹ thực thi ACA | 1 tỷ USD; HHS nhường hơn một nửa cho IRS và các bộ khác | OIG tr. 7 |
| CBO dự báo chi phí thực thi của HHS 2010–2019 | 5–10 tỷ USD | OIG tr. 7 |
| 6 hợp đồng chính | ước tính ban đầu 464 triệu → cập nhật "as of early 2014" 824 triệu USD | OIG tr. 42 (EN 97–98 dẫn OEI-03-14-00230) |
| FFM / CGI Federal | 58 → 207 triệu USD ("more than tripled") | OIG tr. 42; EN 99: không gồm các năm tùy chọn mà CMS không thực hiện |
| Hub / QSSI | 69 → 180 triệu USD ("more than doubled") | OIG tr. 43 |
| 4 hợp đồng còn lại | tăng 1–54%; không nêu tên và giá trị từng cái | OIG tr. 43 |
| Vượt chi của CGI do "unauthorized commitment" | CGI ước 36 triệu, thực tế 28 triệu USD | OIG EN 57, tr. 79 |
| Chi phí sửa lỗi | 10/2013–2/2014 CMS trả cho CGI giờ công sửa lỗi theo hợp đồng FFM. Do là hợp đồng cost-plus-fixed-fee, CMS phải trả mọi chi phí hợp lệ để sửa lỗi. **Không có số tiền** | OIG tr. 43 (EN 101: A-03-14-03002) |
| Chi tiêu Medicare + Medicaid năm tài khóa 2014 | hơn 900 tỷ USD | OIG tr. 10 |
| Ngân sách HHS | 1.200 tỷ USD (CMS quản lý hơn 85%) | OIG tr. 1 |

- Giữa 2012, ngân sách cho thấy "a sizeable gap" giữa chi phí dự báo và tiền hiện có (OIG tr. 12).
- HHS kỳ vọng phí sử dụng giúp sàn gần như tự chủ tài chính vào cuối 2015 (OIG tr. 12).
- Trước ra mắt, CCIIO và OIS có ngân sách riêng. Từ kỳ 2, ngân sách được gộp thành một quy trình (OIG tr. 54).
- **Không có trong nguồn:** giá trị hợp đồng EIDM, Terremark, Accenture; tổng chi phí sửa lỗi; tổng chi phí dự án ngoài 6 hợp đồng.

## D. Mua sắm

- Trong 60 hợp đồng của Federal Marketplace, 55 hợp đồng được giao qua hợp đồng có sẵn, tức 92% (OIG tr. 13, dẫn OEI-03-14-00230).
- FFM và Hub ký năm 2011, EIDM năm 2012, đều theo hợp đồng khung IDIQ (OIG tr. 13).
- IDIQ chỉ cho 16 công ty đã có IDIQ được nộp đề xuất. Có 4 nhà thầu nộp đề xuất FFM, chỉ đề xuất của CGI Federal được đánh giá đạt kỹ thuật (OIG tr. 13).
- CMS không lập chiến lược mua sắm (acquisition strategy). Đánh giá năng lực quá khứ của nhà thầu chỉ ở mức tối thiểu (OIG tr. 13–14).
- Hợp đồng FFM với CGI là loại "cost-plus-fixed-fee" (OIG tr. 14). Loại này ít tạo động lực cho nhà thầu kiểm soát chi phí và chất lượng (OIG tr. 14).
- Bản mô tả công việc (SOW) cho FFM "contained very broadly defined general technical requirements" (OIG tr. 14).
- **Giám sát hợp đồng** (OIG tr. 14):
  - Có nhiều đầu mối: GTL (thuộc CIISG/OIS) giám sát kỹ thuật; CO (thuộc OAGM) ký và sửa hợp đồng; COR hỗ trợ CO.
  - Nhà thầu nhận "inconsistent direction" từ các đầu mối này.
  - CO không phải lúc nào cũng chỉ định COR bằng văn bản.
- 1/2012: CMS dùng TDL chứ không dùng Contract Change Order để chỉ định MarkLogic (OIG tr. 17).
- 3–12/2012: có "unauthorized commitment", vi phạm FAR. Về sau CMS sửa hợp đồng để chi trả (OIG tr. 18–19).
- CMS ghi nhận chậm trễ và hiệu năng kém của CGI nhưng không ra Corrective Action Plan (OIG tr. 23).
- **Thay CGI bằng Accenture** (OIG tr. 42):
  - Dùng "letter contract" không qua cạnh tranh đầy đủ, sau chốt thành hợp đồng sole source.
  - Accenture đã có kinh nghiệm với vài sàn bang và từng xây kết nối IRS với Hub.
  - Đề xuất 12/2013; bắt đầu 1/2014 bằng cách làm "shadowing" CGI.
  - CGI biết tin bị thay qua báo Washington Post.
- Phụ lục A (OIG tr. 67):
  - CGI làm FFM từ 9/2011 đến đầu 1/2014, sau đó tư vấn cho Accenture trong 1–3/2014.
  - Accenture làm FFM từ 1/2014.
  - QSSI làm EIDM và Hub từ 9/2011; làm tích hợp hệ thống từ 10/2013 đến 10/2015.
  - Terremark lo năng lực tính toán và hạ tầng từ 11/2012.
- Đội công nghệ ad hoc phần lớn làm tình nguyện nhưng được QSSI trả lương theo giờ (OIG EN 75, tr. 81).
- Sau sự cố:
  - 4/2014: HHS ra hướng dẫn lập kế hoạch mua sắm mới và đang sửa HHSAR (OIG tr. 53).
  - CMS chuyển sang mô hình "program management" cho các khoản đầu tư CNTT (OIG tr. 53).

## E. Nguồn lực và tổ chức

- **Các đơn vị tham gia** (OIG tr. 7–8; Phụ lục A tr. 67):
  - OCIIO (thuộc Văn phòng Bộ trưởng, giải thể 1/2011).
  - Tại CMS: CCIIO (chính sách, yêu cầu nghiệp vụ); OIS (kỹ thuật, CIISG là văn phòng quản lý dự án CNTT); OAGM (hợp đồng); OFM (ngân sách); OC (truyền thông, tổng đài, giao diện); CMCS (đơn đăng ký chung với Medicaid).
- **Địa điểm:** CCIIO và OIS phụ trách sàn ngồi ở Bethesda, cách trụ sở CMS ở Baltimore 45 phút lái xe (OIG tr. 8).
- **Lãnh đạo:**
  - Không có "business owner" rõ ràng. Khi được hỏi bộ phận nào dẫn dự án, nhân viên kể ra 4 bộ phận khác nhau (OIG tr. 10, cột bên).
  - Administrator và Principal Deputy Administrator đều mới vào CMS (2010 và 2011) (OIG tr. 10).
  - Đầu 2013, COO được giao dẫn dự án nhưng không công bố và không có trách nhiệm rõ. Ghế Deputy COO trống đến 11/2013 (OIG tr. 22).
  - Sau ra mắt có lãnh đạo mới. Administrator trực tiếp điều hành hằng ngày đến giữa 2014. Từ 6/2014 có Principal Deputy Administrator mới. Từ 8/2014 có Marketplace CEO, kiêm Giám đốc CCIIO (OIG tr. 52, 62).
- **Thiếu người và biến động nhân sự** (OIG tr. 12):
  - Tới 30 trên 45 vị trí cấp Director/Deputy của CCIIO từng bị trống.
  - Một vị trí Director có 7 người lần lượt đảm nhiệm.
  - Vị trí phụ trách định phí bảo hiểm trống tổng cộng 24 tháng trong 2011–2013.
- **Tăng người trước ra mắt:** khoảng 2 tháng trước ra mắt, CMS điều thêm 60 người (39 từ OIS, 21 từ bộ phận khác), cộng vào 51 người đang làm, tức tăng 117% (OIG tr. 25, Hình 1 tr. 26).
- **Người không được huy động:** CTO, CIO CMS, phần lớn OIS, CTO/CIO HHS (OIG tr. 25).
- **Nhân sự toàn CMS:** giảm khoảng 20% trong 2011–2014, phần lớn do đóng băng tuyển dụng (OIG tr. 43).
- **Đóng cửa chính phủ** 16 ngày: nhân sự CCIIO/OIS/OC còn khoảng 1/3, có nhóm chỉ còn khoảng 1/10 (OIG tr. 34).
- **Tích hợp hệ thống:**
  - Đã có khuyến nghị thuê nhà tích hợp hệ thống. Lãnh đạo CMS coi chính CMS đang làm vai trò đó (OIG tr. 22).
  - CGI phải làm thêm việc ngoài hợp đồng (OIG tr. 22).
  - Ngày 24/10/2013 thuê QSSI làm tích hợp (OIG tr. 36, 68).
  - QSSI đảm nhận chức năng "executive reporting" (OIG tr. 55).
- **Văn hóa:**
  - "start-up" so với bộ máy quan liêu; phân tách chính sách và kỹ thuật (OIG tr. 9).
  - Sau ra mắt: "badgeless, titleless"; các nhóm tích hợp "towers"; Executive On Call trực 24 giờ (OIG tr. 36, 41, 55).
- **Kỳ 2:** thêm Pit Boss, Floor General, nhóm site reliability engineers cố định (OIG tr. 47).

## F. Chất lượng và kiểm thử

- **Lựa chọn kỹ thuật:**
  - Agile với sprint 2 tuần, nhưng CMS không xác định yêu cầu ở đầu mỗi sprint (OIG tr. 16).
  - NoSQL MarkLogic do CMS chỉ định (OIG tr. 16–17).
  - Code sinh tự động (MDA) chiếm khoảng 60–70% bản build (OIG tr. 17).
- **Lỗi và quy trình code:**
  - 2/2013: TurningPoint thấy nhiều lỗi code (OIG tr. 22).
  - 8/2013: kiểm tra tại chỗ phát hiện CGI không ghi chép thay đổi, dùng code cũ, triển khai sai phiên bản (OIG tr. 22–23).
  - Sau ra mắt: có thao tác gọi CSDL FFM hơn 100 lần thay vì 1–2 lần; mô hình dữ liệu "10 times the ideal size" (OIG tr. 23).
- **Account Lite:** một tuần sau hạn 1/7/2013, OIS tìm thấy 105 lỗi (OIG tr. 24).
- **Demo:** khoảng 1 tháng trước ra mắt, CGI trình ảnh chụp thay vì demo thật. Sau đó có 2 buổi demo trực tiếp thành công (OIG tr. 23).
- **Kiểm thử:**
  - Không hoàn tất kiểm thử chức năng trước 1/10. "CMS was never able to complete full end-to-end testing" (OIG tr. 27).
  - Nhà bảo hiểm phàn nàn thiếu môi trường kiểm thử (OIG tr. 27).
  - Ưu tiên ra mắt đúng hạn hơn kiểm thử. Coi buổi ra mắt là một lần kiểm thử (OIG tr. 27).
  - Công cụ anonymous shopper kiểm thử 8–9/2013 cho kết quả sai (OIG tr. 27).
- **ATO bảo mật** (OIG tr. 29):
  - EIDM: ATO 3 năm ngày 22/3/2013. Hub: ATO 3 năm ngày 6/9/2013.
  - 24/9/2013: CISO nói FFM chưa đáp ứng yêu cầu bảo mật.
  - 27/9/2013: Administrator ký ATO tạm 6 tháng, kèm kế hoạch giảm thiểu.
  - 12/2013: kiểm thử bổ sung. 12/3/2014: ATO 1 năm cho FFM.
  - Kiểm thử bảo mật chậm tiến độ; lãnh đạo "was not properly briefed" (OIG tr. 25).
- **Năng lực tải:**
  - 26/9/2013: kiểm thử hiệu năng cho thấy số người dùng đồng thời thấp hơn nhiều so với kế hoạch. Yêu cầu Terremark tăng gấp đôi trong 72 giờ (OIG tr. 29).
  - 1/10/2013: 250.000 người dùng đồng thời, gấp 5 lần dự kiến. Sập trong vòng 2 giờ. Chỉ 6 người nộp đơn và chọn gói được trong ngày đầu (OIG tr. 32; Hình 5 tr. 52).
  - Ngày 1/12/2013: chịu được hơn 35.000 người dùng đồng thời (OIG tr. 39).
  - 23–24/12/2013 (ngày cuối đăng ký cho bảo hiểm từ 1/1): 49.156 người dùng đồng thời (OIG tr. 40).
  - Thư CMS: cuối kỳ 1 xử lý được hơn 125.000 người dùng đồng thời (OIG Phụ lục D tr. 75).
  - Kỳ 2: tối đa 250.000 người dùng đồng thời không sập; 1,86 triệu người dùng trong một ngày (OIG tr. 52).
  - **Không có trong nguồn:** con số năng lực thiết kế ban đầu.
- **Thời gian website hoạt động:** từ 42% đầu tháng 11 lên hơn 90% cuối tháng 11/2013 (OIG tr. 39, Hình 3).
- **Thời gian phản hồi:** trung vị thời gian đăng nhập 18,46 giây ở kỳ 1, 3,21 giây ở kỳ 2 (OIG tr. 51).
- **Kỳ 2:** không sập lần nào. Ngày đầu có khoảng 34.000 tài khoản mới, 60.000 đơn, hơn 650.000 lượt truy cập (OIG tr. 51).
- **Lượt truy cập:** kỳ 1 có 67.223.662, kỳ 2 có 35.175.531 (OIG Hình 5 tr. 52).
- **App 2.0:** giảm số trang tối đa của đơn từ 72 xuống 16 (OIG tr. 63).
- **Kiểm soát nội bộ:** không phải mọi kiểm soát xác định điều kiện đều hiệu quả, ví dụ có lúc không xác thực số an sinh xã hội (SSN) (OIG tr. 40). Hệ thống thanh toán thủ công không xác nhận được độ chính xác (OIG tr. 58).

## G. Rủi ro

- **Mức rủi ro chung:** "high risk of failure" do kỹ thuật phức tạp, hạn cố định, và bất định về sứ mệnh, phạm vi, kinh phí (OIG tr. i).
- **Các cảnh báo được ghi nhận:**
  - Có 18 "documented warnings" trong 7/2011–7/2013, gửi chính thức tới lãnh đạo hoặc quản lý dự án CMS (OIG tr. 21).
  - Gồm: 6 báo cáo của cố vấn kỹ thuật (6–10/2012); 11 báo cáo TurningPoint (2012–2013); báo cáo McKinsey (đầu 2013) (OIG tr. 21).
  - Khuyến nghị chung: cần một người dẫn dự án duy nhất và ngừng sửa chính sách (OIG tr. 21–22).
  - Báo cáo không được chia sẻ rộng: TurningPoint chỉ tới nhân viên kỹ thuật; McKinsey chỉ tới lãnh đạo cấp cao; Deputy CIO không biết kết quả McKinsey (OIG tr. 22).
- **Rủi ro đã được nêu trước:**
  - CGI cảnh báo rủi ro MarkLogic từ 1–2/2012 và đề nghị lập phương án dự phòng (OIG tr. 16–17).
  - CGI báo hằng tuần về rủi ro yêu cầu chậm chốt từ 2/2012. CGI sau này nhận: "We should have been more emphatic in warning CMS of the risks of launching." (OIG tr. 19).
  - Rủi ro bảo mật do kiểm thử chưa xong (OIG tr. 25, 29).
  - Rủi ro năng lực tải (OIG tr. 21, 29).
- **Phản ứng với tin xấu:**
  - Tránh báo tin xấu: "thinking and hoping that the next thing will solve more issues" (OIG tr. 25).
  - Lãnh đạo "desensitized to bad news" (OIG tr. 31, 64).
  - Không có thảo luận chính thức nào về việc lùi ngày ra mắt (OIG tr. 28).
- **Cách xử lý trước ra mắt:**
  - Cắt phạm vi: CuidadoDeSalud, SHOP, anonymous shopper, một phần Eligibility & Enrollment (OIG tr. 26–27).
  - ATO tạm kèm kế hoạch giảm thiểu (OIG tr. 29).
  - Tăng gấp đôi hạ tầng (OIG tr. 29).
  - Phương án dự phòng duy nhất trước ra mắt: đơn giấy qua tổng đài (OIG tr. 36).
  - OC báo trước với công chúng rằng có thể có sự cố (OIG tr. 28).
- **Sau ra mắt:**
  - Xây hệ thống dự phòng song song: cổng đăng nhập dự phòng do CGI xây; SLS, App 2.0, Plan Compare 2.0 (OIG tr. 33, 36).
  - 3 trung tâm dữ liệu (OIG tr. 36).
  - "Waiting room" khi quá tải (OIG tr. 39).
  - Mục "deep dives" để đưa tin xấu lên lãnh đạo (OIG tr. 54).
- Bài học 9: "contingency planning for HealthCare.gov was almost nonexistent prior to the breakdown" (OIG tr. 65).
- **Không có trong nguồn:** danh sách đầy đủ "Top 10 Risks"; sổ đăng ký rủi ro (risk register) chính thức.

## H. Truyền thông và các bên liên quan

- **Bên liên quan:** HHS, CMS, Nhà Trắng, các cơ quan liên bang khác (IRS, SSA), các bang, cơ quan Medicaid bang, nhà bảo hiểm, nhà thầu, navigator, Quốc hội, công chúng (OIG tr. 1, 5).
- **Báo cáo lên trên:**
  - Ở CMS, người phụ trách các phần thường báo cáo lên Administrator qua nhiều tầng. Ở OCIIO trước đó, Giám đốc báo cáo trực tiếp Bộ trưởng (OIG tr. 10).
  - "people at my level had a lot of bosses" (OIG tr. 12).
- **Nhà Trắng:**
  - Tham gia sâu vào chính sách (OIG tr. 11).
  - Yêu cầu giản lược tài liệu; tài liệu "concept of operations" năm 2011 không được phát hành (OIG tr. 12).
  - Coi CuidadoDeSalud là quan trọng (OIG tr. 26).
  - Administrator báo HHS và Nhà Trắng rằng CuidadoDeSalud chạy được vào 15/10/2013 (OIG tr. 26).
  - Sau ra mắt, trưởng dự án mới báo cáo cho nhân viên Nhà Trắng (OIG tr. 35).
  - Mốc "cuối tháng 11" được đặt dựa trên cam kết của đội ad hoc với Nhà Trắng (OIG tr. 37).
- **Đứt gãy thông tin:**
  - Báo cáo cảnh báo không được chia sẻ (OIG tr. 22).
  - Nhân viên ngại báo tin xấu. HHS IT xin thông tin mà không nhận được (OIG tr. 25).
  - CGI giữ "chain of command", không báo thẳng lên Administrator (OIG tr. 19).
  - Nhân viên kỹ thuật chủ chốt chưa từng bàn về ngày ra mắt với lãnh đạo (OIG tr. 28).
  - Lãnh đạo XOC không được hỏi ý kiến về mốc cuối tháng 11 (OIG tr. 38).
- **Các bang:**
  - Hướng dẫn cho bang chậm. Thống đốc một bang (10/2012) và một ủy viên bảo hiểm bang phàn nàn (OIG tr. 11).
  - Quy định giám sát sàn bang chốt tháng 10/2013, 10 tháng sau hạn của bang (OIG tr. 11).
- **Nhà thầu:**
  - Change Control Board hay hủy họp, không báo kịp cho nhà thầu (OIG tr. 18).
  - Nhân viên CMS có lúc không cho nhà thầu dự họp vì sợ vi phạm quy định hợp đồng (OIG tr. 53).
- **Công chúng và Quốc hội:**
  - 10 phiên điều trần trước cuối tháng 11/2013 (OIG tr. 37).
  - OC họp báo hằng ngày, cập nhật cho Nhà Trắng và HHS, thêm hàng nghìn nhân viên tổng đài (OIG tr. 37).
  - Khoảng 25% người hỗ trợ đăng ký mất hơn 2 giờ cho mỗi người (OIG tr. 37).
  - KFF: 62% người Mỹ không biết sàn mở ngày 1/10/2013 (OIG tr. 27, cột bên).
- **Sau sự cố:**
  - Có XOC (kỹ thuật) và OECC (nghiệp vụ, lập 9/2014), nối với nhau qua đường dây "open bridge" (OIG tr. 48).
  - QSSI giúp đưa vấn đề lên lãnh đạo (OIG tr. 55).

## I. Kết quả đăng ký (số người chọn gói, lũy kế)

| Đến ngày | Tổng | FFM | SBM | Nguồn |
|---|---|---|---|---|
| 2/11/2013 | 106.185 | 26.794 | 79.391 | ASPE-11 tr. 1–2 |
| 30/11/2013 | 364.682 | 137.204 | 227.478 | ASPE-12 tr. 3 |
| 28/12/2013 | 2.153.421 | 1.196.430 | 956.991 | ASPE-01 tr. 5 |
| 1/2/2014 | 3.299.492 | 1.939.588 | 1.359.904 | ASPE-02 tr. 3 |
| 1/3/2014 | 4.242.325 | 2.621.086 | 1.621.239 | ASPE-03 tr. 3 |
| 31/3/2014 | 7.109.268 | 4.797.210 | 2.312.058 | ASPE-05 tr. 5 (Bảng 2) |
| 31/3/2014, cộng SEP đến 19/4/2014 | 8.019.763 | 5.446.178 | 2.573.585 | ASPE-05 tr. 4–5 |

- Tháng 11/2013 có 258.497 người chọn gói, đã loại trùng (ASPE-12 tr. 1–2).
- Theo tháng: tháng 4 của kỳ (đến 1/2/2014) có 1.146.071; tháng 5 (đến 1/3/2014) có 942.833 (ASPE-02 tr. 2; ASPE-03 tr. 3).
- Tháng 3/2014 (2/3–31/3, cộng SEP đến 19/4) có khoảng 3,8 triệu (3.777.438) (ASPE-05 tr. 4).
- OIG: khoảng 1,2 triệu người chọn gói qua HealthCare.gov đến 28/12/2013 (OIG tr. 40). Kết thúc kỳ 1 có 5,4 triệu qua Federal Marketplace (OIG tr. 42, dẫn ASPE-05).
- Thư CMS: gần 5,5 triệu người chọn gói qua HealthCare.gov trong kỳ 1; kỳ 2 có hơn 8,84 triệu người chọn gói hoặc tự động gia hạn (OIG Phụ lục D tr. 75).
- **Mục tiêu và dự báo CBO:**
  - CBO dự báo 7 triệu người đăng ký sàn năm 2014. Con số 106.185 bằng 1,5% của ước tính cuối kỳ (CBO 5/2013) (ASPE-11 tr. 2).
  - Dự báo năm 2014 của CBO: 6 triệu có trợ cấp / 7 triệu tổng (ASPE-01 tr. 7).
  - CBO hạ dự báo xuống 6 triệu trong baseline 2/2014. Đây là số trung bình cả năm, không phải số tại một thời điểm (ASPE-05 tr. 6).
- **Kỳ 2:** khoảng 9,9 triệu người đã đăng ký và đóng phí (sàn liên bang + sàn bang), vượt dự báo đã điều chỉnh của HHS (9 triệu) nhưng thấp hơn dự báo của CBO (13 triệu) (OIG tr. 52).
- **Không có trong nguồn:** số liệu riêng cho tháng 10/2013 tính đến 31/10. Báo cáo 11/2013 tính đến 2/11.

## J. Bài học kinh nghiệm và khuyến nghị (OIG)

- **Khuyến nghị duy nhất:** CMS tiếp tục áp dụng các bài học từ đợt khôi phục HealthCare.gov vào quản lý Federal Marketplace và toàn tổ chức (OIG tr. 61; Phụ lục D tr. 76).
- **10 bài học** (OIG tr. ii; diễn giải tr. 61–66):
  1. Leadership: giao lãnh đạo dự án rõ ràng (tr. 61–62)
  2. Alignment: gắn chiến lược với nguồn lực và chuyên môn sẵn có (tr. 62)
  3. Culture: nhận diện yếu tố văn hóa tổ chức (tr. 63)
  4. Simplification: đơn giản hóa quy trình cho dự án rủi ro cao (tr. 63)
  5. Integration: tích hợp chính sách và công nghệ (tr. 64)
  6. Communication: chấp nhận tin xấu (tr. 64)
  7. Execution: thực thi kỷ luật, đo tiến độ liên tục (tr. 64–65)
  8. Oversight: hợp đồng CNTT đổi mới, tích hợp, giám sát chặt (tr. 65)
  9. Planning: kế hoạch dự phòng khả thi, hệ thống dư thừa và mở rộng được (tr. 65–66)
  10. Learning: học liên tục, đổi hướng nhanh (tr. 66)
- **Yếu tố dẫn đến đổ vỡ:**
  - Giai đoạn chuẩn bị (tr. iii, 20): chậm chính sách; chuyển giao sang CMS kém; thiếu lãnh đạo; quản lý hợp đồng kém.
  - Giai đoạn đếm ngược (tr. iii, 31): thời gian build bị nén; ngại tin xấu; phụ thuộc lối mòn; sửa yếu và muộn.
- **Yếu tố giúp phục hồi:**
  - Sau ra mắt (tr. iv, 45): xoay chuyển nhanh; văn hóa "badgeless"; tích hợp mọi chức năng; lập kế hoạch cho sự cố.
  - Kỳ 2 (tr. iv, 60): ưu tiên tàn nhẫn; chất lượng hơn đúng hạn; đơn giản hóa; học liên tục.
- **Thách thức còn lại** (tr. 61):
  - Hệ thống quản lý tài chính tự động (EPS).
  - Công cụ chọn gói.
  - Giám sát hợp đồng, độ chính xác thanh toán và xác định điều kiện, bảo mật.

## K. Phản hồi của CMS (Phụ lục D, OIG tr. 75–76)

- Thư ngày 7/10/2015 của Andrew M. Slavitt (Acting Administrator) gửi Daniel R. Levinson (Inspector General). Đề cập báo cáo dự thảo "Breakdown and Recovery of Healthcare.gov…" (tr. 75).
- Nội dung trang 75:
  - Hơn 16 triệu người Mỹ có bảo hiểm; tỷ lệ không có bảo hiểm giảm khoảng 1/3 từ 10/2013.
  - Cải thiện đáng kể trong vòng 2 tháng sau ra mắt.
  - Cuối kỳ 1: hơn 125.000 người dùng đồng thời; gần 5,5 triệu người chọn gói qua HealthCare.gov.
  - Kỳ 2: hơn 8,84 triệu người chọn gói hoặc tự động gia hạn.
- Nội dung trang 76:
  - "CMS strongly concurs with this recommendation".
  - Đã triển khai nhiều sáng kiến. Các nguyên tắc: lãnh đạo và trách nhiệm giải trình; liên tục ưu tiên hóa và tinh gọn; kết quả và đo lường chương trình rõ; chiến lược CNTT linh hoạt gắn với yêu cầu chính sách; văn hóa chủ động tìm tin xấu.
  - HHS cung cấp hơn 80 người để phỏng vấn và khoảng 2,5 triệu tài liệu.
- OIG tóm tắt phản hồi này ở tr. 66 (mục Agency Comments).
