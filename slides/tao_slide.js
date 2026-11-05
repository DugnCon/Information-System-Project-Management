// Tạo slide thuyết trình báo cáo giữa kỳ (bìa + 15 slide nội dung + cảm ơn).
// Chạy:  NODE_PATH=<thư mục có pptxgenjs> node slides/tao_slide.js
const path = require("path");
const fs = require("fs");
const pptxgen = require("pptxgenjs");

const ROOT = path.resolve(__dirname, "..");
const SH = (f) => path.join(ROOT, "slides", "hinh", f);
const HINH = (f) => path.join(ROOT, "report", "hinh", f);
const KQ = (f) => path.join(ROOT, "results", "figures", f);

function docCsv(f) {
  const [dau, ...dong] = fs.readFileSync(path.join(ROOT, "results", "tables", f), "utf8").trim().split(/\r?\n/);
  const cot = dau.split(",");
  return dong.map((d) => Object.fromEntries(d.split(",").map((v, i) => [cot[i], v])));
}
const so = (x, k = 2) => Number(x).toFixed(k).replace(".", ",");
const aceh = (() => {
  const bac2 = docCsv("aceh_he_so_bac2.csv");
  const gt = docCsv("aceh_gia_thuyet.csv");
  const md = fs.readFileSync(path.join(ROOT, "results", "aceh.md"), "utf8");
  const r2 = md.match(/cấu trúc bậc 2[\s\S]*?R²\(Y\) = ([0-9.]+)/)[1];
  return {
    bINT: +bac2[0].beta, bEXT: +bac2[1].beta, tINT: +bac2[0].t, tEXT: +bac2[1].t, r2: +r2,
    chapNhan: gt.filter((r) => r.ket_luan === "Chấp nhận").map((r) => `${r.gia_thuyet} ${r.nhom.toLowerCase()}`), soGt: gt.length,
    rii: docCsv("aceh_rii.csv").slice(0, 3),
  };
})();

const FONT = "Cambria";
const DEN = "111111";
const XAM = "555555";
const XANH = "12357A";
const W = 13.333;

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.theme = { headFontFace: FONT, bodyFontFace: FONT };
pres.title = "Quản lý rủi ro dự án xây dựng dầu khí bằng PLS-SEM";
pres.author = "Đàm Đại Dũng";
pres.company = "Trường Đại học Công nghệ – ĐHQGHN";
pres.subject = "Báo cáo giữa kỳ – Quản lý dự án hệ thống thông tin";

let sv = 0;
function slideMoi(tieuDe, ghiChu) {
  const s = pres.addSlide();
  s.background = { color: "FFFFFF" };
  s.addShape(pres.shapes.RECTANGLE, { x: 0, y: 0, w: W, h: 0.12, fill: { color: XANH }, line: { type: "none" } });
  s.addText(tieuDe, { x: 0.45, y: 0.3, w: 12.4, h: 0.8, fontSize: 27, bold: true, color: DEN, fontFace: FONT, valign: "middle", margin: 0 });
  s.addShape(pres.shapes.LINE, { x: 0.45, y: 1.17, w: W - 0.9, h: 0, line: { color: "B8C2CC", width: 0.75 } });
  s.addShape(pres.shapes.LINE, { x: 0.45, y: 7.13, w: W - 0.9, h: 0, line: { color: "B8C2CC", width: 0.75 } });
  s.addText(`${++sv} / 15`, { x: W - 1.45, y: 7.17, w: 1.0, h: 0.26, fontSize: 9, color: XAM, fontFace: FONT, align: "right", margin: 0 });
  if (ghiChu) s.addNotes(ghiChu);
  return s;
}

// Mỗi dòng: "# Tiêu đề nhỏ" | "Nhãn: nội dung" | "- dòng con" | "~ dòng thường không gạch đầu".
function doan(s, dong, x, y, w, h, co = 13) {
  const run = [];
  dong.forEach((d, i) => {
    const cuoi = i === dong.length - 1;
    let cap = 0, dau = true, chu = d, tieu = false;
    if (d.startsWith("# ")) { tieu = true; dau = false; chu = d.slice(2); }
    else if (d.startsWith("- ")) { cap = 1; chu = d.slice(2); }
    else if (d.startsWith("~ ")) { dau = false; chu = d.slice(2); }
    const p = { bullet: dau ? (cap ? { code: "25E6", indent: 14 } : { indent: 14 }) : false, indentLevel: cap,
      paraSpaceBefore: tieu && i > 0 ? 7 : 2, color: tieu ? XANH : DEN, fontSize: tieu ? co + 1 : cap ? co - 1 : co };
    const hai = chu.indexOf(": ");
    if (tieu) run.push({ text: chu, options: { ...p, bold: true, breakLine: !cuoi } });
    else if (hai > 0 && hai < 48) {
      run.push({ text: chu.slice(0, hai + 1) + " ", options: { ...p, bold: true } });
      run.push({ text: chu.slice(hai + 2), options: { bold: false, color: DEN, fontSize: p.fontSize, breakLine: !cuoi } });
    } else run.push({ text: chu, options: { ...p, breakLine: !cuoi } });
  });
  s.addText(run, { x, y, w, h, fontFace: FONT, valign: "top", margin: 0.02, lineSpacingMultiple: 1.05 });
}

function anh(s, file, x, y, w, h, chuThich) {
  const b = fs.readFileSync(file);
  const rong = b.readUInt32BE(16), cao = b.readUInt32BE(20);
  const hAnh = chuThich ? h - 0.32 : h;
  const tl = Math.min(w / rong, hAnh / cao);
  const ww = rong * tl, hh = cao * tl;
  const x0 = x + (w - ww) / 2;
  const y0 = y + (hAnh - hh) / 2;
  s.addImage({ path: file, x: x0, y: y0, w: ww, h: hh });
  if (chuThich) s.addText(chuThich, { x, y: y0 + hh + 0.04, w, h: 0.28, fontSize: 10, italic: true, color: XAM, fontFace: FONT, align: "center", margin: 0 });
}

function bang(s, hang, x, y, w, colW, co = 11, rowH = 0.3) {
  s.addTable(hang.map((r, i) => r.map((t) => ({ text: t, options: i === 0 ? { bold: true, fill: { color: "E8EEF7" } } : {} }))),
    { x, y, w, colW, fontSize: co, fontFace: FONT, color: DEN, border: { type: "solid", pt: 0.6, color: "9AA5B1" }, rowH, valign: "middle", margin: 0.05 });
}

function cotTrai(s) {
  s.addShape(pres.shapes.RECTANGLE, { x: 0, y: 0, w: 3.4, h: 7.5, fill: { color: XANH }, line: { type: "none" } });
  s.addShape(pres.shapes.RECTANGLE, { x: 3.4, y: 0, w: 0.1, h: 7.5, fill: { color: "7FA6D9" }, line: { type: "none" } });
  s.addText("ĐẠI HỌC QUỐC GIA HÀ NỘI\nTRƯỜNG ĐẠI HỌC CÔNG NGHỆ", { x: 0.35, y: 0.6, w: 2.8, h: 1.0, fontSize: 13, bold: true, color: "FFFFFF", fontFace: FONT, margin: 0, lineSpacingMultiple: 1.2 });
  s.addShape(pres.shapes.OVAL, { x: 0.65, y: 2.55, w: 2.1, h: 2.1, fill: { color: "FFFFFF" }, line: { type: "none" } });
  s.addImage({ path: SH("logo.png"), x: 0.75, y: 2.65, w: 1.9, h: 1.9 });
  s.addText("Hà Nội, 11/2026", { x: 0.35, y: 6.6, w: 2.8, h: 0.4, fontSize: 13, color: "FFFFFF", fontFace: FONT, margin: 0 });
}

function khung(s, x, y, w, h) {
  s.addShape(pres.shapes.RECTANGLE, { x, y, w, h, fill: { color: "FFFFFF" }, line: { color: "9AA5B1", width: 0.75 } });
}

// Ô giải thích ký hiệu trong công thức
function kyhieu(s, dong, x, y, w, h, co = 11) {
  s.addShape(pres.shapes.RECTANGLE, { x, y, w, h, fill: { color: "F2F5FA" }, line: { color: "9AA5B1", width: 0.75 } });
  doan(s, ["# Ký hiệu trong công thức", ...dong], x + 0.12, y + 0.08, w - 0.24, h - 0.16, co);
}

// ===== Bìa =====
{
  const s = pres.addSlide();
  s.background = { color: "FFFFFF" };
  cotTrai(s);
  s.addText("Quản lý rủi ro trong dự án xây dựng dầu khí bằng mô hình PLS-SEM", { x: 4.2, y: 1.4, w: 8.6, h: 2.0, fontSize: 36, bold: true, color: DEN, fontFace: FONT, valign: "top", margin: 0 });
  s.addText("Bài báo: Kassem, M.A. (2022). Risk Management Assessment in Oil and Gas Construction Projects Using Structural Equation Modeling (PLS-SEM). Gases, 2(2), 33–60",
    { x: 4.2, y: 3.85, w: 8.4, h: 0.75, fontSize: 13, italic: true, color: DEN, fontFace: FONT, margin: 0 });
  s.addShape(pres.shapes.LINE, { x: 4.2, y: 4.9, w: 8.4, h: 0, line: { color: "B8C2CC", width: 0.75 } });
  s.addText("Sinh viên: Đàm Đại Dũng – 23020518\nGiảng viên: Nguyễn Thị Hậu", { x: 4.2, y: 5.1, w: 8.4, h: 0.9, fontSize: 18, color: DEN, fontFace: FONT, margin: 0, lineSpacingMultiple: 1.2 });
  s.addNotes("Giới thiệu bản thân và đề tài: bài báo của Kassem năm 2022 về đánh giá quản lý rủi ro trong dự án xây dựng dầu khí ở Yemen bằng mô hình PLS-SEM.");
}

// ===== 1. Tổng quan bài báo =====
{
  const s = slideMoi("Tổng quan bài báo", "Bài báo khảo sát 314 người làm dự án dầu khí ở Yemen về 51 yếu tố rủi ro chia 13 nhóm. Ba lớp phân tích: RII, ma trận xác suất – tác động, PLS-SEM. Kết luận chính: rủi ro bên ngoài ảnh hưởng mạnh hơn rủi ro nội bộ.");
  doan(s, [
    "Vấn đề nghiên cứu: dự án xây dựng dầu khí ở Yemen thường trễ tiến độ, vượt chi phí, chất lượng kém; câu hỏi đặt ra là nhóm rủi ro nào ảnh hưởng mạnh nhất tới thành công của dự án.",
    "Tác giả: Mukhtar A. Kassem; tạp chí Gases (MDPI), tập 2, số 2, tr. 33–60, năm 2022.",
    "Dữ liệu: phát 360 phiếu, thu 323, giữ 314 phiếu hợp lệ của chủ đầu tư, nhà thầu, tư vấn; 61 yếu tố ban đầu rút còn 51 sau khảo sát thử và tham vấn 4 chuyên gia.",
    "Thang đo: mỗi yếu tố chấm hai lần trên thang Likert 1–5 (xác suất và tác động); phần cuối đo 5 hậu quả EF1–EF5.",
    "Phương pháp: Cronbach's α → RII → ma trận xác suất – tác động (PIM) → PLS-SEM hai bậc (SmartPLS 3).",
    "Kết quả chính: rủi ro bên ngoài β = 0,673 lớn hơn nhiều rủi ro nội bộ β = 0,200; mô hình giải thích R² = 0,720; rủi ro đứng đầu theo RII là chính phủ bất ổn (0,578).",
    "Đóng góp: khung 13 nhóm rủi ro (7 nội bộ, 6 bên ngoài) và khuyến nghị cho chủ đầu tư, nhà thầu, tư vấn.",
  ], 0.45, 1.5, 7.3, 5.5, 15.5);
  anh(s, SH("bb_hinh1_vi.png"), 7.95, 1.5, 5.0, 5.5, "Hình 1 bài báo (vẽ lại): tổng quan tài liệu, còn 106 bài sau 3 vòng lọc");
}

// ===== Sơ đồ tư duy =====
{
  const s = slideMoi("Tóm tắt toàn cảnh chủ đề", "Bên trái là phần hiểu bài báo: khái niệm, khung quản lý rủi ro, phương pháp, mô hình. Bên phải là kết quả của bài báo và phần báo cáo làm thêm: tái hiện, phản biện, liên hệ thực tế.");
  doan(s, [
    "# Khái niệm nền tảng",
    "Dự án: nỗ lực tạm thời, tạo kết quả duy nhất.",
    "Rủi ro: hai chiều xác suất và tác động.",
    "Thành công dự án: thời gian, chi phí, chất lượng.",
    "# Khung quản lý rủi ro",
    "Tiêu chuẩn: PMBOK 6 (7 quy trình), PMBOK 7 (miền Uncertainty), ISO 31000:2018.",
    "# Phương pháp của bài báo",
    "Dữ liệu: khảo sát 314 phiếu, thang Likert 1–5.",
    "Công cụ: Cronbach's α, RII, ma trận xác suất – tác động, PLS-SEM (SmartPLS 3).",
    "# Mô hình nghiên cứu",
    "51 yếu tố, 13 nhóm: 7 nội bộ, 6 bên ngoài.",
    "5 hậu quả: trễ tiến độ, vượt chi phí, chất lượng kém, không đạt mục tiêu, dự án bị dừng.",
  ], 0.45, 1.5, 6.1, 5.5, 16);
  doan(s, [
    "# Kết quả chính",
    "Hệ số: rủi ro bên ngoài β = 0,673 lớn hơn nội bộ β = 0,200; R² = 0,72; GoF = 0,638.",
    "Rủi ro đứng đầu: chính phủ bất ổn, ước tính chi phí sai.",
    "# Tái hiện và phản biện",
    "Khớp: tính lại RII, AVE, CR, Q².",
    "Không đạt: Fornell–Larcker ở nhóm RM; AVE biến kết quả, GoF lệch.",
    "Chạy lại: trên dữ liệu mô phỏng và dữ liệu thật Aceh.",
    "# Liên hệ thực tế",
    "Hai dự án: Nhiệt điện Thái Bình 2, Lọc hóa dầu Nghi Sơn; đo độ trễ bằng MS Project.",
    "Ứng phó: kế hoạch cho 10 rủi ro hàng đầu theo PMBOK.",
  ], 6.85, 1.5, 6.05, 5.5, 16);
}

// ===== 2. Khái niệm và quy trình =====
{
  const s = slideMoi("Khái niệm rủi ro và quy trình quản lý rủi ro", "Rủi ro theo PMBOK và ISO 31000 có hai chiều xác suất và tác động. PMBOK 6 có bảy quy trình; bài báo nằm trong bước nhận diện và hai bước phân tích, báo cáo làm thêm bước ứng phó và giám sát.");
  doan(s, [
    "Dự án (PMBOK): nỗ lực tạm thời nhằm tạo ra sản phẩm, dịch vụ hoặc kết quả duy nhất; tính mới là nguồn gốc của rủi ro.",
    "Rủi ro (PMBOK): sự kiện hoặc điều kiện không chắc chắn, nếu xảy ra sẽ tác động tích cực hoặc tiêu cực tới mục tiêu dự án; ISO 31000: ảnh hưởng của sự không chắc chắn lên mục tiêu.",
    "Hai chiều đo: xác suất và tác động, cũng là hai trục của ma trận PIM và hai thành phần của RII.",
    "Thành công dự án: bài báo đo ngược qua 5 hậu quả xấu: trễ tiến độ, vượt chi phí, chất lượng kém, không đạt mục tiêu, dự án bị dừng.",
    "Đặc thù dầu khí: vốn lớn, nhiều bên (nhà nước, tổng thầu EPC (Engineering - Procurement - Construction), nhà cung cấp quốc tế), công nghệ phức tạp, gắn với chính trị và giá dầu.",
    "Bối cảnh bài báo: Yemen, nội chiến từ 2015 làm dừng phần lớn dự án dầu khí; cần nhớ khi đọc kết luận “rủi ro bên ngoài mạnh hơn nội bộ”.",
    "Chiến lược ứng phó mối đe dọa: báo cáo lên trên, né tránh, chuyển giao, giảm thiểu, chấp nhận.",
  ], 0.45, 1.5, 6.6, 5.5, 15);
  bang(s, [["TT", "Quy trình (PMBOK 6)", "Phạm vi"],
    ["1", "Lập kế hoạch quản lý rủi ro", "–"],
    ["2", "Nhận diện rủi ro", "Bài báo: 51 yếu tố"],
    ["3", "Phân tích định tính", "Bài báo: RII, PIM"],
    ["4", "Phân tích định lượng", "Bài báo: PLS-SEM"],
    ["5", "Lập kế hoạch ứng phó", "Báo cáo làm thêm"],
    ["6", "Thực hiện ứng phó", "–"],
    ["7", "Giám sát rủi ro", "Báo cáo: đo độ trễ bằng MS Project"]], 7.35, 1.9, 5.55, [0.5, 2.75, 2.3], 13, 0.55);
  s.addText("Bảy quy trình quản lý rủi ro (PMBOK 6) và phần việc của bài báo, của báo cáo", { x: 7.35, y: 6.45, w: 5.55, h: 0.3, fontSize: 10, italic: true, color: XAM, fontFace: FONT, align: "center", margin: 0 });
}

// ===== 3. 13 nhóm rủi ro và bảng hỏi =====
{
  const s = slideMoi("Thành phần: 13 nhóm rủi ro và thiết kế bảng hỏi", "51 yếu tố chia 13 nhóm: 7 nhóm nội bộ thuộc các bên tham gia dự án, 6 nhóm bên ngoài. Bảng hỏi xây dựng qua các bước: xác định dữ liệu, chọn cách khảo sát, thang đo, bản nháp, khảo sát thử, chuyên gia thẩm định.");
  bang(s, [["Rủi ro nội bộ (7 nhóm)", "Rủi ro bên ngoài (6 nhóm)"],
    ["CL – Chủ đầu tư", "EC – Kinh tế"],
    ["CO – Nhà thầu", "PO – Chính trị"],
    ["CN – Tư vấn", "LP – Người dân địa phương"],
    ["FD – Khả thi và thiết kế", "EN – Môi trường và an toàn"],
    ["TC – Đấu thầu và hợp đồng", "SE – An ninh"],
    ["RM – Nguồn lực và vật tư", "FM – Bất khả kháng"],
    ["MR – Quản lý dự án", ""]], 0.45, 1.5, 6.6, [3.3, 3.3], 13, 0.36);
  doan(s, [
    "Biến kết quả EF: ảnh hưởng tới thành công dự án, đo bằng EF1 trễ tiến độ, EF2 vượt chi phí, EF3 chất lượng kém, EF4 không đạt mục tiêu, EF5 dự án bị dừng.",
    "Độ tin cậy thang đo: Cronbach's α = K/(K−1)·(1 − Σσᵢ²/σ_T²), ngưỡng ≥ 0,7; theo Bảng 5 (khảo sát thử), cả 13 nhóm đạt (0,771–0,944).",
    "- K: số câu hỏi trong nhóm; σᵢ²: độ phân tán điểm của câu thứ i; σ_T²: độ phân tán tổng điểm cả nhóm; α càng gần 1 thì các câu càng đo cùng một ý.",
    "Người trả lời: phần lớn 30–50 tuổi, trên 10 năm kinh nghiệm; bài báo không nêu kinh nghiệm của 45 người (14,3%).",
    "Ví dụ câu hỏi: CL1 chậm ra quyết định, CL2 chính phủ bất ổn, FD4 ước tính chi phí sai, TC3 điều khoản hợp đồng không rõ, FM3 chiến tranh trong nước.",
  ], 0.45, 4.5, 6.6, 2.6, 12.5);
  anh(s, SH("bb_hinh2_vi.png"), 7.4, 1.45, 5.5, 3.1, "Hình 2 bài báo: các bước thiết kế bảng hỏi");
  anh(s, SH("bb_bang5.png"), 7.4, 4.6, 5.5, 2.5, "Bảng 5 bài báo: Cronbach's α của 13 nhóm (khảo sát thử)");
}

// ===== 4. RII và PIM =====
{
  const s = slideMoi("Cách hoạt động (1): RII và ma trận xác suất – tác động", "RII bằng tổng điểm chia cho 5 nhân số người, rồi nhân RII tác động với RII xác suất. Ví dụ chậm ra quyết định: 0,675 nhân 0,821 bằng 0,554. PIM đặt rủi ro vào lưới 5×5. Hai cách xếp hạng không trùng nhau.");
  doan(s, [
    "# Chỉ số tầm quan trọng tương đối (RII)",
    "Công thức: RII = ΣW / (A × N); RII tổng = RII_P × RII_I.",
    "- W: điểm 1–5 mỗi người chấm; ΣW: cộng điểm của cả 314 người; A = 5: điểm cao nhất; N = 314: số người; RII = điểm trung bình ÷ 5 (0,2–1); RII_P: RII xác suất; RII_I: RII tác động.",
    "Ví dụ CL1 chậm ra quyết định: 0,675 × 0,821 = 0,554 (hạng 4).",
    "Top 3: chính phủ bất ổn 0,578; ước tính chi phí sai 0,568; ước tính tiến độ sai 0,556.",
    "Kiểm tra lại: 10/10 RII tổng tính lại khớp với Bảng 7 của bài báo.",
    "# Ma trận xác suất – tác động (PIM)",
    "Cách tính: S = P × I; bài báo không nêu ngưỡng, báo cáo đặt: đỏ (S ≥ 15) né tránh, giảm thiểu; vàng (8–14) kiểm soát; xanh (< 8) theo dõi.",
    "- P: mức xác suất, I: mức tác động (1 rất thấp … 5 rất cao); S: điểm rủi ro, từ 1 đến 25.",
    "Nhận xét: mỗi trục chỉ 5 mức nên nhiều rủi ro trùng ô; năm rủi ro hạng 6–10 cùng ở ô (Cao, Cao).",
    "Không nhất quán: “chính phủ bất ổn” đứng đầu RII nhưng không có trong top 10 PIM; mức PIM ở Bảng 6 chỉ khớp 3/6 với RII ở Bảng 7.",
  ], 0.45, 1.45, 6.6, 3.95, 12.5);
  anh(s, SH("bb_hinh3_vi.png"), 0.45, 5.15, 6.6, 1.95, "Hình 3 bài báo: ma trận rủi ro");
  anh(s, SH("bb_bang6.png"), 7.3, 1.45, 5.6, 1.95, "Bảng 6 bài báo: PIM của 10 rủi ro hàng đầu");
  anh(s, KQ("ma_tran_pim_top10.png"), 7.3, 3.5, 5.6, 3.6, "10 rủi ro hàng đầu trên PIM");
}

// ===== 5. PLS-SEM khái niệm =====
{
  const s = slideMoi("Mô hình PLS-SEM hai bậc của bài báo", "Biến tiềm ẩn như rủi ro chủ đầu tư chỉ đo được qua câu hỏi. PLS-SEM ước lượng đồng thời mô hình đo lường và mô hình cấu trúc. Mô hình có hai bậc: 13 nhóm gom thành nội bộ và bên ngoài, cùng tác động lên ảnh hưởng tới thành công dự án.");
  doan(s, [
    "SEM: Structural Equation Modeling, mô hình phương trình cấu trúc; đo nhiều quan hệ nhân – quả cùng lúc giữa các khái niệm.",
    "CB-SEM: covariance-based, khớp ma trận hiệp phương sai; dùng để kiểm định lý thuyết, cần dữ liệu phân phối chuẩn và mẫu lớn.",
    "PLS-SEM: Partial Least Squares, bình phương tối thiểu riêng phần; tối đa phần giải thích được của biến kết quả, không cần phân phối chuẩn, chạy được mô hình nhiều biến.",
    "Biến tiềm ẩn: khái niệm không đo trực tiếp được (ví dụ rủi ro chủ đầu tư), đo qua các biến quan sát là câu hỏi CL1–CL6.",
    "Mô hình đo lường: quan hệ câu hỏi – nhóm (loading, AVE, CR).",
    "Mô hình cấu trúc: quan hệ giữa các nhóm, tức các giả thuyết (β, R², f², Q²).",
    "Lý do chọn: dữ liệu Likert không chuẩn, mô hình phức tạp (51 câu, 13 nhóm, 2 bậc), mục tiêu là tìm yếu tố ảnh hưởng lớn nhất.",
    "Bậc 1: 51 câu hỏi đo 13 nhóm rủi ro.",
    "Bậc 2: 7 nhóm gom thành rủi ro nội bộ, 6 nhóm thành rủi ro bên ngoài; hai khối cùng tác động lên EF.",
    "Giả thuyết: H1–H13 “nhóm X ảnh hưởng tới thành công dự án”; β dương nghĩa là rủi ro càng lớn thì dự án càng kém thành công.",
  ], 0.45, 1.45, 6.4, 5.6, 13);
  anh(s, SH("bb_hinh4_vi.png"), 6.95, 1.5, 6.0, 5.55, "Hình 4 bài báo: mô hình nghiên cứu (nguyên nhân – kết quả)");
}

// ===== 6. Thuật toán và tiêu chí =====
{
  const s = slideMoi("Cách hoạt động (2): thuật toán và tiêu chí đánh giá", "Thuật toán lặp tìm trọng số, sau đó bootstrap để có sai số chuẩn và t. Mô hình đo lường xét loading, CR, AVE, giá trị phân biệt; mô hình cấu trúc xét R², f², Q². Hình 6 của bài báo là quy tắc loại câu hỏi có loading thấp.");
  doan(s, [
    "# Thuật toán PLS (Mode A, lược đồ đường dẫn)",
    "~ (1) Khởi tạo trọng số bằng 1 → (2) xấp xỉ ngoài Yⱼ = Σ wₖⱼ·xₖⱼ → (3) xấp xỉ trong Zⱼ = Σ eⱼᵢ·Yᵢ → (4) cập nhật wₖⱼ = cov(xₖⱼ, Zⱼ) → (5) lặp tới khi thay đổi < 10⁻⁷; β là hệ số hồi quy OLS giữa các biến tiềm ẩn.",
    "Bootstrap: rút 5000 mẫu có hoàn lại, t = β / SE(β); giả thuyết được ủng hộ khi |t| > 1,96.",
    "# Mô hình đo lường",
    "Ngưỡng: loading ≥ 0,708; 0,70 ≤ CR ≤ 0,95; AVE ≥ 0,5.",
    "Giá trị phân biệt: Fornell–Larcker (√AVE lớn hơn mọi tương quan); HTMT < 0,85 (Henseler, 2015).",
    "# Mô hình cấu trúc",
    "R²: 0,75 / 0,50 / 0,25 là mạnh / trung bình / yếu; f² = (R²_có − R²_bỏ)/(1 − R²_có): 0,02 / 0,15 / 0,35.",
    "Q²: Q² = 1 − SSE/SSO bằng blindfolding, cần Q² > 0.",
    "GoF: = √(AVE trung bình × R² trung bình), bài báo dùng ngưỡng 0,36, nhưng không còn được khuyến nghị.",
  ], 0.45, 1.5, 7.0, 5.5, 14);
  anh(s, SH("bb_hinh6_vi.png"), 7.65, 1.4, 5.3, 2.95, "Hình 6 bài báo (vẽ lại): quy tắc giữ hoặc loại câu hỏi");
  kyhieu(s, [
    "xₖⱼ, wₖⱼ: điểm và trọng số của câu hỏi k thuộc nhóm j.",
    "Yⱼ, Zⱼ: điểm nhóm j tính từ câu hỏi của nó; điểm nhóm j đoán từ các nhóm nối với nó.",
    "eⱼᵢ, cov: trọng số giữa hai nhóm; mức hai biến cùng tăng, cùng giảm.",
    "SE, t: β dao động bao nhiêu qua 5000 lần rút mẫu; β gấp mấy lần SE.",
    "AVE, CR: trung bình loading²; độ tin cậy cả nhóm tính từ loading.",
    "HTMT: tương quan khác nhóm ÷ tương quan cùng nhóm.",
    "R²_có, R²_bỏ: R² khi có và khi bỏ một nhóm.",
    "SSE, SSO: sai số khi đoán phần dữ liệu bị che; độ lớn phần dữ liệu thật.",
  ], 7.65, 4.45, 5.3, 2.6, 10.5);
}

// ===== 7. Kết quả bài báo =====
{
  const s = slideMoi("Kết quả của bài báo", "Mô hình đo lường đạt các ngưỡng. Hệ số khối bên ngoài 0,673, khối nội bộ 0,200, R² 0,72. f² của khối bên ngoài 0,471 là lớn, khối nội bộ 0,042 là nhỏ. Bảng 11 cho cả 13 hệ số có t từ 26 đến 44, nhưng phần thảo luận lại viết H5 không được ủng hộ.");
  doan(s, [
    "# Mô hình đo lường",
    "Độ tin cậy: cả 13 nhóm đạt α, CR, AVE theo bài báo; Q² (Bảng 14): EF 0,369; bên ngoài 0,590; nội bộ 0,527, đều > 0.",
    "# Mô hình cấu trúc (Bảng 11–13)",
    "Rủi ro bên ngoài → EF: β = 0,673; t = 10,495; f² = 0,471 (lớn).",
    "Rủi ro nội bộ → EF: β = 0,200; t = 3,121; f² = 0,042 (nhỏ).",
    "Độ giải thích: R² = 0,720; GoF = 0,638.",
    "- β: khối tăng 1 đơn vị chuẩn thì hậu quả tăng β đơn vị; t = β/SE, > 1,96 là có ý nghĩa; f²: mức R² giảm khi bỏ khối (≥ 0,35 lớn, < 0,15 nhỏ); R²: % hậu quả được giải thích; Q² > 0: dự báo được.",
    "Nhóm mạnh nhất: chính trị PO 0,236; kinh tế EC 0,231; quản lý dự án MR 0,213; khả thi và thiết kế FD 0,197.",
    "Nhóm yếu nhất: tư vấn CN 0,097; nhà thầu CO 0,114; đấu thầu và hợp đồng TC 0,143.",
    "13 giả thuyết: Bảng 11 cho p ≤ 0,001, t từ 26,25 đến 44,08; nhưng phần thảo luận viết H5 không được ủng hộ.",
    "# Kết luận của tác giả",
    "~ Ở Yemen, rủi ro bên ngoài (chính trị, kinh tế, an ninh) mạnh hơn rủi ro nội bộ; khuyến nghị chủ đầu tư lập kế hoạch quản lý rủi ro, theo dõi rủi ro suốt vòng đời dự án, ra quyết định nhanh hơn, không chậm thanh toán, hạn chế thay đổi giữa chừng.",
  ], 0.45, 1.5, 6.4, 5.55, 13);
  anh(s, SH("bb_hinh8_vi.png"), 7.05, 1.5, 5.9, 5.5, "Hình 8 bài báo (vẽ lại): hệ số đường dẫn của các nhóm");
}

// ===== 8. Ứng dụng, ưu nhược, xu hướng =====
{
  const s = slideMoi("Ứng dụng, ưu điểm, hạn chế và xu hướng", "PLS-SEM dùng nhiều trong marketing, hệ thống thông tin và quản lý xây dựng. Ưu điểm: không cần phân phối chuẩn, mô hình nhiều bậc. Hạn chế: thiên lệch loading và hệ số, không có chỉ số phù hợp toàn cục. Xu hướng: PLSpredict, HTMT, công cụ mã nguồn mở.");
  const o = [
    [0.45, 1.5, "Ứng dụng", ["Marketing, hệ thống thông tin, quản trị chiến lược.", "Quản lý xây dựng: mô hình hóa nguyên nhân chậm tiến độ, vượt chi phí, rủi ro dự án (như bài báo).", "Kết hợp với RII, PIM: RII, PIM trả lời “rủi ro nào quan trọng”; PLS-SEM trả lời “nhóm nào ảnh hưởng tới kết quả và mạnh đến đâu”."]],
    [6.75, 1.5, "Ưu điểm", ["Không cần dữ liệu phân phối chuẩn, hợp với thang Likert.", "Chạy được mô hình nhiều biến, nhiều bậc (51 câu, 13 nhóm, 2 bậc).", "Có sẵn phần mềm: SmartPLS, seminr (R)."]],
    [0.45, 4.3, "Hạn chế", ["Loading thường bị ước lượng cao, hệ số đường dẫn bị ước lượng thấp (PLSc khắc phục).", "Không có chỉ số phù hợp toàn cục được thừa nhận; GoF không phân biệt mô hình đúng, sai.", "Mô hình bậc cao có nhiều cách ước lượng, cho kết quả khác nhau.", "Dữ liệu cắt ngang không đủ khẳng định nhân quả."]],
    [6.75, 4.3, "Xu hướng", ["Đánh giá dự báo ngoài mẫu bằng PLSpredict (Shmueli, 2019).", "Dùng HTMT thay Fornell–Larcker (Henseler, 2015).", "Chuẩn hóa cách ước lượng mô hình bậc cao (lặp chỉ báo, hai giai đoạn).", "Dùng công cụ mã nguồn mở như seminr (R)."]],
  ];
  o.forEach(([x, y, t, ds]) => {
    khung(s, x, y, 6.1, 2.65);
    doan(s, ["# " + t, ...ds], x + 0.15, y + 0.1, 5.8, 2.45, 15);
  });
}

// ===== 9. Tái hiện: số liệu công bố, mô phỏng, cỡ mẫu =====
{
  const s = slideMoi("Tái hiện (1): số liệu công bố, mô phỏng và cỡ mẫu", "Tác giả không công bố dữ liệu nên tái hiện theo ba hướng. Hướng 1 tính lại từ các bảng đã in: RII, AVE, CR, Q² khớp, nhưng Fornell–Larcker không đạt ở nhóm RM và AVE biến kết quả lệch. Hướng 2 chạy lại trên 314 phiếu mô phỏng: sai số chuẩn hai đường bậc 2 trùng bài báo, nhưng hệ số và t của 13 nhóm không tái hiện được. Muốn sai số 0,003–0,006 như bài báo cần khoảng 34.500 đến 138.000 phiếu.");
  doan(s, [
    "Vấn đề: bài báo không công bố dữ liệu gốc. Ba hướng: (1) kiểm tra số liệu đã in; (2) chạy lại quy trình trên 314 phiếu mô phỏng; (3) làm 4 bước của bài báo trên dữ liệu thật Aceh.",
    "# Hướng 1: số liệu đã công bố",
    "Khớp: RII 10/10; AVE, CR 13/13; Q² 3/3; R², f² nhất quán với ma trận tương quan.",
    "Không đạt: Fornell–Larcker ở nhóm RM (0,845 > √AVE 0,833); AVE biến kết quả 0,494 (bài in 0,549).",
    "# Hướng 2: 314 phiếu mô phỏng",
    "Trùng bài báo: SE của hai đường bậc 2 ≈ 0,064; Q² gần như trùng.",
    "Không tái hiện được: hệ số 13 nhóm chỉ 0,03–0,12, t = 4,6–7,8 (bài báo 26–44); HTMT vượt 0,85 ở 3 cặp.",
    "Cỡ mẫu: SE giảm theo 1/√n, ở n = 314 SE = 0,063; muốn SE 0,003–0,006 như bài báo cần khoảng 34.500–138.000 phiếu.",
    "- n: số phiếu; SE: sai số chuẩn; tăng số phiếu 4 lần thì SE giảm một nửa; n cần ≈ 314 × (0,063 ÷ SE muốn)²; √AVE: căn bậc hai của AVE.",
  ], 0.45, 1.5, 6.6, 5.5, 14);
  anh(s, HINH("quy_trinh_tai_hien.png"), 7.3, 1.5, 5.65, 3.0, "Quy trình tái hiện ba hướng");
  anh(s, KQ("tn_co_mau.png"), 7.3, 4.55, 5.65, 2.5, "Sai số chuẩn theo cỡ mẫu");
}

// ===== 10. Tái hiện: dữ liệu thật Aceh =====
{
  const s = slideMoi("Tái hiện (2): áp dụng trên dữ liệu thật Aceh", `Dữ liệu Rauzana trên Mendeley Data, 68 nhà thầu ở Aceh chấm 60 nguyên nhân chậm trễ. Làm đúng bốn bước như Kassem. R² ${so(aceh.r2)}, β nội bộ ${so(aceh.bINT)}, bên ngoài ${so(aceh.bEXT)}: hai khối mạnh ngang nhau, khác Yemen. t chỉ khoảng 2–3.`);
  doan(s, [
    "Dữ liệu: Rauzana (2021), Mendeley Data, giấy phép CC BY: 68 nhà thầu ở Aceh (Indonesia) chấm 60 nguyên nhân chậm tiến độ, chia 10 nhóm X1–X10.",
    "Bước 1 – mô tả, α: đọc dữ liệu khớp bài gốc (α từ 0,638 đến 0,944).",
    `Bước 2 – RII: top 3 là ${aceh.rii.map((r) => `${r.yeu_to.toLowerCase()} (${so(r.rii, 3)})`).join("; ")}.`,
    "Bước 3 – PIM: không làm được vì bảng hỏi không hỏi xác suất (ghi rõ trong báo cáo).",
    `Bước 4 – PLS-SEM bậc 2: loại 5 câu loading thấp theo quy tắc Hình 6 của bài báo, sau đó CR, AVE, cross-loading, Fornell–Larcker đều đạt; β nội bộ = ${so(aceh.bINT, 3)} (t = ${so(aceh.tINT)}), β bên ngoài = ${so(aceh.bEXT, 3)} (t = ${so(aceh.tEXT)}), R² = ${so(aceh.r2)}.`,
    `Giả thuyết: chấp nhận ${aceh.chapNhan.length}/${aceh.soGt} (p < 0,05): ${aceh.chapNhan.join(", ")}.`,
    "So với Kassem: hai khối mạnh ngang nhau, không phải bên ngoài mạnh hơn hẳn; t chỉ khoảng 2–3, không phải 26–44; nhóm bên ngoài mạnh nhất là Chính trị, với câu điểm cao nhất là chậm phê duyệt ngân sách, không phải xung đột.",
  ], 0.45, 1.5, 6.6, 5.5, 14);
  anh(s, KQ("aceh_rii_top10.png"), 7.3, 1.5, 5.65, 2.8, "10 nguyên nhân có RII cao nhất (Aceh)");
  anh(s, KQ("th_aceh_gia_thuyet.png"), 7.3, 4.4, 5.65, 2.65, "Hệ số và khoảng tin cậy 95% của H1–H10");
}

// ===== 12. Hai ví dụ thực tế =====
{
  const s = slideMoi("Hai ví dụ thực tế: Thái Bình 2 và Nghi Sơn", "Thái Bình 2: tổng mức đầu tư tăng 32,7%, thanh tra kết luận chỉ định thầu sai luật, tổng thầu thiếu năng lực. Nghi Sơn: lỗi mối hàn làm chậm khoảng 16 tháng; khi vận hành gặp giá dầu, COVID, hợp đồng bao tiêu. Ở giai đoạn xây dựng, các nguyên nhân mà nguồn nêu đều thuộc rủi ro nội bộ theo cách xếp nhóm của báo cáo, khác với Yemen.");
  doan(s, [
    "# Ví dụ 1: Nhiệt điện Thái Bình 2 (PVN)",
    "Chi phí: tổng mức đầu tư 31.505,4 tỷ đồng (2010) → 41.799,1 tỷ đồng sau 2 lần điều chỉnh, tăng 32,7%; lãi vay 81,867 triệu USD giai đoạn 2016–2019.",
    "Tiến độ: gói EPC 45 tháng từ 2011; gần như dừng thi công từ 8/2018; khánh thành 27/4/2023.",
    "Thanh tra Chính phủ (2020): chỉ định PVC làm tổng thầu khi chưa đủ điều kiện, trái Luật Đấu thầu; PVC chưa làm tổng thầu EPC dự án tương tự.",
    "# Ví dụ 2: Lọc hóa dầu Nghi Sơn",
    "Quy mô: khoảng 9–9,2 tỷ USD, 200.000 thùng/ngày; tổng thầu EPC do JGC đứng đầu.",
    "Xây dựng: lỗi mối hàn và lỗi thi công; chạy thử chậm 54% (1/2018); vận hành thương mại chậm khoảng 16 tháng.",
    "Vận hành: giá dầu, COVID-19, hợp đồng bao tiêu 15 năm; lỗ lũy kế hơn 61.000 tỷ đồng; năm 2022 giảm 20% công suất.",
    "# Đối chiếu với bài báo",
    "~ Giai đoạn xây dựng: nguyên nhân mà nguồn nêu đều thuộc rủi ro nội bộ (Thái Bình 2: CL, CO, TC; Nghi Sơn: CO), khác với Yemen; giai đoạn vận hành của Nghi Sơn thì rủi ro kinh tế, hợp đồng là chính (việc xếp nhóm là diễn giải của báo cáo).",
  ], 0.45, 1.5, 7.0, 5.5, 13.5);
  anh(s, KQ("bd_thai_binh_2.png"), 7.65, 1.5, 5.3, 2.45, "Tổng mức đầu tư và tiến độ Thái Bình 2");
  bang(s, [["Nhóm", "Thái Bình 2", "Nghi Sơn"],
    ["CL", "Chỉ định thầu khi chưa đủ điều kiện", "PVN thanh toán sớm, đàm phán tái cơ cấu (vận hành)"],
    ["CO", "PVC thiếu năng lực tổng thầu EPC", "Lỗi mối hàn, lỗi thi công"],
    ["TC", "Chỉ định thầu sai luật", "Bao tiêu 15 năm, cơ chế giá (vận hành)"],
    ["MR", "Tiến độ kéo dài nhiều năm (hệ quả)", "Sai phạm tài chính tại Ban QLDA (vận hành)"],
    ["EC", "Lãi vay 81,867 triệu USD", "Giá dầu, nhu cầu xăng giảm"]], 7.65, 4.1, 5.2, [0.6, 2.3, 2.3], 10.5, 0.42);
}

// ===== 13. MS Project =====
{
  const s = slideMoi("Phân tích tiến độ hai dự án bằng MS Project", "Bài báo đo trễ tiến độ bằng cảm nhận. Em nhập các mốc có nguồn vào MS Project với nhiều baseline và ngày thực tế. Nghi Sơn trễ 502 ngày ở mốc vận hành thương mại; Thái Bình 2 khánh thành muộn khoảng 8,4 năm so với mốc ước tính của gói EPC.");
  doan(s, [
    "Mục đích: bài báo đo “trễ tiến độ” bằng cảm nhận Likert; ở đây đo trực tiếp bằng số ngày theo cách so sánh kế hoạch với thực tế (as-planned vs as-built).",
    "Cách làm: nhập các mốc có nguồn chính thống vào MS Project (file XML); Nghi Sơn 4 baseline (1/2013, 2/2017, 2/2018, 8/2018), Thái Bình 2 hai baseline; có ngày thực tế, liên kết FS, chi phí, trường Text1 ghi nhóm rủi ro.",
    "Công thức: Độ trễ = Ngày thực tế − Ngày baseline (cột Finish Variance, lịch 7 ngày).",
    "- Baseline: ngày xong theo kế hoạch đã lưu; Finish Variance dương là trễ; Cost Variance = chi phí thực tế − chi phí kế hoạch.",
    "Nghi Sơn: hoàn thành cơ khí 30/4/2017 − 31/12/2016 = +120 ngày; vận hành thương mại 14/11/2018 − 30/6/2017 = +502 ngày (≈ 16,5 tháng); kế hoạch 2/2017 vẫn vỡ 318 ngày.",
    "Thái Bình 2: khánh thành 27/4/2023 − 30/11/2014 (ước tính: khởi công + 45 tháng) = +3070 ngày ≈ 8,4 năm; Cost Variance 10.293,7 tỷ đồng (32,7%).",
    "Nhận xét: ở Nghi Sơn chỉ hai kế hoạch lập sát mốc (2/2018, 8/2018) mới đạt; độ trễ đo khách quan bổ sung được cho dữ liệu tự đánh giá của bài báo.",
  ], 0.45, 1.5, 5.55, 5.5, 13.5);
  anh(s, SH("ms_nghi_son_variance_bang.png"), 6.2, 1.5, 6.75, 2.6, "Bảng Variance của Nghi Sơn trên MS Project (cột Chênh lệch = Finish Variance)");
  anh(s, path.join(ROOT, "report", "hinh", "chup", "ms_thai_binh_2_tracking.png"), 6.2, 4.2, 6.75, 2.85, "Tracking Gantt của Thái Bình 2 trên MS Project");
}

// ===== 14. Kế hoạch ứng phó =====
{
  const s = slideMoi("Phân tích mở rộng: kế hoạch ứng phó rủi ro", "Bài báo dừng ở xếp hạng. Theo PMBOK, bước tiếp theo là lập kế hoạch ứng phó. Cả 10 rủi ro đều ở vùng đỏ nên cần thêm tiêu chí khả năng kiểm soát: 4 rủi ro ngoài tầm kiểm soát chỉ có thể chuyển giao, báo cáo lên trên.");
  bang(s, [["Mã", "Rủi ro", "Chiến lược", "Hành động chính"],
    ["CL2", "Chính phủ bất ổn", "Báo cáo lên trên, chấp nhận chủ động", "Dự phòng thời gian cho các mốc cần nhà nước phê duyệt"],
    ["FD4", "Ước tính chi phí sai", "Giảm thiểu", "Ước tính ba điểm, thẩm tra dự toán độc lập"],
    ["FD5", "Ước tính tiến độ sai", "Giảm thiểu", "PERT, phân tích đường găng, dự phòng việc găng"],
    ["CL1", "Chậm ra quyết định", "Giảm thiểu", "Ma trận RACI, thời hạn phê duyệt trong hợp đồng"],
    ["PO1", "Bất ổn chính trị", "Chuyển giao, báo cáo lên trên", "Bảo hiểm rủi ro chính trị, điều khoản ổn định"],
    ["FM3", "Chiến tranh trong nước", "Chuyển giao, chấp nhận chủ động", "Bất khả kháng, kế hoạch tạm dừng và sơ tán"],
    ["TC3", "Hợp đồng không rõ", "Né tránh", "Mẫu hợp đồng chuẩn (FIDIC), rà soát pháp lý"],
    ["RM1", "Thiếu lao động", "Giảm thiểu", "Kế hoạch nguồn lực sớm, đào tạo lao động"],
    ["FD1", "Khả thi không đúng", "Né tránh", "Thẩm tra độc lập, cổng phê duyệt"],
    ["EC1", "Khủng hoảng kinh tế", "Chuyển giao, giảm thiểu", "Điều chỉnh giá, phòng ngừa tỷ giá"]], 0.45, 1.45, 7.9, [0.65, 2.0, 2.0, 3.25], 10.5, 0.4);
  doan(s, [
    "Cơ sở: PMBOK có 5 chiến lược cho mối đe dọa; bài báo chỉ đưa khuyến nghị chung cho từng bên.",
    "Nhận xét 1: quy đổi từ RII (0,6–0,8 là mức 4, 0,8–1 là mức 5) thì cả 10 rủi ro có P × I (P: xác suất, I: tác động) từ 16 đến 20, cùng vùng đỏ, nên PIM không giúp xếp ưu tiên.",
    "Nhận xét 2: 4/10 rủi ro (CL2, PO1, FM3, EC1) nằm ngoài tầm kiểm soát của dự án.",
    "Nhận xét 3: 6 rủi ro còn lại người quản lý dự án tác động được, trong đó 3 rủi ro khả thi và thiết kế (FD1, FD4, FD5) thuộc các quy trình lập kế hoạch của quản lý dự án.",
    "Sổ đăng ký rủi ro (file Excel): nguyên nhân, dấu hiệu cảnh báo, chỉ số theo dõi.",
  ], 8.6, 1.5, 4.25, 5.55, 13.5);
}

// ===== 15. Phản biện và kết luận =====
{
  const s = slideMoi("Đánh giá phản biện và kết luận", "Điểm mạnh: kết hợp ba lớp phân tích, mẫu đủ lớn, khung 13 nhóm dùng lại được, tính toán cơ bản đúng. Hạn chế: không công bố dữ liệu, giá trị phân biệt không đạt, 13 giả thuyết không tái hiện được. Kết luận tổng quát dùng được; kết luận từng nhóm cần kiểm chứng.");
  khung(s, 0.45, 1.45, 4.1, 3.25);
  doan(s, ["# Điểm mạnh", "Kết hợp RII, PIM và PLS-SEM trên cùng dữ liệu.", "314 phiếu, đúng đối tượng chủ đầu tư, nhà thầu, tư vấn.", "Khung 13 nhóm rủi ro dùng lại được (Thái Bình 2, Nghi Sơn).", "RII, AVE, CR, Q² tính lại khớp."], 0.6, 1.55, 3.85, 3.4, 14.5);
  khung(s, 4.7, 1.45, 4.1, 3.25);
  doan(s, ["# Hạn chế", "Không công bố dữ liệu, không báo cáo HTMT.", "Fornell–Larcker không đạt ở RM; AVE biến kết quả lệch.", "13 giả thuyết t = 26–44 không tái hiện được.", "Dùng GoF; mâu thuẫn trình bày (H5, Q²).", "Cỡ mẫu không thống nhất giữa các bài (314 và 357); chỉ khảo sát Yemen thời kỳ xung đột."], 4.85, 1.55, 3.85, 3.4, 14.5);
  doan(s, [
    "# Kết luận",
    "Kết luận chính nhất quán với số liệu đã công bố: ở Yemen rủi ro bên ngoài mạnh hơn nội bộ.",
    "Kết luận cho từng nhóm cần thận trọng: t quá lớn so với 314 phiếu.",
    "Ở Thái Bình 2, Nghi Sơn, nguyên nhân giai đoạn xây dựng mà nguồn nêu đều thuộc rủi ro nội bộ; ở Aceh hai khối ngang nhau.",
    "Hướng tiếp: công bố dữ liệu, dùng HTMT, PLSpredict, thêm biến kết quả khách quan (độ trễ đo bằng MS Project), thêm chiều giai đoạn dự án.",
  ], 0.45, 4.85, 8.35, 2.2, 14);
  anh(s, KQ("bd_fornell_larcker.png"), 9.05, 1.45, 3.9, 3.45, "Fornell–Larcker tính lại từ Bảng 8–9");
  anh(s, KQ("th_sai_so_chuan.png"), 9.05, 5.05, 3.9, 2.0, "SE suy ra từ Bảng 11");
}

// ===== Cảm ơn =====
{
  const s = pres.addSlide();
  s.background = { color: "FFFFFF" };
  cotTrai(s);
  s.addText("Em xin cảm ơn cô\nvà các bạn đã theo dõi", { x: 4.2, y: 2.75, w: 8.6, h: 2.0, fontSize: 40, bold: true, color: DEN, fontFace: FONT, valign: "middle", margin: 0 });
}

const OUT = path.join(ROOT, "slides", "thuyet-trinh.pptx");
pres.writeFile({ fileName: OUT }).then(() => console.log("Đã tạo", OUT, "–", sv, "slide nội dung (không tính bìa, cảm ơn)"));
