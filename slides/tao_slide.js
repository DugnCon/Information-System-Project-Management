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
  const s = slideMoi("Tổng quan bài báo", "Bài báo hỏi: rủi ro nào làm dự án xây dựng dầu khí ở Yemen kém thành công, và mạnh đến đâu. Tác giả khảo sát 314 người, phân tích bằng RII, ma trận xác suất – tác động và PLS-SEM. Kết quả: rủi ro bên ngoài mạnh hơn rủi ro nội bộ.");
  doan(s, [
    "Bài báo: Kassem, M.A. (2022), tạp chí Gases (MDPI), tập 2, số 2, tr. 33–60.",
    "Đối tượng: dự án xây dựng dầu khí ở Yemen.",
    "Câu hỏi: rủi ro nào làm dự án kém thành công, và mạnh đến mức nào?",
    "Dữ liệu: 314 phiếu của chủ đầu tư, nhà thầu, tư vấn; 51 yếu tố rủi ro chia 13 nhóm.",
    "Phương pháp: RII, ma trận xác suất – tác động (PIM), PLS-SEM hai bậc.",
    "Kết quả: rủi ro bên ngoài (β = 0,673) mạnh hơn rủi ro nội bộ (β = 0,200); mô hình giải thích 72% (R² = 0,720).",
  ], 0.45, 1.6, 6.9, 5.4, 17);
  HV.hinh1(s, 7.75, 1.6, 5.15, 5.4, "Hình 1 bài báo: tổng quan tài liệu qua 4 giai đoạn");
}

// ===== 2. Bối cảnh và vấn đề =====
{
  const s = slideMoi("Bối cảnh và vấn đề bài báo giải quyết", "Ở nước kém phát triển, dự án xây dựng vượt chi phí và thời gian có khi trên 100%. Dự án dầu khí vốn lớn, nhiều bên, công nghệ cao. Ở Yemen 47% dự án vượt tiến độ và chi phí. Khoảng trống: thiếu nghiên cứu quan hệ nhân – quả giữa rủi ro và kết quả dự án dầu khí ở Yemen.");
  khung(s, 0.45, 1.45, 6.1, 4.0);
  doan(s, [
    "# Bối cảnh",
    "Nước kém phát triển: dự án xây dựng vượt chi phí và thời gian có khi trên 100%.",
    "Dự án dầu khí: vốn lớn, nhiều bên tham gia, công nghệ cao, tác động xã hội và môi trường lớn.",
    "Yemen: 47% dự án vượt cả tiến độ lẫn chi phí; xung đột từ 2015 làm dừng phần lớn dự án dầu khí.",
    "Nguyên nhân chung: thiết kế phức tạp, nhiều bên, thiếu nguồn lực, môi trường, chính trị, kinh tế.",
  ], 0.65, 1.6, 5.7, 5.3, 17.5);
  khung(s, 6.8, 1.45, 6.1, 4.0);
  doan(s, [
    "# Vấn đề (khoảng trống nghiên cứu)",
    "Thiếu nghiên cứu về quan hệ nhân – quả giữa rủi ro và kết quả dự án dầu khí ở Yemen.",
    "Nghiên cứu trước chủ yếu xếp hạng rủi ro (RII, chỉ số tần suất, mức độ) hoặc dùng CB-SEM.",
    "Trong 106 bài tổng quan chỉ có 6 bài về xây dựng dầu khí.",
    "# Cách bài báo giải quyết",
    "Xây dựng mô hình định lượng nối rủi ro với thành công dự án, từ đó đưa ra khuyến nghị giảm rủi ro.",
  ], 7.0, 1.6, 5.7, 5.3, 17.5);
}

// ===== 3. Mục tiêu và giả thuyết =====
{
  const s = slideMoi("Mục tiêu và giả thuyết nghiên cứu", "Mục tiêu chính là xây dựng mô hình giải thích quan hệ giữa nguyên nhân rủi ro và thành công dự án. Bốn mục tiêu cụ thể ứng với bốn nhóm phương pháp. Mười ba giả thuyết: mỗi nhóm rủi ro ảnh hưởng tới thành công dự án.");
  doan(s, [
    "# Mục tiêu chính",
    "~ Xây dựng mô hình giải thích quan hệ giữa nguyên nhân rủi ro và thành công của dự án xây dựng dầu khí.",
    "# Bốn mục tiêu cụ thể",
    "Mục tiêu 1: xác định các rủi ro phổ biến nhất và tác động của chúng.",
    "Mục tiêu 2: đưa ra khung rủi ro cho dự án xây dựng.",
    "Mục tiêu 3: đánh giá, phân loại các rủi ro.",
    "Mục tiêu 4: xây dựng mô hình nhân – quả giữa rủi ro và thành công dự án.",
    "# 13 giả thuyết",
    "~ H1–H13: mỗi nhóm rủi ro (chủ đầu tư, nhà thầu, tư vấn, …, bất khả kháng) ảnh hưởng tới thành công dự án.",
  ], 0.45, 1.5, 6.6, 5.55, 16);
  bang(s, [["Mục tiêu", "Phương pháp", "Công cụ"],
    ["1", "Tổng quan tài liệu", "Bài báo, sách"],
    ["2", "Tổng quan, khảo sát thử, ý kiến chuyên gia", "Bảng hỏi"],
    ["3", "Thống kê và xếp hạng", "SPSS, RII, PIM"],
    ["4", "Mô hình phương trình cấu trúc", "PLS-SEM"]], 7.4, 2.0, 5.5, [1.0, 2.8, 1.7], 14, 0.6);
  s.addText("Bảng 4 bài báo: phương pháp và công cụ cho từng mục tiêu", { x: 7.4, y: 5.15, w: 5.5, h: 0.3, fontSize: 10, italic: true, color: XAM, fontFace: FONT, align: "center", margin: 0 });
}

// ===== 4. Khái niệm =====
{
  const s = slideMoi("Khái niệm rủi ro và quản lý rủi ro trong bài báo", "Bài báo coi rủi ro là thất bại, tổn thất hoặc kết quả bất ngờ. Quản lý rủi ro là né tránh, giảm, kiểm soát rủi ro. Điểm rủi ro bằng xác suất nhân tác động. Bảng 1 liệt kê 22 kỹ thuật; bài báo chọn RII, PIM và bổ sung PLS-SEM.");
  doan(s, [
    "Rủi ro: thất bại, tổn thất hoặc kết quả bất ngờ; trong xây dựng là mối đe dọa tiềm ẩn do ràng buộc về vốn và thời gian.",
    "Quản lý rủi ro: né tránh, giảm hoặc kiểm soát rủi ro; giúp ưu tiên nguồn lực và ra quyết định tin cậy hơn.",
    "Hai chiều đo: xác suất xảy ra và mức tác động; điểm rủi ro = xác suất × tác động.",
    "Thành công dự án: đạt thời gian, chi phí, chất lượng; bài báo đo ngược qua 5 hậu quả xấu.",
    "Hai loại rủi ro: nội bộ (từ các bên trong dự án) và bên ngoài (môi trường của quốc gia).",
  ], 0.45, 1.6, 6.9, 5.4, 16);
  khung(s, 7.65, 1.5, 5.25, 5.5);
  doan(s, [
    "# Kỹ thuật quản lý rủi ro (Bảng 1 bài báo)",
    "~ 22 kỹ thuật: động não, phân tích thay đổi, checklist, phỏng vấn, Delphi, ý kiến chuyên gia, nguyên nhân – hậu quả, logic mờ, biểu đồ nhân tố sự kiện, EMV, FMEA, HAZOP, cây lỗi, rà soát mối nguy, Pareto, ma trận phân rã rủi ro, Monte Carlo, cấu trúc phân rã rủi ro, ma trận xác suất – tác động, RII, chỉ số rủi ro, SWOT.",
    "# Bài báo chọn",
    "~ RII và ma trận xác suất – tác động để xếp hạng; bổ sung PLS-SEM để đo quan hệ nhân – quả.",
  ], 7.85, 1.65, 4.85, 5.25, 14);
}

// ===== 5. Đặc trưng =====
{
  const s = slideMoi("Đặc trưng của nghiên cứu", "Mỗi rủi ro được chấm hai chiều; ba bên cùng trả lời; ba lớp phân tích nối tiếp; mô hình hai bậc; thành công đo bằng hậu quả; kiểm chứng bằng thống kê và chuyên gia.");
  doan(s, [
    "Hai chiều cho mỗi rủi ro: chấm cả xác suất và tác động trên thang Likert 1–5.",
    "Ba bên cùng trả lời: chủ đầu tư, nhà thầu, tư vấn.",
    "Ba lớp phân tích nối tiếp: RII xếp hạng → PIM chia vùng → PLS-SEM đo quan hệ.",
    "Mô hình hai bậc: 13 nhóm gom thành rủi ro nội bộ và rủi ro bên ngoài.",
    "Thành công đo bằng hậu quả: trễ tiến độ, vượt chi phí, chất lượng kém, không đạt mục tiêu, dừng dự án.",
    "Kiểm chứng hai lớp: thống kê (α, AVE, R², Q², GoF) và ý kiến chuyên gia.",
  ], 0.45, 1.6, 6.0, 5.4, 16);
  HV.quyTrinh(s, 6.75, 1.55, 6.15, 5.4, "Quy trình nghiên cứu của bài báo (tóm tắt từ Mục 3)");
}

// ===== 6. Thành phần =====
{
  const s = slideMoi("Thành phần: 13 nhóm rủi ro và 5 hậu quả", "51 yếu tố chia 13 nhóm: 7 nhóm nội bộ, 6 nhóm bên ngoài. Biến kết quả đo bằng 5 hậu quả. Bảng 5 cho số câu và Cronbach's alpha của từng nhóm.");
  bang(s, [["Rủi ro nội bộ (7 nhóm)", "Rủi ro bên ngoài (6 nhóm)"],
    ["CL – Chủ đầu tư", "EC – Kinh tế"],
    ["CO – Nhà thầu", "PO – Chính trị"],
    ["CN – Tư vấn", "LP – Người dân địa phương"],
    ["FD – Khả thi và thiết kế", "EN – Môi trường và an toàn"],
    ["TC – Đấu thầu và hợp đồng", "SE – An ninh"],
    ["RM – Nguồn lực và vật tư", "FM – Bất khả kháng"],
    ["MR – Quản lý dự án", ""]], 0.45, 1.5, 6.6, [3.3, 3.3], 14, 0.4);
  doan(s, [
    "Biến kết quả EF: EF1 trễ tiến độ, EF2 vượt chi phí, EF3 chất lượng kém, EF4 không đạt mục tiêu, EF5 dự án bị dừng.",
    "Độ tin cậy: Cronbach's α của 13 nhóm từ 0,771 đến 0,944 (≥ 0,7 là đạt).",
  ], 0.45, 4.95, 6.6, 2.1, 16);
  anh(s, SH("bb_bang5.png"), 7.35, 1.5, 5.55, 5.5, "Bảng 5 bài báo: số câu hỏi và Cronbach's α của từng nhóm");
}

// ===== 7. Bảng hỏi và khảo sát =====
{
  const s = slideMoi("Bảng hỏi và khảo sát", "Phiếu có 8 phần. Khảo sát thử và 4 chuyên gia rút 61 yếu tố còn 51. Phát 360 phiếu, thu 323, dùng 314.");
  doan(s, [
    "Cấu trúc phiếu: 8 phần gồm giới thiệu, thông tin người trả lời, câu hỏi chung, 4 phần chấm tác động và xác suất (nội bộ, bên ngoài), hậu quả tới thành công dự án.",
    "Khảo sát thử và chuyên gia: 4 chuyên gia trên 20 năm kinh nghiệm gộp, bỏ bớt yếu tố: 61 → 51.",
    "Mẫu: phát 360 phiếu ở các công ty dầu khí tại Yemen, thu về 323, dùng được 314.",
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
    "- W: điểm 1–5 mỗi người chấm; A = 5; N = 314; RII từ 0,2 đến 1, càng cao càng quan trọng.",
    "Ví dụ CL1 chậm ra quyết định: 0,821 × 0,675 = 0,554.",
    "# Tác giả rút ra",
    "Đứng đầu: chính phủ bất ổn (0,578), ước tính chi phí sai (0,568), ước tính tiến độ sai (0,556), chậm ra quyết định (0,554).",
    "Nổi bật: 5/10 rủi ro hàng đầu thuộc chủ đầu tư và khâu khả thi – thiết kế; hợp đồng không rõ có xác suất cao nhất (0,875).",
    "Ý nghĩa: không thể dành công sức như nhau cho mọi rủi ro; RII giúp xếp thứ tự ưu tiên.",
  ], 0.45, 1.5, 6.3, 5.55, 15);
  anh(s, SH("bb_bang7.png"), 7.0, 1.5, 5.9, 5.5, "Bảng 7 bài báo: RII của 10 rủi ro hàng đầu");
}

// ===== 9. PIM =====
{
  const s = slideMoi("Ma trận xác suất – tác động (PIM)", "Ma trận 5 nhân 5 chia vùng đỏ, vàng, xanh. Năm rủi ro hàng đầu ở vùng đỏ đậm, năm rủi ro tiếp theo ở vùng đỏ. Rủi ro xác suất và tác động cao xử lý trước.");
  doan(s, [
    "Cách đọc: đặt rủi ro vào ô theo mức xác suất (dọc) và tác động (ngang), mỗi trục 5 mức.",
    "Vùng đỏ (nhạt, đậm): rủi ro nghiêm trọng, phải né tránh hoặc giảm thiểu.",
    "Vùng vàng: rủi ro trung bình, cần kiểm soát.",
    "Vùng xanh (nhạt, đậm): rủi ro thấp, theo dõi hoặc bỏ qua.",
    "Kết quả (Bảng 6): hạng 1–5 ở vùng đỏ đậm (ước tính chi phí, tiến độ sai, bất ổn chính trị, khả thi sai, chậm ra quyết định); hạng 6–10 ở vùng đỏ.",
    "Ý nghĩa: rủi ro xác suất và tác động cao xử lý trước, rủi ro thấp để sau trong kế hoạch ứng phó.",
  ], 0.45, 1.5, 6.3, 5.55, 15);
  HV.hinh3(s, 7.0, 1.45, 5.9, 2.75, "Hình 3 bài báo: ma trận rủi ro (ô ghi: tác động, xác suất)");
  anh(s, SH("bb_bang6.png"), 7.0, 4.35, 5.9, 2.7, "Bảng 6 bài báo: PIM của 10 rủi ro hàng đầu");
}

// ===== 10. Mô hình hai bậc =====
{
  const s = slideMoi("Mô hình PLS-SEM hai bậc của bài báo", "PLS-SEM ước lượng quan hệ nhân – quả giữa các khái niệm không đo trực tiếp được. Bậc 1: 51 câu đo 13 nhóm. Bậc 2: 13 nhóm gom thành nội bộ và bên ngoài, cùng tác động lên ảnh hưởng tới thành công dự án.");
  doan(s, [
    "PLS-SEM: mô hình phương trình cấu trúc theo bình phương tối thiểu riêng phần; ước lượng quan hệ nhân – quả phức tạp giữa các biến tiềm ẩn.",
    "Biến tiềm ẩn (vòng tròn): ví dụ “rủi ro chủ đầu tư”, đo qua các câu hỏi CL1–CL6 (ô chữ nhật).",
    "Bậc 1: 51 câu hỏi đo 13 nhóm rủi ro.",
    "Bậc 2: 7 nhóm → rủi ro nội bộ; 6 nhóm → rủi ro bên ngoài.",
    "Biến kết quả: “ảnh hưởng tới thành công dự án”, đo bằng 5 hậu quả.",
    "Ưu thế: không đòi dữ liệu phân phối chuẩn, chạy được mô hình nhiều biến, nhiều bậc.",
  ], 0.45, 1.5, 6.2, 5.55, 15);
  anh(s, SH("bb_hinh4_vi.png"), 6.85, 1.5, 6.05, 5.55, "Hình 4 bài báo: mô hình nghiên cứu (nguyên nhân – kết quả)");
}

// ===== 11. Cách hoạt động =====
{
  const s = slideMoi("Cách hoạt động và tiêu chí đánh giá", "Thuật toán lặp tính điểm nhóm rồi hồi quy giữa các nhóm. Bootstrap 5000 lần để tính t. Bảng 3 của bài báo: đánh giá mô hình đo lường rồi mô hình cấu trúc. Hình 6 là quy tắc giữ hoặc loại câu hỏi.");
  doan(s, [
    "# Cách hoạt động",
    "~ Thuật toán lặp: tính điểm từng nhóm từ câu hỏi, điều chỉnh trọng số câu hỏi đến khi ổn định, rồi hồi quy giữa các nhóm để ra hệ số β.",
    "~ Bootstrap 5000 lần: rút lại mẫu để biết β dao động bao nhiêu; t = β / sai số; t > 1,96 là có ý nghĩa.",
    "# Đánh giá mô hình đo lường (Bảng 3 bài báo)",
    "~ Độ tin cậy từng câu (loading ≥ 0,7), độ tin cậy tổng hợp CR, AVE ≥ 0,5, cross-loading, √AVE (Fornell–Larcker).",
    "# Đánh giá mô hình cấu trúc",
    "~ Hệ số đường dẫn β, R², f², Q² (khả năng dự báo), GoF.",
  ], 0.45, 1.5, 6.8, 5.55, 15);
  HV.hinh6(s, 7.55, 1.5, 5.35, 5.5, "Hình 6 bài báo: quy tắc giữ hoặc loại câu hỏi theo loading");
}

// ===== 12. Kết quả đo lường =====
{
  const s = slideMoi("Kết quả mô hình đo lường", "Các câu giữ lại có loading trên 0,7. Mười ba nhóm đạt alpha, CR, AVE. Khối nội bộ AVE 0,570, khối bên ngoài 0,638. Tác giả bỏ EF3 để tăng AVE của biến kết quả.");
  doan(s, [
    "Loading: theo tác giả, các câu giữ lại đều > 0,7 (riêng biến kết quả có hai câu 0,59–0,60); cross-loading cho thấy mỗi câu gắn chặt với nhóm của nó.",
    "Độ tin cậy: 13 nhóm đạt Cronbach's α, CR và AVE.",
    "Khối bậc 2: nội bộ AVE 0,570, CR 0,976; bên ngoài AVE 0,638, CR 0,972.",
    "Biến kết quả (vòng EF): bỏ EF3 (chất lượng kém) để tăng AVE; còn 4 hậu quả với loading 0,549–0,840, AVE 0,549.",
    "Giá trị phân biệt: tác giả dùng cross-loading và √AVE (Fornell–Larcker), kết luận đạt.",
  ], 0.45, 1.6, 6.2, 5.4, 16);
  anh(s, SH("bb_hinh5_vi.png"), 6.75, 1.4, 6.15, 5.7, "Hình 5 bài báo: AVE và loading của mô hình đo lường");
}

// ===== 13. Kết quả cấu trúc =====
{
  const s = slideMoi("Kết quả mô hình cấu trúc", "Khối bên ngoài beta 0,673, f bình phương 0,471; khối nội bộ 0,200, f bình phương 0,042. R² 0,72, Q² 0,369, GoF 0,638. Nhóm mạnh nhất: chính trị, kinh tế, quản lý dự án, khả thi thiết kế.");
  doan(s, [
    "Rủi ro bên ngoài → thành công dự án: β = 0,673; t = 10,5; f² = 0,471 (lớn).",
    "Rủi ro nội bộ → thành công dự án: β = 0,200; t = 3,1; f² = 0,042 (nhỏ).",
    "Độ giải thích: R² = 0,720 (72%); Q² = 0,369 > 0: có khả năng dự báo; GoF = 0,638 > 0,36.",
    "Nhóm mạnh nhất: chính trị 0,236; kinh tế 0,231; quản lý dự án 0,213; khả thi – thiết kế 0,197.",
    "Bảng 11: cả 13 nhóm có p < 0,01.",
  ], 0.45, 1.6, 6.3, 5.4, 16);
  HV.hinh8(s, 7.0, 1.5, 5.9, 5.5, "Hình 8 bài báo: hệ số đường dẫn (xếp theo độ lớn)");
}

// ===== 14. Thảo luận =====
{
  const s = slideMoi("Thảo luận: tác giả lý giải kết quả", "Nội bộ: quản lý dự án, khả thi thiết kế, nguồn lực vật tư mạnh nhất. Bên ngoài: chính trị, kinh tế, an ninh; xung đột từ 2015 làm dừng phần lớn dự án. Hậu quả nặng nhất là trễ tiến độ.");
  khung(s, 0.45, 1.45, 6.1, 3.35);
  doan(s, [
    "# Rủi ro nội bộ",
    "Quản lý dự án (0,213): chủ đầu tư yếu khâu lập kế hoạch, tổ chức, điều hành, kiểm soát.",
    "Khả thi – thiết kế (0,197): lỗi thiết kế, khả thi sơ sài, ước tính chi phí, tiến độ sai theo dự án suốt quá trình xây dựng.",
    "Nguồn lực – vật tư (0,186): vật tư ảnh hưởng cả chi phí, chất lượng, thời gian.",
    "Chủ đầu tư: chính phủ bất ổn, chậm ra quyết định có RII cao nhất nhóm.",
  ], 0.6, 1.55, 5.8, 4.4, 16);
  khung(s, 6.8, 1.45, 6.1, 3.35);
  doan(s, [
    "# Rủi ro bên ngoài",
    "Chính trị (0,236): bất ổn chính trị nằm ở vùng đỏ đậm.",
    "Kinh tế (0,231): chính sách tài khóa quyết định môi trường đầu tư.",
    "An ninh (0,180): xung đột bộ tộc; tuyến vận chuyển không an toàn có RII cao nhất nhóm.",
    "Bất khả kháng: xung đột từ 2015 làm dừng phần lớn dự án dầu khí; chiến tranh đứng thứ 6 theo RII.",
  ], 6.95, 1.55, 5.8, 4.4, 16);
  doan(s, [
    "Hậu quả theo điểm trung bình: trễ tiến độ đứng đầu (3,917), tiếp theo là không đạt mục tiêu (3,420), dừng dự án (2,975).",
  ], 0.45, 5.0, 12.45, 0.85, 16);
}

// ===== 15. Khuyến nghị =====
{
  const s = slideMoi("Khuyến nghị của tác giả", "Tác giả đưa khuyến nghị cho chủ đầu tư, nhà thầu, tư vấn và chính phủ, cùng hướng nghiên cứu tiếp theo.");
  const o = [
    [0.45, 1.45, "Chủ đầu tư", ["Lập kế hoạch quản lý rủi ro: nhận diện, ứng phó theo mức tác động.", "Ra quyết định nhanh, giảm thủ tục hành chính.", "Hạn chế thay đổi giữa chừng; thỏa thuận trước cách xử lý.", "Không chậm thanh toán."]],
    [6.75, 1.45, "Nhà thầu", ["Thuê kỹ sư có năng lực, kinh nghiệm.", "Đào tạo, xây dựng văn hóa đánh giá rủi ro.", "Chiến lược chuỗi cung ứng dài hạn, không để chậm vật tư.", "Cập nhật bản vẽ, phạm vi công việc để giảm lỗi thi công."]],
    [0.45, 3.85, "Tư vấn", ["Nắm sát yêu cầu tại công trường, theo dõi thay đổi thiết kế.", "Báo cáo tiến độ hằng quý để phát hiện chậm trễ.", "Quản lý hợp đồng, chủ động nhận diện rủi ro."]],
    [6.75, 3.85, "Chính phủ", ["Làm đường, hạ tầng tới mỏ dầu khí.", "Giảm thủ tục, chống tham nhũng trong đấu thầu.", "Ổn định kinh tế, chính trị để thu hút đầu tư dài hạn.", "Đào tạo người dân địa phương tham gia ngành."]],
  ];
  o.forEach(([x, y, t, ds]) => {
    khung(s, x, y, 6.1, 2.25);
    doan(s, ["# " + t, ...ds], x + 0.15, y + 0.08, 5.8, 2.1, 15);
  });
  doan(s, [
    "Hướng nghiên cứu tác giả đề xuất: lặp lại nghiên cứu ở nước khác để so sánh; tách theo loại dự án; xét cả mặt tích cực của rủi ro.",
  ], 0.45, 6.25, 12.45, 0.8, 14);
}

// ===== 16. Ứng dụng, ưu nhược, xu hướng =====
{
  const s = slideMoi("Ứng dụng, ưu điểm, hạn chế và xu hướng", "PLS-SEM dùng nhiều trong marketing, hệ thống thông tin và quản lý xây dựng. Ưu điểm: không cần phân phối chuẩn, mô hình nhiều bậc. Hạn chế: thiên lệch loading và hệ số, không có chỉ số phù hợp toàn cục. Xu hướng: PLSpredict, HTMT, công cụ mã nguồn mở.");
  const o = [
    [0.45, 1.45, "Ứng dụng", ["Marketing, hệ thống thông tin, quản trị chiến lược.", "Quản lý xây dựng: nguyên nhân chậm tiến độ, vượt chi phí.", "Kết hợp RII, PIM: biết rủi ro nào quan trọng và nhóm nào ảnh hưởng mạnh."]],
    [6.75, 1.45, "Ưu điểm", ["Không cần dữ liệu phân phối chuẩn, hợp thang Likert.", "Chạy được mô hình nhiều biến, nhiều bậc.", "Có sẵn phần mềm: SmartPLS, seminr (R)."]],
    [0.45, 4.3, "Hạn chế", ["Loading thường bị ước lượng cao, hệ số đường dẫn thấp.", "Không có chỉ số phù hợp toàn cục được thừa nhận.", "Mô hình bậc cao có nhiều cách ước lượng.", "Dữ liệu một thời điểm chưa đủ khẳng định nhân quả."]],
    [6.75, 4.3, "Xu hướng", ["Đánh giá dự báo ngoài mẫu bằng PLSpredict.", "Dùng HTMT thay Fornell–Larcker.", "Chuẩn hóa cách ước lượng mô hình bậc cao.", "Công cụ mã nguồn mở như seminr (R)."]],
  ];
  o.forEach(([x, y, t, ds]) => {
    khung(s, x, y, 6.1, 2.65);
    doan(s, ["# " + t, ...ds], x + 0.15, y + 0.1, 5.8, 2.45, 16.5);
  });
}

// ===== 17. Từ bài báo đến hướng phát triển =====
{
  const s = slideMoi("Từ bài báo đến hướng cải thiện và phát triển", "Báo cáo kế thừa khung 13 nhóm, bảng hỏi hai chiều và quy trình RII, PIM, PLS-SEM của tác giả. Với mỗi điểm bài báo còn thiếu, báo cáo có một cách cải thiện và một kết quả cụ thể, trình bày ở các slide sau.");
  doan(s, ["Kế thừa từ tác giả: khung 13 nhóm rủi ro, bảng hỏi chấm cả xác suất và tác động, quy trình RII → PIM → PLS-SEM."], 0.45, 1.4, 12.45, 0.55, 15);
  bang(s, [["Điểm bài báo còn thiếu", "Báo cáo cải thiện, phát triển", "Kết quả"],
    ["Không công bố dữ liệu", "Tái hiện 3 hướng: số liệu in, mô phỏng 314 phiếu, dữ liệu thật Aceh", "Phần lớn số liệu khớp; tìm ra chỗ lệch (slide 18–19)"],
    ["Bảng 11 dùng hệ số nhóm → khối để kiểm định H1–H13", "Tính tổng hiệu ứng của từng nhóm tới thành công dự án", "0,03–0,12 (t = 4,6–7,8): có ý nghĩa nhưng nhỏ hơn nhiều"],
    ["Không báo cáo HTMT; Fornell–Larcker vi phạm ở RM", "Tính HTMT trên dữ liệu mô phỏng", "3 cặp vượt 0,85: MR–RM, PO–EC, SE–EC"],
    ["Chỉ khảo sát Yemen (tác giả đề xuất so sánh nước khác)", "Chạy lại toàn bộ quy trình trên dữ liệu Aceh", "Hai khối ngang nhau: kết quả phụ thuộc bối cảnh"],
    ["Đo trễ tiến độ bằng cảm nhận", "Đo độ trễ thật bằng MS Project ở 2 dự án Việt Nam", "Nghi Sơn +502 ngày; Thái Bình 2 ≈ 8,4 năm"],
    ["Chưa xét giai đoạn dự án", "Đối chiếu nguyên nhân theo giai đoạn ở 2 dự án", "Xây dựng: rủi ro nội bộ; vận hành: kinh tế, hợp đồng"],
    ["Dừng ở xếp hạng và khuyến nghị chung", "Kế hoạch ứng phó 10 rủi ro theo khả năng kiểm soát", "4/10 rủi ro nằm ngoài tầm kiểm soát (slide 21)"]],
    0.45, 2.05, 12.45, [3.7, 4.55, 4.2], 13, 0.6);
}

// ===== 18. Tái hiện (1) =====
{
  const s = slideMoi("Tái hiện (1): số liệu công bố và dữ liệu mô phỏng", "Số liệu đã in: RII, AVE, CR, Q² khớp; Fornell–Larcker không đạt ở RM; Bảng 8 và Hình 5 không thống nhất về biến kết quả. Mô phỏng 314 phiếu cho hệ số nhóm → khối và t cùng độ lớn Bảng 11. Nhưng đó là hệ số nhóm → khối; ảnh hưởng thật của từng nhóm tới thành công dự án chỉ 0,03–0,12.");
  doan(s, [
    "Vấn đề: tác giả không công bố dữ liệu, nên kiểm tra theo 3 hướng: số liệu đã in, dữ liệu mô phỏng, dữ liệu thật Aceh.",
    "# Số liệu đã in",
    "Khớp: RII 10/10, AVE và CR 13/13, Q² 3/3.",
    "Lệch: Fornell–Larcker không đạt ở RM (0,845 > 0,833); Bảng 8 in loading 5 câu của biến kết quả (AVE 0,494), không khớp AVE 0,549 tính từ 4 câu ở Hình 5.",
    "# 314 phiếu mô phỏng theo tham số bài báo",
    "Khớp: hệ số nhóm → khối bậc 2 và t (25–44) cùng độ lớn với Bảng 11; sai số hai đường khối → thành công ≈ 0,064.",
    "Phát hiện: Bảng 11 ghi “nhóm → thành công dự án” nhưng số liệu là hệ số nhóm → khối. Tổng hiệu ứng thật chỉ 0,03–0,12 (t = 4,6–7,8).",
  ], 0.45, 1.5, 6.5, 5.55, 14);
  HV.taiHien(s, 7.2, 1.45, 5.7, 2.6, "Quy trình tái hiện ba hướng");
  HV.soSanhT(s, 7.2, 4.15, 5.7, 2.9, "Giá trị t của 13 nhóm: bài báo và mô phỏng 314 phiếu",
    Object.fromEntries(Object.entries(mpTong).map(([k, r]) => [k, +r.t_bai_bao])), mpKhoi,
    Object.fromEntries(Object.entries(mpTong).map(([k, r]) => [k, +r.t])));
}

// ===== 19. Tái hiện (2): Aceh =====
{
  const s = slideMoi("Tái hiện (2): áp dụng trên dữ liệu thật Aceh", `Đúng hướng tác giả đề xuất: lặp lại nghiên cứu ở nước khác. Dữ liệu Rauzana, 68 nhà thầu ở Aceh. R² ${so(aceh.r2)}, β nội bộ ${so(aceh.bINT)}, bên ngoài ${so(aceh.bEXT)}: hai khối mạnh ngang nhau, khác Yemen.`);
  doan(s, [
    "Lý do: tác giả đề xuất lặp lại nghiên cứu ở nước khác để so sánh với Yemen.",
    "Dữ liệu: Rauzana (2021), Mendeley Data: 68 nhà thầu ở Aceh (Indonesia) chấm 60 nguyên nhân chậm tiến độ, 10 nhóm.",
    "Cách làm: đúng các bước của Kassem (α, RII, PLS-SEM hai bậc); không làm PIM vì phiếu không hỏi xác suất; loại 5 câu loading thấp theo Hình 6.",
    `Kết quả: β nội bộ = ${so(aceh.bINT, 3)} (t = ${so(aceh.tINT)}), β bên ngoài = ${so(aceh.bEXT, 3)} (t = ${so(aceh.tEXT)}), R² = ${so(aceh.r2)}; chấp nhận ${aceh.chapNhan.length}/${aceh.soGt} giả thuyết.`,
    "So với Kassem: hai khối mạnh ngang nhau, không phải bên ngoài mạnh hơn hẳn.",
  ], 0.45, 1.5, 6.6, 5.55, 15);
  anh(s, KQ("aceh_rii_top10.png"), 7.3, 1.5, 5.6, 2.8, "10 nguyên nhân có RII cao nhất (Aceh)");
  anh(s, KQ("th_aceh_gia_thuyet.png"), 7.3, 4.4, 5.6, 2.65, "Hệ số và khoảng tin cậy 95% của H1–H10");
}

// ===== 20. Hai ví dụ thực tế, đo bằng MS Project =====
{
  const s = slideMoi("Hai ví dụ thực tế: đo độ trễ bằng MS Project", "Bài báo đo trễ tiến độ bằng cảm nhận; ở đây đo bằng số ngày thật trên MS Project. Thái Bình 2 vượt 32,7% chi phí, khánh thành trễ khoảng 8,4 năm; Nghi Sơn vận hành thương mại trễ 502 ngày. Ở giai đoạn xây dựng, nguyên nhân thuộc rủi ro nội bộ, khác Yemen.");
  doan(s, [
    "# Nhiệt điện Thái Bình 2 (PVN)",
    "Đo được: vượt 10.293,7 tỷ đồng (+32,7%); khánh thành trễ ≈ 8,4 năm so với mốc ước tính.",
    "Nguyên nhân: chỉ định PVC làm tổng thầu khi chưa đủ điều kiện (Thanh tra Chính phủ, 2020); gần như dừng thi công từ 8/2018.",
    "# Lọc hóa dầu Nghi Sơn",
    "Đo được: hoàn thành cơ khí trễ 120 ngày; vận hành thương mại trễ 502 ngày.",
    "Nguyên nhân: lỗi mối hàn, lỗi thi công; khi vận hành: giá dầu, COVID-19, hợp đồng bao tiêu 15 năm.",
    "# Đối chiếu với bài báo",
    "~ Giai đoạn xây dựng: nguyên nhân thuộc rủi ro nội bộ (chủ đầu tư, nhà thầu, đấu thầu), khác Yemen; rủi ro bên ngoài nổi lên khi vận hành (cách xếp nhóm là diễn giải của báo cáo).",
  ], 0.45, 1.5, 6.6, 5.55, 14);
  anh(s, KQ("bd_thai_binh_2.png"), 7.3, 1.45, 5.6, 2.6, "Tổng mức đầu tư và tiến độ Thái Bình 2");
  anh(s, SH("ms_nghi_son_variance_bang.png"), 7.3, 4.2, 5.6, 2.85, "Độ trễ Nghi Sơn trên MS Project (cột Chênh lệch)");
}

// ===== 21. Kế hoạch ứng phó =====
{
  const s = slideMoi("Phát triển: kế hoạch ứng phó rủi ro", "Bài báo dừng ở xếp hạng và khuyến nghị chung. Báo cáo chuyển 10 rủi ro hàng đầu thành kế hoạch ứng phó. Bốn rủi ro nằm ngoài tầm kiểm soát chỉ có thể chuyển giao hoặc báo cáo lên trên.");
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
    "Cơ sở: 5 chiến lược cho mối đe dọa: né tránh, chuyển giao, giảm thiểu, chấp nhận, báo cáo lên trên; cụ thể hóa khuyến nghị chung của tác giả.",
    "Nhận xét 1: theo Bảng 6, PIM chỉ tách hai mức (đỏ đậm: hạng 1–5; đỏ: hạng 6–10), cần thêm tiêu chí khả năng kiểm soát.",
    "Nhận xét 2: 4/10 rủi ro (CL2, PO1, FM3, EC1) nằm ngoài tầm kiểm soát của dự án.",
    "Nhận xét 3: 6 rủi ro còn lại người quản lý dự án xử lý được, nhất là khâu khả thi – thiết kế.",
  ], 8.6, 1.5, 4.3, 5.55, 14);
}

// ===== 22. Mô hình đề xuất và kết luận =====
{
  const s = slideMoi("Mô hình đề xuất và kết luận", "Mô hình đề xuất giữ hai khối rủi ro và biến kết quả cảm nhận của tác giả, thêm biến kết quả đo thực bằng MS Project, chiều giai đoạn dự án, cách báo cáo đầy đủ hơn và dữ liệu nhiều bối cảnh. Kết luận: kết luận chính của tác giả dùng được, nhưng mức ảnh hưởng từng nhóm nhỏ hơn và kết quả phụ thuộc bối cảnh.");
  HV.deXuat(s, 0.45, 1.45, 7.0, 5.6, "Mô hình đề xuất phát triển từ mô hình của Kassem");
  khung(s, 7.75, 1.45, 5.15, 5.6);
  doan(s, [
    "# Kết luận",
    "Kết luận chính của tác giả nhất quán với số liệu: ở Yemen, rủi ro bên ngoài mạnh hơn rủi ro nội bộ.",
    "Ảnh hưởng của từng nhóm tới thành công dự án nhỏ hơn con số Bảng 11 gợi ý.",
    "Aceh và hai dự án Việt Nam (giai đoạn xây dựng) cho kết quả khác: kết quả phụ thuộc bối cảnh.",
    "# Hướng phát triển",
    "Thêm biến kết quả đo thực (ngày trễ, % vượt chi phí) và chiều giai đoạn dự án vào mô hình.",
    "Báo cáo tổng hiệu ứng, HTMT, PLSpredict và công bố dữ liệu.",
  ], 7.9, 1.55, 4.85, 5.4, 15);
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
