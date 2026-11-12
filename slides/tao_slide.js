// Tạo slide thuyết trình báo cáo giữa kỳ (bìa + 22 slide nội dung + cảm ơn).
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
const HV = require("./hinh_ve.js")(pres, FONT);
const mpTong = Object.fromEntries(docCsv("mp_tong_hieu_ung.csv").map((r) => [r.tu, r]));
const mpKhoi = Object.fromEntries(docCsv("mp_he_so_duong_dan.csv").filter((r) => r.den === "INT" || r.den === "EXT").map((r) => [r.tu, +r.t]));

let sv = 0;
function slideMoi(tieuDe, ghiChu) {
  const s = pres.addSlide();
  s.background = { color: "FFFFFF" };
  s.addShape(pres.shapes.RECTANGLE, { x: 0, y: 0, w: W, h: 0.12, fill: { color: XANH }, line: { type: "none" } });
  s.addText(tieuDe, { x: 0.45, y: 0.3, w: 12.4, h: 0.8, fontSize: 27, bold: true, color: DEN, fontFace: FONT, valign: "middle", margin: 0 });
  s.addShape(pres.shapes.LINE, { x: 0.45, y: 1.17, w: W - 0.9, h: 0, line: { color: "B8C2CC", width: 0.75 } });
  s.addShape(pres.shapes.LINE, { x: 0.45, y: 7.13, w: W - 0.9, h: 0, line: { color: "B8C2CC", width: 0.75 } });
  s.addText(`${++sv} / 22`, { x: W - 1.45, y: 7.17, w: 1.0, h: 0.26, fontSize: 9, color: XAM, fontFace: FONT, align: "right", margin: 0 });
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
  const s = slideMoi("Tổng quan bài báo", "Bài báo hỏi: rủi ro nào làm dự án xây dựng dầu khí ở Yemen kém thành công, và mạnh đến đâu. Khảo sát 314 người, phân tích bằng RII, ma trận xác suất – tác động và PLS-SEM. Kết quả: rủi ro bên ngoài mạnh hơn rủi ro nội bộ.");
  doan(s, [
    "Bài báo: Kassem, M.A. (2022), Gases (MDPI), 2(2): 33–60.",
    "Câu hỏi: rủi ro nào làm dự án xây dựng dầu khí ở Yemen kém thành công, và mạnh đến đâu?",
    "Dữ liệu: 314 phiếu của chủ đầu tư, nhà thầu, tư vấn; 51 yếu tố rủi ro, 13 nhóm.",
    "Phương pháp: RII → ma trận xác suất – tác động → PLS-SEM hai bậc.",
    "Kết quả: rủi ro bên ngoài (β = 0,673) mạnh hơn nội bộ (β = 0,200); mô hình giải thích 72% (R² = 0,720).",
  ], 0.45, 1.6, 6.9, 5.4, 17);
  HV.hinh1(s, 7.75, 1.6, 5.15, 5.4, "Hình 1 bài báo: tổng quan tài liệu qua 4 giai đoạn");
}

// ===== 2. Bối cảnh và vấn đề =====
{
  const s = slideMoi("Bối cảnh và vấn đề bài báo giải quyết", "Dự án dầu khí rủi ro cao; ở Yemen 47% dự án vượt cả tiến độ lẫn chi phí. Nghiên cứu trước chỉ xếp hạng rủi ro. Bài báo lấp khoảng trống bằng mô hình nhân – quả giữa rủi ro và thành công dự án.");
  khung(s, 0.45, 1.45, 6.1, 4.0);
  doan(s, [
    "# Bối cảnh",
    "Nước kém phát triển: dự án vượt chi phí và thời gian có khi trên 100%.",
    "Dự án dầu khí: vốn lớn, nhiều bên, công nghệ cao.",
    "Yemen: 47% dự án vượt cả tiến độ lẫn chi phí; xung đột từ 2015 làm dừng phần lớn dự án dầu khí.",
  ], 0.65, 1.6, 5.7, 3.8, 17.5);
  khung(s, 6.8, 1.45, 6.1, 4.0);
  doan(s, [
    "# Vấn đề",
    "Nghiên cứu trước chủ yếu xếp hạng rủi ro (RII) hoặc dùng CB-SEM.",
    "Chưa có nghiên cứu quan hệ nhân – quả giữa rủi ro và kết quả dự án dầu khí ở Yemen.",
    "# Bài báo giải quyết",
    "Dựng mô hình định lượng nối rủi ro với thành công dự án, rồi đưa khuyến nghị.",
  ], 7.0, 1.6, 5.7, 3.8, 17.5);
}

// ===== 3. Mục tiêu và giả thuyết =====
{
  const s = slideMoi("Mục tiêu và giả thuyết nghiên cứu", "Mục tiêu chính là mô hình giải thích quan hệ giữa nguyên nhân rủi ro và thành công dự án. Bốn mục tiêu cụ thể gắn với bốn nhóm phương pháp. Mười ba giả thuyết: mỗi nhóm rủi ro ảnh hưởng tới thành công dự án.");
  doan(s, [
    "# Mục tiêu chính",
    "~ Xây dựng mô hình giải thích quan hệ giữa nguyên nhân rủi ro và thành công của dự án.",
    "# Mục tiêu cụ thể",
    "MT1: xác định rủi ro phổ biến nhất.",
    "MT2: đưa ra khung rủi ro.",
    "MT3: đánh giá, phân loại rủi ro.",
    "MT4: mô hình nhân – quả rủi ro → thành công.",
    "# 13 giả thuyết",
    "~ H1–H13: mỗi nhóm rủi ro ảnh hưởng tới thành công dự án.",
  ], 0.45, 1.5, 6.6, 5.55, 16);
  bang(s, [["Mục tiêu", "Phương pháp", "Công cụ"],
    ["1", "Tổng quan tài liệu", "Bài báo, sách"],
    ["2", "Tổng quan, khảo sát thử, chuyên gia", "Bảng hỏi"],
    ["3", "Thống kê và xếp hạng", "SPSS, RII, PIM"],
    ["4", "Mô hình phương trình cấu trúc", "PLS-SEM"]], 7.4, 2.0, 5.5, [1.0, 2.8, 1.7], 14, 0.6);
  s.addText("Bảng 4 bài báo: phương pháp và công cụ cho từng mục tiêu", { x: 7.4, y: 5.15, w: 5.5, h: 0.3, fontSize: 10, italic: true, color: XAM, fontFace: FONT, align: "center", margin: 0 });
}

// ===== 4. Khái niệm =====
{
  const s = slideMoi("Khái niệm rủi ro và quản lý rủi ro trong bài báo", "Rủi ro là tổn thất hoặc kết quả bất ngờ; điểm rủi ro bằng xác suất nhân tác động. Bảng 1 liệt kê 22 kỹ thuật quản lý rủi ro; bài báo chọn RII, ma trận xác suất – tác động và bổ sung PLS-SEM.");
  doan(s, [
    "Rủi ro: thất bại, tổn thất hoặc kết quả bất ngờ; trong xây dựng là mối đe dọa do ràng buộc vốn và thời gian.",
    "Quản lý rủi ro: né tránh, giảm, kiểm soát rủi ro để ưu tiên nguồn lực.",
    "Điểm rủi ro: xác suất × tác động.",
    "Thành công dự án: thời gian, chi phí, chất lượng; đo ngược qua 5 hậu quả xấu.",
    "Lựa chọn của bài báo (từ Bảng 1): RII và ma trận xác suất – tác động để xếp hạng, thêm PLS-SEM để đo quan hệ nhân – quả.",
  ], 0.45, 1.6, 6.9, 5.4, 16);
  anh(s, SH("bb_bang1.png"), 7.7, 1.45, 5.2, 5.6, "Bảng 1 bài báo: các kỹ thuật quản lý rủi ro");
}

// ===== 5. Đặc trưng =====
{
  const s = slideMoi("Đặc trưng của nghiên cứu", "Mỗi rủi ro chấm hai chiều; ba bên cùng trả lời; ba lớp phân tích nối tiếp; mô hình hai bậc; thành công đo bằng hậu quả.");
  doan(s, [
    "Hai chiều: mỗi rủi ro chấm cả xác suất và tác động (Likert 1–5).",
    "Ba bên: chủ đầu tư, nhà thầu, tư vấn cùng trả lời.",
    "Ba lớp phân tích: RII xếp hạng → PIM chia vùng → PLS-SEM đo quan hệ.",
    "Hai bậc: 13 nhóm gom thành rủi ro nội bộ và bên ngoài.",
    "Đo thành công bằng hậu quả: trễ, vượt chi phí, chất lượng kém, không đạt mục tiêu, dừng dự án.",
  ], 0.45, 1.6, 6.0, 5.4, 16.5);
  HV.quyTrinh(s, 6.75, 1.55, 6.15, 5.4, "Quy trình nghiên cứu của bài báo (tóm tắt từ Mục 3)");
}

// ===== 6. Thành phần =====
{
  const s = slideMoi("Thành phần: 13 nhóm rủi ro và 5 hậu quả", "51 yếu tố chia 13 nhóm: 7 nội bộ, 6 bên ngoài. Biến kết quả đo bằng 5 hậu quả. Bảng 5: Cronbach's alpha của các nhóm từ 0,771 đến 0,944.");
  bang(s, [["Rủi ro nội bộ (7 nhóm)", "Rủi ro bên ngoài (6 nhóm)"],
    ["CL – Chủ đầu tư", "EC – Kinh tế"],
    ["CO – Nhà thầu", "PO – Chính trị"],
    ["CN – Tư vấn", "LP – Người dân địa phương"],
    ["FD – Khả thi và thiết kế", "EN – Môi trường và an toàn"],
    ["TC – Đấu thầu và hợp đồng", "SE – An ninh"],
    ["RM – Nguồn lực và vật tư", "FM – Bất khả kháng"],
    ["MR – Quản lý dự án", ""]], 0.45, 1.5, 6.6, [3.3, 3.3], 14, 0.4);
  doan(s, [
    "Biến kết quả EF: trễ tiến độ, vượt chi phí, chất lượng kém, không đạt mục tiêu, dự án bị dừng.",
    "Độ tin cậy: Cronbach's α của 13 nhóm từ 0,771 đến 0,944, đều ≥ 0,7.",
  ], 0.45, 4.95, 6.6, 2.1, 16);
  anh(s, SH("bb_bang5.png"), 7.35, 1.5, 5.55, 5.5, "Bảng 5 bài báo: số câu hỏi và Cronbach's α");
}

// ===== 7. Bảng hỏi và khảo sát =====
{
  const s = slideMoi("Bảng hỏi và khảo sát", "Phiếu có 8 phần. Khảo sát thử và 4 chuyên gia rút 61 yếu tố còn 51. Phát 360 phiếu, thu 323, dùng 314.");
  doan(s, [
    "Phiếu 8 phần: thông tin người trả lời, chấm tác động và xác suất của rủi ro nội bộ, bên ngoài, và hậu quả tới thành công dự án.",
    "Lọc yếu tố: khảo sát thử và 4 chuyên gia trên 20 năm kinh nghiệm: 61 → 51.",
    "Mẫu: phát 360, thu 323, dùng được 314 phiếu.",
    "Người trả lời: phần lớn 30–50 tuổi, trên 10 năm kinh nghiệm.",
  ], 0.45, 1.6, 6.6, 5.4, 17);
  HV.hinh2(s, 7.35, 1.45, 5.55, 5.6, "Hình 2 bài báo: các bước thiết kế bảng hỏi");
}

// ===== 8. RII =====
{
  const s = slideMoi("Xếp hạng rủi ro bằng RII", "RII bằng tổng điểm chia cho 5 nhân số người; nhân RII xác suất với RII tác động. Đứng đầu là chính phủ bất ổn, ước tính chi phí sai, ước tính tiến độ sai, chậm ra quyết định.");
  doan(s, [
    "# Cách tính",
    "~ RII = ΣW / (A × N);  RII tổng = RII xác suất × RII tác động",
    "- W: điểm 1–5 mỗi người chấm; A = 5; N = 314; RII từ 0,2 đến 1.",
    "# Kết quả (Bảng 7)",
    "Top 4: chính phủ bất ổn 0,578; ước tính chi phí sai 0,568; ước tính tiến độ sai 0,556; chậm ra quyết định 0,554.",
    "Nhận xét: rủi ro hàng đầu tập trung ở chủ đầu tư và khâu khả thi – thiết kế.",
  ], 0.45, 1.5, 6.3, 5.55, 16);
  anh(s, SH("bb_bang7.png"), 7.0, 1.5, 5.9, 5.5, "Bảng 7 bài báo: RII của 10 rủi ro hàng đầu");
}

// ===== 9. PIM =====
{
  const s = slideMoi("Ma trận xác suất – tác động (PIM)", "Ma trận 5 nhân 5 chia vùng đỏ, vàng, xanh. Năm rủi ro hàng đầu ở vùng đỏ đậm, năm rủi ro tiếp theo ở vùng đỏ.");
  doan(s, [
    "Cách đọc: đặt rủi ro vào ô theo mức xác suất (dọc) và tác động (ngang).",
    "Đỏ: nghiêm trọng, né tránh hoặc giảm thiểu.",
    "Vàng: trung bình, kiểm soát.",
    "Xanh: thấp, theo dõi.",
    "Kết quả (Bảng 6): hạng 1–5 ở vùng đỏ đậm (ước tính chi phí, tiến độ sai, bất ổn chính trị, khả thi sai, chậm ra quyết định); hạng 6–10 ở vùng đỏ.",
  ], 0.45, 1.5, 6.3, 5.55, 16);
  HV.hinh3(s, 7.0, 1.45, 5.9, 2.75, "Hình 3 bài báo: ma trận rủi ro (ô ghi: tác động, xác suất)");
  anh(s, SH("bb_bang6.png"), 7.0, 4.35, 5.9, 2.7, "Bảng 6 bài báo: PIM của 10 rủi ro hàng đầu");
}

// ===== 10. Mô hình hai bậc =====
{
  const s = slideMoi("Mô hình PLS-SEM hai bậc của bài báo", "Bậc 1: 51 câu đo 13 nhóm. Bậc 2: 13 nhóm gom thành nội bộ và bên ngoài, cùng tác động lên ảnh hưởng tới thành công dự án. PLS-SEM không cần dữ liệu phân phối chuẩn, chạy được mô hình nhiều bậc.");
  doan(s, [
    "Vòng tròn: biến tiềm ẩn (không đo trực tiếp); ô chữ nhật: câu hỏi.",
    "Bậc 1: 51 câu hỏi đo 13 nhóm rủi ro.",
    "Bậc 2: 7 nhóm → rủi ro nội bộ; 6 nhóm → rủi ro bên ngoài.",
    "Kết quả: “ảnh hưởng tới thành công dự án”, đo bằng 5 hậu quả.",
    "Vì sao PLS-SEM: dữ liệu Likert không chuẩn, mô hình nhiều biến, nhiều bậc.",
  ], 0.45, 1.6, 6.2, 5.4, 16);
  anh(s, SH("bb_hinh4_vi.png"), 6.85, 1.5, 6.05, 5.55, "Hình 4 bài báo: mô hình nghiên cứu (nguyên nhân – kết quả)");
}

// ===== 11. Cách hoạt động =====
{
  const s = slideMoi("Cách hoạt động và tiêu chí đánh giá", "Thuật toán lặp tính điểm nhóm rồi hồi quy giữa các nhóm; bootstrap 5000 lần để tính t. Bảng 3: đánh giá mô hình đo lường trước, mô hình cấu trúc sau. Hình 6: quy tắc giữ hoặc loại câu hỏi.");
  doan(s, [
    "Thuật toán lặp: tính điểm nhóm từ câu hỏi, chỉnh trọng số đến khi ổn định, rồi hồi quy giữa các nhóm ra β.",
    "Bootstrap 5000 lần: t = β / sai số; t > 1,96 là có ý nghĩa.",
  ], 0.45, 1.5, 6.6, 1.75, 15);
  {
    // Bảng 3 vẽ theo đúng bố cục bài báo: tiêu đề ở trên, 3 cột, không kẻ dọc, kẻ đậm trên/dưới
    const X = 0.45, W = 6.6, c1 = 0.8, c2 = 2.35, c3 = W - c1 - c2;
    const x2 = X + c1, x3 = x2 + c2;
    const ke = (x, y, w, day) => s.addShape(pres.shapes.LINE, { x, y, w, h: 0, line: { color: "000000", width: day ? 1.5 : 0.6 } });
    const chu = (t, x, y, w, h, o = {}) => s.addText(t, { x, y, w, h, fontFace: FONT, fontSize: 12, color: "000000", margin: 0.03, valign: "top", ...o });
    const dong = (ds) => ds.map((d, i) => ({ text: d, options: { breakLine: i < ds.length - 1 } }));
    const y0 = 2.45;
    chu([{ text: "Bảng 3. ", options: { bold: true } }, { text: "Các bước phân tích PLS-SEM [61]." }], X, y0, W, 0.3, { fontSize: 12 });
    const yTop = y0 + 0.4;
    ke(X, yTop, W, true);
    // Khối giá trị hội tụ
    const yA = yTop + 0.08;
    chu("PLS-SEM", X, yA, c1, 0.3, { bold: true });
    chu("Đánh giá mô hình đo lường\n(mô hình ngoài)", x2, yA + 0.22, c2, 0.55, { bold: true });
    chu("Giá trị hội tụ", x3, yA, c3, 0.26, { bold: true, align: "center" });
    chu(dong(["1- Độ tin cậy từng câu hỏi", "2- Độ tin cậy tổng hợp", "3- Phương sai trích trung bình (AVE)"]), x3, yA + 0.26, c3, 0.8);
    const yB = yA + 1.1;
    ke(x3, yB, c3, false);
    // Khối giá trị phân biệt
    chu("Giá trị phân biệt", x3, yB + 0.05, c3, 0.26, { bold: true, align: "center" });
    chu(dong(["1- Hệ số tải chéo", "2- Tương quan giữa các biến (căn bậc hai AVE)"]), x3, yB + 0.31, c3, 0.55);
    const yC = yB + 0.92;
    ke(x2, yC, c2 + c3, false);
    // Khối mô hình cấu trúc
    chu("Đánh giá mô hình cấu trúc\n(mô hình trong)", x2, yC + 0.06, c2, 0.55, { bold: true });
    chu(dong(["1- Kiểm định giả thuyết (hệ số đường dẫn)", "2- Hệ số xác định R²", "3- Mức độ ảnh hưởng f²", "4- Khả năng dự báo Q²", "5- Độ phù hợp của mô hình (GoF)"]),
      x3, yC + 0.4, c3, 1.35);
    ke(X, yC + 1.62, W, true);
  }
  HV.hinh6(s, 7.55, 1.5, 5.35, 5.5, "Hình 6 bài báo: quy tắc giữ hoặc loại câu hỏi theo loading");
}

// ===== 12. Kết quả đo lường =====
{
  const s = slideMoi("Kết quả mô hình đo lường", "Loading trên 0,7, AVE trên 0,5 ở 13 nhóm. Khối nội bộ AVE 0,570, bên ngoài 0,638; biến kết quả bỏ EF3, AVE 0,549. Bảng 9: căn AVE trên đường chéo, tác giả kết luận các nhóm phân biệt được.");
  doan(s, [
    "Độ hội tụ: loading > 0,7; AVE 13 nhóm từ 0,593 đến 0,808.",
    "Khối bậc 2: nội bộ AVE 0,570; bên ngoài AVE 0,638.",
    "Vòng EF: bỏ EF3 (chất lượng kém); còn 4 hậu quả, AVE 0,549.",
    "Giá trị phân biệt (Bảng 9): √AVE trên đường chéo phải lớn hơn tương quan với nhóm khác.",
  ], 0.45, 1.5, 6.2, 3.1, 15);
  anh(s, SH("bb_bang9.png"), 0.45, 4.65, 6.2, 2.4, "Bảng 9 bài báo: Fornell–Larcker");
  anh(s, SH("bb_hinh5_vi.png"), 6.85, 1.4, 6.05, 5.65, "Hình 5 bài báo: AVE (vòng tròn) và loading (ô)");
}

// ===== 13. Kết quả cấu trúc: kiểm định =====
{
  const s = slideMoi("Kết quả mô hình cấu trúc: kiểm định giả thuyết", "Bảng 11: khối bên ngoài beta 0,673, t 10,5; khối nội bộ 0,200, t 3,1; 13 nhóm đều có p dưới 0,01. Hình 7 là kết quả SmartPLS: số trên mũi tên là beta và t trong ngoặc.");
  doan(s, [
    "Bên ngoài → thành công: β = 0,673; t = 10,5.",
    "Nội bộ → thành công: β = 0,200; t = 3,1.",
    "13 nhóm (H1–H13): đều p < 0,01; mạnh nhất chính trị 0,236, kinh tế 0,231.",
  ], 0.45, 1.5, 6.3, 1.8, 15);
  {
    // Bảng 11 vẽ theo bố cục bài báo; chỉ dịch tiêu đề cột
    const dl = [
      ["1", "Client—CL -> Risks Effect on Project Success", "0.169", "0.169", "0.006", "26.250", "<0.001 **"],
      ["2", "Consultant—CN -> Risks Effect on Project Success", "0.097", "0.097", "0.003", "30.864", "0.001 **"],
      ["3", "Contractor—CO -> Risks Effect on Project Success", "0.114", "0.115", "0.004", "32.193", "0.001 **"],
      ["4", "Country Economic—EC -> Risks Effect on Project Success", "0.231", "0.231", "0.005", "44.082", "0.001 **"],
      ["5", "Environmental and Safety—EN -> Risks Effect on Project Success", "0.154", "0.153", "0.005", "29.027", "<0.001 **"],
      ["6", "External Risk Factors -> Risks Effect on Project Success", "0.673", "0.668", "0.064", "10.495", "<0.001 **"],
      ["7", "Feasibility study and Design—FD -> Risks Effect on Project Success", "0.197", "0.197", "0.006", "35.234", "<0.001 **"],
      ["8", "Force Majeure—FM -> Risks Effect on Project Success", "0.152", "0.152", "0.004", "36.113", "<0.001 **"],
      ["9", "Internal Risk Factors -> Risks Effect on Project Success", "0.200", "0.206", "0.064", "3.121", "0.002 **"],
      ["10", "Local Peoples—LP -> Risks Effect on Project Success", "0.152", "0.152", "0.005", "33.357", "<0.001 **"],
      ["11", "Political Risk—PO -> Risks Effect on Project Success", "0.236", "0.237", "0.006", "42.177", "<0.001 **"],
      ["12", "Project Management—MR -> Risks Effect on Project Success", "0.213", "0.213", "0.006", "36.280", "<0.001 **"],
      ["13", "Resources and Material Supply—RM -> Risks Effect on Project Success", "0.186", "0.186", "0.005", "40.916", "<0.001 **"],
      ["14", "Security Risk—SE -> Risks Effect on Project Success", "0.180", "0.180", "0.004", "40.554", "<0.001 **"],
      ["15", "Tendering & Contract—TC -> Risks Effect on Project Success", "0.143", "0.143", "0.003", "43.683", "<0.001 **"],
    ];
    const X = 0.45, W = 6.3, y0 = 3.3;
    const cw = [0.28, 3.02, 0.62, 0.58, 0.62, 0.62, 0.56];
    const xs = cw.reduce((a, w, i) => [...a, a[i] + w], [X]);
    const ke = (y, day) => s.addShape(pres.shapes.LINE, { x: X, y, w: W, h: 0, line: { color: "000000", width: day ? 1.25 : 0.6 } });
    const o = (t, i, y, h, opt = {}) => s.addText(t, { x: xs[i], y, w: cw[i], h, fontFace: FONT, fontSize: 7.5, color: "000000", margin: 0.01, valign: "middle", align: i > 1 ? "center" : "left", ...opt });
    s.addText([{ text: "Bảng 11. ", options: { bold: true } }, { text: "Hệ số đường dẫn của các giả thuyết nghiên cứu." }],
      { x: X, y: y0, w: W, h: 0.24, fontFace: FONT, fontSize: 9.5, color: "000000", margin: 0, align: "center" });
    const yt = y0 + 0.28;
    ke(yt, true);
    const dau = ["TT", "Giả thuyết", "Mẫu gốc (O)", "Trung bình mẫu (M)", "Độ lệch chuẩn (STDEV)", "Thống kê t (|O/STDEV|)", "Giá trị p"];
    dau.forEach((t, i) => o(t, i, yt + 0.02, 0.44, { bold: true, fontSize: 7.5 }));
    const yd = yt + 0.48;
    ke(yd, false);
    const rh = 0.175;
    dl.forEach((r, k) => r.forEach((t, i) => o(t, i, yd + 0.02 + k * rh, rh, i === 1 ? { fontSize: 6.8 } : {})));
    const yc = yd + 0.04 + dl.length * rh;
    ke(yc, true);
    s.addText("Ghi chú: ** p < 0,01.", { x: X, y: yc + 0.02, w: W, h: 0.2, fontFace: FONT, fontSize: 8, color: "000000", margin: 0, align: "center" });
  }
  anh(s, SH("bb_hinh7_vi.png"), 6.85, 1.4, 6.05, 5.65, "Hình 7 bài báo: kết quả phân tích đường dẫn, β (t)");
}

// ===== 14. Kết quả cấu trúc: độ giải thích =====
{
  const s = slideMoi("Kết quả mô hình cấu trúc: độ giải thích và dự báo", "R² 0,720: mô hình giải thích 72%. f² khối bên ngoài 0,471 là lớn, nội bộ 0,042 là nhỏ. Q² dương: có khả năng dự báo. GoF 0,638. Hình 8: hai thanh cam là đường khối tới thành công.");
  doan(s, [
    "R² = 0,720: giải thích 72% mức ảnh hưởng tới dự án (Bảng 12).",
    "f²: bên ngoài 0,471 (lớn), nội bộ 0,042 (nhỏ) (Bảng 13).",
    "Q² > 0: có khả năng dự báo (Bảng 14); GoF = 0,638 > 0,36.",
  ], 0.45, 1.5, 6.3, 1.65, 15);
  anh(s, SH("bb_bang12_14.png"), 0.45, 3.2, 6.3, 3.85, "Bảng 12–14 bài báo: R², f², Q²");
  HV.hinh8(s, 7.0, 1.5, 5.9, 5.5, "Hình 8 bài báo: hệ số đường dẫn (xếp theo độ lớn)");
}

// ===== 15. Thảo luận =====
{
  const s = slideMoi("Thảo luận: tác giả lý giải kết quả", "Nội bộ: quản lý dự án, khả thi thiết kế, nguồn lực vật tư mạnh nhất. Bên ngoài: chính trị, kinh tế, an ninh; xung đột từ 2015 làm dừng phần lớn dự án. Hậu quả nặng nhất là trễ tiến độ.");
  khung(s, 0.45, 1.45, 6.1, 3.6);
  doan(s, [
    "# Rủi ro nội bộ",
    "Quản lý dự án (0,213): yếu khâu lập kế hoạch, điều hành, kiểm soát.",
    "Khả thi – thiết kế (0,197): lỗi thiết kế, ước tính sai theo dự án suốt quá trình xây dựng.",
    "Nguồn lực – vật tư (0,186): ảnh hưởng cả chi phí, chất lượng, thời gian.",
  ], 0.6, 1.55, 5.8, 3.4, 16);
  khung(s, 6.8, 1.45, 6.1, 3.6);
  doan(s, [
    "# Rủi ro bên ngoài",
    "Chính trị (0,236): bất ổn chính trị ở vùng đỏ đậm.",
    "Kinh tế (0,231): chính sách tài khóa quyết định môi trường đầu tư.",
    "An ninh (0,180), bất khả kháng: xung đột từ 2015 làm dừng phần lớn dự án.",
  ], 6.95, 1.55, 5.8, 3.4, 16);
  doan(s, [
    "Hậu quả nặng nhất (điểm trung bình): trễ tiến độ 3,917; không đạt mục tiêu 3,420; dừng dự án 2,975.",
    "Thông điệp: ở Yemen, rủi ro bên ngoài lấn át vì bối cảnh xung đột.",
  ], 0.45, 5.3, 12.45, 1.4, 16);
}

// ===== 16. Khuyến nghị =====
{
  const s = slideMoi("Khuyến nghị của tác giả", "Khuyến nghị cho chủ đầu tư, nhà thầu, tư vấn, chính phủ, và hướng nghiên cứu tiếp theo.");
  const o = [
    [0.45, 1.45, "Chủ đầu tư", ["Lập kế hoạch quản lý rủi ro.", "Ra quyết định nhanh, giảm thủ tục.", "Hạn chế thay đổi giữa chừng; không chậm thanh toán."]],
    [6.75, 1.45, "Nhà thầu", ["Kỹ sư có năng lực, đào tạo về rủi ro.", "Chuỗi cung ứng dài hạn.", "Cập nhật bản vẽ, phạm vi để giảm lỗi."]],
    [0.45, 3.85, "Tư vấn", ["Theo dõi sát công trường, thay đổi thiết kế.", "Báo cáo tiến độ hằng quý.", "Quản lý hợp đồng chặt."]],
    [6.75, 3.85, "Chính phủ", ["Hạ tầng tới mỏ dầu khí.", "Chống tham nhũng trong đấu thầu.", "Ổn định kinh tế, chính trị."]],
  ];
  o.forEach(([x, y, t, ds]) => {
    khung(s, x, y, 6.1, 2.25);
    doan(s, ["# " + t, ...ds], x + 0.15, y + 0.08, 5.8, 2.1, 16);
  });
  doan(s, ["Hướng nghiên cứu tác giả đề xuất: lặp lại ở nước khác để so sánh; tách theo loại dự án."], 0.45, 6.25, 12.45, 0.8, 15);
}

// ===== 17. Ứng dụng, ưu nhược, xu hướng =====
{
  const s = slideMoi("Ứng dụng, ưu điểm, hạn chế và xu hướng", "PLS-SEM dùng nhiều trong marketing, hệ thống thông tin, quản lý xây dựng. Ưu điểm: không cần phân phối chuẩn, mô hình nhiều bậc. Hạn chế: thiên lệch ước lượng, không có chỉ số phù hợp toàn cục. Xu hướng: PLSpredict, HTMT.");
  const o = [
    [0.45, 1.45, "Ứng dụng", ["Marketing, hệ thống thông tin, quản trị.", "Quản lý xây dựng: chậm tiến độ, vượt chi phí.", "Kết hợp RII, PIM như bài báo."]],
    [6.75, 1.45, "Ưu điểm", ["Không cần phân phối chuẩn.", "Mô hình nhiều biến, nhiều bậc.", "Có phần mềm SmartPLS, seminr."]],
    [0.45, 4.3, "Hạn chế", ["Loading bị ước lượng cao, β thấp.", "Không có chỉ số phù hợp toàn cục.", "Dữ liệu một thời điểm chưa đủ khẳng định nhân quả."]],
    [6.75, 4.3, "Xu hướng", ["PLSpredict: dự báo ngoài mẫu.", "HTMT thay Fornell–Larcker.", "Chuẩn hóa mô hình bậc cao."]],
  ];
  o.forEach(([x, y, t, ds]) => {
    khung(s, x, y, 6.1, 2.65);
    doan(s, ["# " + t, ...ds], x + 0.15, y + 0.1, 5.8, 2.45, 16.5);
  });
}

// ===== 18. Tái hiện (1) =====
{
  const s = slideMoi("Tái hiện (1): chạy lại trên 314 phiếu mô phỏng", "Sinh 314 phiếu theo tham số bài báo rồi chạy lại PLS-SEM, bootstrap 5000 lần. Hệ số nhóm → khối và t gần trùng Bảng 11. Nhưng ảnh hưởng thật của từng nhóm tới thành công dự án, tức tổng hiệu ứng, chỉ 0,03 đến 0,12.");
  const pub = Object.fromEntries(fs.readFileSync(path.join(ROOT, "data", "published", "bang11_duong_dan.csv"), "utf8").trim().split(/\r?\n/).slice(1)
    .map((d) => d.split(",")).map((c) => [c[0], { b: +c[2], t: +c[3] }]));
  const mp = Object.fromEntries(docCsv("mp_he_so_duong_dan.csv").map((r) => [r.tu, r]));
  const ten = { CL: "Chủ đầu tư", CO: "Nhà thầu", CN: "Tư vấn", FD: "Khả thi, thiết kế", TC: "Đấu thầu, hợp đồng", RM: "Nguồn lực, vật tư",
    MR: "Quản lý dự án", EC: "Kinh tế", PO: "Chính trị", LP: "Người dân địa phương", EN: "Môi trường, an toàn", SE: "An ninh", FM: "Bất khả kháng" };
  const f3 = (v) => so(v, 3), f1 = (v) => so(v, 1);
  const dongNhom = (g) => [`${ten[g]} (${g})`, f3(pub[g].b), f3(+mp[g].beta), f1(pub[g].t), f1(+mp[g].t), `${f3(+mpTong[g].beta)} (${f1(+mpTong[g].t)})`];
  const dong = [
    { o: ["Khối bên ngoài → thành công", f3(pub.EXT.b), f3(+mp.EXT.beta), f1(pub.EXT.t), f1(+mp.EXT.t), "–"], dam: true },
    { o: ["Khối nội bộ → thành công", f3(pub.INT.b), f3(+mp.INT.beta), f1(pub.INT.t), f1(+mp.INT.t), "–"], dam: true },
    { ngan: true },
    ...["EC", "PO", "LP", "EN", "SE", "FM", "CL", "CO", "CN", "FD", "TC", "RM", "MR"].map(dongNhom),
  ];
  HV.bangBao(s, 0.45, 1.4, 7.6, [2.45, 0.9, 1.0, 0.85, 0.95, 1.45],
    [{ text: "Bảng A. ", options: { bold: true } }, { text: "Kết quả chạy lại trên 314 phiếu mô phỏng (bootstrap 5000 lần)" }],
    ["Đường dẫn", "β bài báo", "β mô phỏng", "t bài báo", "t mô phỏng", "Tổng hiệu ứng tới thành công (t)"],
    dong, { co: 10, rh: 0.29, hd: 0.5,
      ghiChu: "13 dòng nhóm: β là hệ số nhóm → khối bậc 2 của nó. Tổng hiệu ứng = (nhóm → khối) × (khối → thành công), là ảnh hưởng thật của nhóm tới thành công dự án." });
  HV.soSanhT(s, 8.35, 1.45, 4.55, 3.4, "Giá trị t của 13 nhóm",
    Object.fromEntries(Object.entries(mpTong).map(([k, r]) => [k, +r.t_bai_bao])), mpKhoi,
    Object.fromEntries(Object.entries(mpTong).map(([k, r]) => [k, +r.t])));
  doan(s, [
    "# Kết luận",
    "Hai đường khối → thành công: cùng chiều với bài báo, bên ngoài mạnh hơn nội bộ.",
    "13 nhóm: t ≈ 25–44 khớp Bảng 11, nhưng đó là hệ số nhóm → khối.",
    "Ảnh hưởng thật tới thành công: 0,03–0,12, t = 4,6–7,8; vẫn có ý nghĩa nhưng nhỏ hơn nhiều.",
  ], 8.35, 5.0, 4.55, 2.05, 12);
}

// ===== 19. Tái hiện (2): Aceh =====
{
  const s = slideMoi("Tái hiện (2): áp dụng trên dữ liệu thật Aceh", `Dữ liệu Rauzana, 68 nhà thầu ở Aceh, 60 nguyên nhân chậm tiến độ. Làm đúng các bước của Kassem. β nội bộ ${so(aceh.bINT)}, bên ngoài ${so(aceh.bEXT)}, R² ${so(aceh.r2)}; chấp nhận 4 trên 10 giả thuyết.`);
  const b2 = Object.fromEntries(docCsv("aceh_he_so_bac2.csv").filter((r) => r.den === "Y").map((r) => [r.tu, r]));
  const gt = docCsv("aceh_gia_thuyet.csv");
  const f3 = (v) => so(v, 3), f2 = (v) => so(v, 2);
  const pv = (v) => (+v < 0.001 ? "< 0,001" : so(v, 3));
  const dong = [
    { o: ["Khối nội bộ → chậm trễ", "", f3(+b2.INT.beta), f3(+b2.INT.se), f2(+b2.INT.t), pv(b2.INT.p), "Có ý nghĩa"], dam: true },
    { o: ["Khối bên ngoài → chậm trễ", "", f3(+b2.EXT.beta), f3(+b2.EXT.se), f2(+b2.EXT.t), pv(b2.EXT.p), "Có ý nghĩa"], dam: true },
    { ngan: true },
    ...gt.map((r) => ({ o: [`${r.gia_thuyet}: ${r.nhom}`, r.khoi, f3(+r.tong), f3(+r.se), f2(+r.t), pv(r.p), r.ket_luan],
      mau: r.ket_luan === "Chấp nhận" ? "000000" : "777777" })),
  ];
  HV.bangBao(s, 0.45, 1.4, 7.3, [2.2, 1.0, 0.85, 0.8, 0.75, 0.8, 0.9],
    [{ text: "Bảng B. ", options: { bold: true } }, { text: "Kết quả PLS-SEM hai bậc trên dữ liệu Aceh (68 phiếu, bootstrap 5000 lần)" }],
    ["Đường dẫn / giả thuyết", "Khối", "β / tổng hiệu ứng", "Sai số", "t", "p", "Kết luận"],
    dong, { co: 10, rh: 0.29, hd: 0.5,
      ghiChu: `R² = ${so(aceh.r2, 3)}; f² nội bộ 0,324, bên ngoài 0,348; Q² = 0,359; GoF = 0,570. H1–H10 kiểm định bằng tổng hiệu ứng của nhóm tới mức chậm trễ.` });
  anh(s, KQ("th_aceh_gia_thuyet.png"), 8.0, 1.45, 4.9, 3.0, "Tổng hiệu ứng và khoảng tin cậy 95% của H1–H10");
  bang(s, [["Chỉ số", "Yemen", "Aceh"],
    ["Cỡ mẫu", "314", "68"],
    ["β nội bộ / ngoài", "0,200 / 0,673", `${f3(aceh.bINT)} / ${f3(aceh.bEXT)}`],
    ["R²", "0,720", f3(aceh.r2)],
    ["Giả thuyết chấp nhận", "13/13", `${aceh.chapNhan.length}/${aceh.soGt}`]], 8.0, 4.65, 4.9, [1.8, 1.5, 1.6], 10.5, 0.34);
  doan(s, ["Ý nghĩa: ở Aceh hai khối ngang nhau, t chỉ 2–3: kết quả phụ thuộc bối cảnh."], 8.0, 6.5, 4.9, 0.55, 11.5);
}

// ===== 20. Hai ví dụ thực tế =====
{
  const s = slideMoi("Hai ví dụ thực tế: đo độ trễ bằng MS Project", "Bài báo đo trễ bằng cảm nhận; ở đây đo bằng số ngày thật. Thái Bình 2 vượt 32,7% chi phí, khánh thành trễ khoảng 8,4 năm; Nghi Sơn vận hành thương mại trễ 502 ngày. Giai đoạn xây dựng, nguyên nhân thuộc rủi ro nội bộ.");
  HV.bangBao(s, 0.45, 1.35, 6.6, [1.75, 2.35, 2.5],
    [{ text: "Bảng C. ", options: { bold: true } }, { text: "Thông số tiến độ và chi phí (đo trên MS Project)" }],
    ["Chỉ số", "Nhiệt điện Thái Bình 2", "Lọc hóa dầu Nghi Sơn"],
    [["Chủ đầu tư / tổng thầu", "PVN / PVC (chỉ định)", "NSRP / liên danh JGC"],
     ["Mốc so sánh", "Khánh thành", "Vận hành thương mại"],
     ["Kế hoạch (baseline)", "30/11/2014 (ước tính)", "30/6/2017"],
     ["Thực tế", "27/4/2023", "14/11/2018"],
     { o: ["Độ trễ", "+3070 ngày (≈ 8,4 năm)", "+502 ngày (≈ 16,5 tháng)"], dam: true },
     { o: ["Chi phí", "31.505,4 → 41.799,1 tỷ (+32,7%)", "Lỗ lũy kế > 61.000 tỷ (vận hành)"], dam: true }],
    { co: 9.5, rh: 0.27, hd: 0.3 });
  HV.bangBao(s, 0.45, 3.95, 6.6, [1.5, 2.05, 2.05, 1.0],
    [{ text: "Bảng D. ", options: { bold: true } }, { text: "Liên hệ nguyên nhân với nhóm rủi ro của Kassem" }],
    ["Nhóm rủi ro", "Thái Bình 2", "Nghi Sơn", "Khối"],
    [["CL – Chủ đầu tư", "Chỉ định thầu khi chưa đủ điều kiện", "Đàm phán tái cơ cấu (vận hành)", "Nội bộ"],
     ["CO – Nhà thầu", "PVC thiếu năng lực tổng thầu EPC", "Lỗi mối hàn, lỗi thi công", "Nội bộ"],
     ["TC – Đấu thầu, hợp đồng", "Chỉ định thầu sai luật", "Bao tiêu 15 năm (vận hành)", "Nội bộ"],
     { o: ["EC – Kinh tế", "Lãi vay 81,867 triệu USD", "Giá dầu giảm (vận hành)", "Bên ngoài"], mau: "1F4E79" },
     { o: ["FM – Bất khả kháng", "–", "COVID-19 (vận hành)", "Bên ngoài"], mau: "1F4E79" }],
    { co: 9, rh: 0.36, hd: 0.3,
      ghiChu: "Giai đoạn xây dựng: nguyên nhân đều thuộc nhóm nội bộ, khác Yemen; rủi ro bên ngoài chỉ nổi lên khi vận hành. Cách xếp nhóm là diễn giải của báo cáo." });
  anh(s, KQ("bd_thai_binh_2.png"), 7.3, 1.45, 5.6, 2.6, "Tổng mức đầu tư và tiến độ Thái Bình 2");
  anh(s, SH("ms_nghi_son_variance_bang.png"), 7.3, 4.2, 5.6, 2.85, "Độ trễ Nghi Sơn trên MS Project (cột Chênh lệch)");
}

// ===== 21. Kế hoạch ứng phó =====
{
  const s = slideMoi("Phát triển: kế hoạch ứng phó rủi ro", "Bài báo dừng ở xếp hạng và khuyến nghị chung. Báo cáo chuyển 10 rủi ro hàng đầu thành kế hoạch ứng phó. Bốn rủi ro ngoài tầm kiểm soát chỉ có thể chuyển giao hoặc báo cáo lên trên.");
  bang(s, [["Mã", "Rủi ro", "Chiến lược", "Hành động chính"],
    ["CL2", "Chính phủ bất ổn", "Báo cáo lên trên, chấp nhận chủ động", "Dự phòng thời gian cho các mốc cần nhà nước phê duyệt"],
    ["FD4", "Ước tính chi phí sai", "Giảm thiểu", "Ước tính ba điểm, thẩm tra dự toán độc lập"],
    ["FD5", "Ước tính tiến độ sai", "Giảm thiểu", "Phân tích đường găng, dự phòng việc găng"],
    ["CL1", "Chậm ra quyết định", "Giảm thiểu", "Phân vai rõ, thời hạn phê duyệt trong hợp đồng"],
    ["PO1", "Bất ổn chính trị", "Chuyển giao, báo cáo lên trên", "Bảo hiểm rủi ro chính trị, điều khoản ổn định"],
    ["FM3", "Chiến tranh trong nước", "Chuyển giao, chấp nhận chủ động", "Điều khoản bất khả kháng, kế hoạch tạm dừng và sơ tán"],
    ["TC3", "Hợp đồng không rõ", "Né tránh", "Mẫu hợp đồng chuẩn (FIDIC), rà soát pháp lý"],
    ["RM1", "Thiếu lao động", "Giảm thiểu", "Kế hoạch nguồn lực sớm, đào tạo lao động"],
    ["FD1", "Khả thi không đúng", "Né tránh", "Thẩm tra độc lập, cổng phê duyệt"],
    ["EC1", "Khủng hoảng kinh tế", "Chuyển giao, giảm thiểu", "Điều chỉnh giá, phòng ngừa tỷ giá"]], 0.45, 1.45, 7.9, [0.65, 2.0, 2.0, 3.25], 11, 0.42);
  doan(s, [
    "Cơ sở: 5 chiến lược: né tránh, chuyển giao, giảm thiểu, chấp nhận, báo cáo lên trên.",
    "Nhận xét 1: PIM chỉ tách hai mức (đỏ đậm, đỏ), cần thêm tiêu chí khả năng kiểm soát.",
    "Nhận xét 2: 4/10 rủi ro (CL2, PO1, FM3, EC1) ngoài tầm kiểm soát của dự án.",
    "Nhận xét 3: 6 rủi ro còn lại quản lý dự án xử lý được.",
  ], 8.6, 1.5, 4.3, 5.55, 15);
}

// ===== 22. Mô hình đề xuất và kết luận =====
{
  const s = slideMoi("Mô hình đề xuất và kết luận", "Mô hình đề xuất giữ khung của Kassem, thêm biến kết quả đo thực, chiều giai đoạn dự án, cách báo cáo đầy đủ và dữ liệu nhiều bối cảnh. Kết luận chính của tác giả dùng được, nhưng mức ảnh hưởng từng nhóm nhỏ hơn và kết quả phụ thuộc bối cảnh.");
  HV.deXuat(s, 0.45, 1.45, 7.0, 5.6, "Mô hình đề xuất phát triển từ mô hình của Kassem");
  khung(s, 7.75, 1.45, 5.15, 5.6);
  doan(s, [
    "# Kết luận",
    "Ở Yemen, rủi ro bên ngoài mạnh hơn rủi ro nội bộ: nhất quán với số liệu.",
    "Ảnh hưởng của từng nhóm nhỏ hơn con số Bảng 11 gợi ý.",
    "Aceh và hai dự án Việt Nam cho kết quả khác: phụ thuộc bối cảnh.",
    "# Hướng phát triển",
    "Thêm biến kết quả đo thực và chiều giai đoạn dự án.",
    "Báo cáo tổng hiệu ứng, HTMT; công bố dữ liệu.",
  ], 7.9, 1.55, 4.85, 5.4, 15.5);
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
