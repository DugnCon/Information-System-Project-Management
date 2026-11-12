// Sơ đồ vẽ trực tiếp bằng hình khối PowerPoint (sửa được trên PowerPoint, Canva).
// Mỗi hàm vẽ vào một vùng (X, Y, W, H) của slide, đơn vị inch.

module.exports = function taoHinhVe(pres, FONT) {
  const DEN = "1F2937";
  const NAVY = "12357A";
  const XANH_NHAT = "E8EEF7";
  const VIEN = "8EA9DB";
  const CAM = "C55A11";
  const CAM_NHAT = "FBE5D6";
  const LUC_NHAT = "E2EFDA";
  const LUC = "548235";
  const DO_NHAT = "F8D7D3";
  const MUI = "5B7DB1";
  const so = (v, k = 3) => Number(v).toFixed(k).replace(".", ",");

  function hop(s, x, y, w, h, text, o = {}) {
    s.addText(text, {
      shape: o.oval ? pres.shapes.OVAL : o.vuong ? pres.shapes.RECTANGLE : pres.shapes.ROUNDED_RECTANGLE,
      rectRadius: o.r ?? 0.07, x, y, w, h,
      fill: { color: o.fill || XANH_NHAT },
      line: o.khongVien ? { type: "none" } : { color: o.line || VIEN, width: o.lw || 1 },
      fontFace: FONT, fontSize: o.co || 11, bold: !!o.dam, color: o.mau || DEN,
      align: o.align || "center", valign: o.valign || "middle", margin: o.margin ?? 0.05, lineSpacingMultiple: 0.95,
    });
  }

  // Thẻ có tiêu đề in đậm và các gạch đầu dòng
  function the(s, x, y, w, h, tieuDe, dong, o = {}) {
    const co = o.co || 10;
    const run = [{ text: tieuDe, options: { bold: true, fontSize: co + 1, color: o.mauTieuDe || NAVY, breakLine: dong.length > 0, paraSpaceAfter: 2 } }];
    dong.forEach((d, i) => run.push({ text: d, options: { bullet: { indent: 10 }, fontSize: co, color: DEN, breakLine: i < dong.length - 1 } }));
    s.addText(run, {
      shape: pres.shapes.ROUNDED_RECTANGLE, rectRadius: 0.07, x, y, w, h,
      fill: { color: o.fill || "FFFFFF" }, line: { color: o.line || VIEN, width: 1.25 },
      fontFace: FONT, align: "left", valign: "top", margin: [6, 8, 4, 8], lineSpacingMultiple: 0.95,
    });
  }

  function net(s, x1, y1, x2, y2, o = {}) {
    s.addShape(pres.shapes.LINE, {
      x: Math.min(x1, x2), y: Math.min(y1, y2), w: Math.abs(x2 - x1), h: Math.abs(y2 - y1),
      flipH: x2 < x1, flipV: y2 < y1,
      line: { color: o.mau || MUI, width: o.lw || 1.25, dashType: o.gach ? "dash" : "solid", ...(o.mui === false ? {} : { endArrowType: "triangle" }) },
    });
  }

  function gap(s, diem, o = {}) {
    for (let i = 0; i < diem.length - 1; i++)
      net(s, diem[i][0], diem[i][1], diem[i + 1][0], diem[i + 1][1], { ...o, mui: i === diem.length - 2 && o.mui !== false });
  }

  function chuThich(s, X, Y, W, text) {
    s.addText(text, { x: X, y: Y, w: W, h: 0.28, fontSize: 10, italic: true, color: "555555", fontFace: FONT, align: "center", margin: 0 });
  }

  // ---------- Hình 1: tổng quan tài liệu dạng phễu ----------
  function hinh1(s, X, Y, W, H, cap) {
    const nhanW = 1.2, gx = X + nhanW + 0.1, gW = W - nhanW - 0.1;
    const hang = [
      ["Giai đoạn 1\nTìm kiếm", "Từ khóa; CSDL tạp chí, báo cáo dầu khí; 2000–2018", 256],
      ["Giai đoạn 2\nSàng lọc", "Có từ khóa ở tiêu đề, tóm tắt, kết luận", 192],
      ["Giai đoạn 3\nĐối chiếu", "Nội dung liên quan đến nghiên cứu", 106],
    ];
    const rh = 0.95;
    hang.forEach(([gd, tc, n], i) => {
      const y = Y + i * rh;
      hop(s, X, y, nhanW, 0.5, gd, { fill: NAVY, mau: "FFFFFF", co: 9.5, dam: true, khongVien: true });
      const bw = Math.max(1.2, gW * n / 256);
      const bx = gx + (gW - bw) / 2;
      hop(s, bx, y, bw, 0.5, `${n} bài`, { fill: "D6E2F3", co: 13, dam: true, mau: NAVY, line: VIEN });
      s.addText(tc, { x: gx, y: y + 0.52, w: gW, h: 0.3, fontSize: 9, color: "444444", fontFace: FONT, align: "center", margin: 0 });
      if (i < hang.length - 1) net(s, gx + gW / 2, y + 0.82, gx + gW / 2, y + rh);
    });
    const y4 = Y + 3 * rh;
    net(s, gx + gW / 2, y4 - rh + 0.82, gx + gW / 2, y4);
    hop(s, X, y4, nhanW, 0.62, "Phân loại\n106 bài", { fill: NAVY, mau: "FFFFFF", co: 9.5, dam: true, khongVien: true });
    const bw = (gW - 0.2) / 3;
    [["8 bài", "xây dựng ở Yemen"], ["92 bài", "xây dựng nói chung"], ["6 bài", "xây dựng dầu khí"]].forEach(([a, b], i) =>
      hop(s, gx + i * (bw + 0.1), y4, bw, 0.62, [{ text: a, options: { bold: true, fontSize: 12, color: NAVY, breakLine: true } }, { text: b, options: { fontSize: 8.5 } }], { fill: "FFFFFF" }));
    const y5 = y4 + 0.82;
    net(s, gx + gW / 2, y4 + 0.62, gx + gW / 2, y5);
    hop(s, X, y5, W, 0.45, "Giai đoạn 4: xây dựng khung nghiên cứu", { fill: LUC_NHAT, line: "A9D08E", co: 11, dam: true, mau: "375623" });
    if (cap) chuThich(s, X, y5 + 0.55, W, cap);
  }

  // ---------- Quy trình nghiên cứu của bài báo (dạng chữ S) ----------
  function quyTrinh(s, X, Y, W, H, cap) {
    const g = 0.25, bw = (W - 2 * g) / 3, bh = 0.85;
    const buoc1 = [["1", "Tổng quan tài liệu", "106 bài"], ["2", "Khảo sát thử", "4 chuyên gia: 61 → 51 yếu tố"], ["3", "Khảo sát chính thức", "314 phiếu, 3 bên"]];
    const buoc2 = [["4", "Cronbach's α", "độ tin cậy thang đo"], ["5", "RII và PIM", "xếp hạng rủi ro"], ["6", "PLS-SEM hai bậc", "rủi ro → thành công"]];
    const o = (so_, a, b, fill) => [{ text: `${so_}. ${a}`, options: { bold: true, fontSize: 11, color: NAVY, breakLine: true } }, { text: b, options: { fontSize: 10, color: DEN } }];
    s.addText("Giai đoạn 1: xây dựng khung rủi ro và thu dữ liệu", { x: X, y: Y, w: W, h: 0.3, fontSize: 11, bold: true, color: NAVY, fontFace: FONT, margin: 0 });
    const y1 = Y + 0.35;
    buoc1.forEach(([n, a, b], i) => {
      hop(s, X + i * (bw + g), y1, bw, bh, o(n, a, b), { fill: XANH_NHAT });
      if (i) net(s, X + i * (bw + g) - g, y1 + bh / 2, X + i * (bw + g), y1 + bh / 2);
    });
    s.addText("Giai đoạn 2: phân tích", { x: X, y: y1 + bh + 0.25, w: W, h: 0.3, fontSize: 11, bold: true, color: CAM, fontFace: FONT, margin: 0 });
    const y2 = y1 + bh + 0.6;
    // hàng 2 chạy từ phải sang trái để nối liền với hàng 1
    buoc2.forEach(([n, a, b], i) => {
      const x = X + (2 - i) * (bw + g);
      hop(s, x, y2, bw, bh, o(n, a, b), { fill: CAM_NHAT, line: "F4B183" });
      if (i) net(s, x + bw + g, y2 + bh / 2, x + bw, y2 + bh / 2);
    });
    net(s, X + 2 * (bw + g) + bw / 2, y1 + bh, X + 2 * (bw + g) + bw / 2, y2);
    const y3 = y2 + bh + 0.35;
    net(s, X + bw / 2, y2 + bh, X + bw / 2, y3);
    hop(s, X, y3, W, 0.55, "Mô hình rủi ro → khuyến nghị cho chủ đầu tư, nhà thầu, tư vấn, chính phủ", { fill: LUC_NHAT, line: "A9D08E", co: 11.5, dam: true, mau: "375623" });
    if (cap) chuThich(s, X, y3 + 0.65, W, cap);
  }

  // ---------- Hình 2: các bước thiết kế bảng hỏi ----------
  function hinh2(s, X, Y, W, H, cap) {
    const g = 0.35, cw = (W - g) / 2, xl = X, xr = X + cw + g;
    const trai = [
      ["Xác định dữ liệu và định nghĩa", ["Tra cứu CSDL trực tuyến", "Tra cứu CSDL tạp chí", "Phỏng vấn chuyên gia"], 1.15],
      ["Xác định cách khảo sát", ["Quyết định cách thu thập dữ liệu"], 0.72],
      ["Xây dựng thang đo", ["Thang định danh", "Thang thứ bậc", "Thang khoảng"], 1.15],
    ];
    const phai = [
      ["Bản nháp bảng hỏi", ["Mục tiêu nghiên cứu", "Đối tượng trả lời", "Cấu trúc bảng hỏi"], 1.15],
      ["Khảo sát thử", ["Mức độ phản hồi", "Tính giá trị", "Độ tin cậy", "Giá trị ngoại lai"], 1.35],
      ["Thẩm định bảng hỏi", ["Lấy ý kiến chuyên gia", "Chỉnh sửa bảng hỏi"], 0.95],
    ];
    const vg = 0.3;
    let y = Y + 0.15, cuoi = 0;
    trai.forEach(([t, d, h], i) => {
      the(s, xl, y, cw, h, `${i + 1}. ${t}`, d, { co: 9.5 });
      if (i < trai.length - 1) net(s, xl + cw / 2, y + h, xl + cw / 2, y + h + vg);
      cuoi = y + h; y += h + vg;
    });
    const xm = X + cw + g / 2;
    gap(s, [[xl + cw / 2, cuoi], [xl + cw / 2, cuoi + 0.18], [xm, cuoi + 0.18], [xm, Y], [xr + cw / 2, Y], [xr + cw / 2, Y + 0.15]]);
    y = Y + 0.15;
    phai.forEach(([t, d, h], i) => {
      the(s, xr, y, cw, h, `${i + 4}. ${t}`, d, { co: 9.5 });
      net(s, xr + cw / 2, y + h, xr + cw / 2, y + h + vg);
      y += h + vg;
    });
    hop(s, xr, y, cw, 0.45, "7. Bảng hỏi chính thức", { fill: NAVY, mau: "FFFFFF", co: 11, dam: true, khongVien: true });
    if (cap) chuThich(s, X, y + 0.55, W, cap);
  }

  // ---------- Hình 3: ma trận rủi ro 5 x 5 (bảng có tô màu) ----------
  function hinh3(s, X, Y, W, H, cap) {
    const X1 = "92D050", X2 = "00B050", V = "FFFF00", D = "FF0000", DS = "A5192A";
    const mau = { 5: [X2, V, D, DS, DS], 4: [X2, V, D, D, DS], 3: [X2, X2, V, D, D], 2: [X1, X2, V, V, D], 1: [X1, X1, X2, V, D] };
    const ten = ["Rất thấp", "Thấp", "Trung bình", "Cao", "Rất cao"];
    const vt = ["RT", "T", "TB", "C", "RC"];
    const dau = { fill: { color: XANH_NHAT }, bold: true, color: NAVY };
    const rows = [[{ text: "Xác suất \\ Tác động", options: { ...dau, fontSize: 8 } },
      ...ten.map((t, i) => ({ text: `${i + 1}. ${t}`, options: dau }))]];
    for (let p = 5; p >= 1; p--) {
      rows.push([{ text: `${p}. ${ten[p - 1]}`, options: dau },
        ...mau[p].map((m, i) => ({ text: `${vt[i]}, ${vt[p - 1]}`, options: { fill: { color: m }, bold: true, color: [D, DS].includes(m) ? "FFFFFF" : "000000" } }))]);
    }
    const cw = W / 6;
    s.addTable(rows, { x: X, y: Y, w: W, colW: [cw * 1.3, ...Array(5).fill((W - cw * 1.3) / 5)], rowH: (H - 0.32) / 6,
      fontFace: FONT, fontSize: 9, align: "center", valign: "middle", border: { type: "solid", pt: 0.75, color: "FFFFFF" }, margin: 0.02 });
    if (cap) chuThich(s, X, Y + H - 0.28, W, cap);
  }

  // ---------- Hình 6: quy tắc giữ hoặc loại câu hỏi ----------
  function hinh6(s, X, Y, W, H, cap) {
    const g = 0.12, c1 = 1.3, c3 = 1.3, c2 = W - c1 - c3 - 2 * g;
    const x2 = X + c1 + g, x3 = x2 + c2 + g;
    hop(s, X, Y, W, 0.5, "Kiểm tra hệ số tải ngoài (loading) của từng câu hỏi", { fill: NAVY, mau: "FFFFFF", co: 12, dam: true, khongVien: true });
    const y1 = Y + 0.75, h1 = 0.75;
    hop(s, X, y1, c1, h1, "Loading\n< 0,40", { co: 11.5, dam: true });
    hop(s, x2, y1, c2, h1, "0,40 ≤ loading < 0,70", { co: 11.5, dam: true });
    hop(s, x3, y1, c3, h1, "Loading\n≥ 0,70", { co: 11.5, dam: true });
    [X + c1 / 2, x2 + c2 / 2, x3 + c3 / 2].forEach((x) => net(s, x, Y + 0.5, x, y1));
    const y2 = y1 + h1 + 0.35, h2 = 0.85;
    hop(s, X, y2, c1, h2, "Loại câu hỏi", { fill: DO_NHAT, line: "E6A19B", co: 11.5, dam: true });
    hop(s, x2, y2, c2, h2, "Thử bỏ câu hỏi, xem AVE và CR có vượt ngưỡng không", { fill: "FFFFFF", co: 11 });
    hop(s, x3, y2, c3, h2, "Giữ câu hỏi", { fill: LUC_NHAT, line: "A9D08E", co: 11.5, dam: true });
    [X + c1 / 2, x2 + c2 / 2, x3 + c3 / 2].forEach((x) => net(s, x, y1 + h1, x, y2));
    const y3 = y2 + h2 + 0.35, h3 = 0.75, bw = (c2 - g) / 2;
    hop(s, x2, y3, bw, h3, "Có: bỏ câu làm\nchỉ số vượt ngưỡng", { fill: "FFFFFF", co: 10.5 });
    hop(s, x2 + bw + g, y3, bw, h3, "Không: bỏ câu\nkhông giúp gì", { fill: "FFFFFF", co: 10.5 });
    gap(s, [[x2 + c2 / 2, y2 + h2], [x2 + c2 / 2, y2 + h2 + 0.17], [x2 + bw / 2, y2 + h2 + 0.17], [x2 + bw / 2, y3]]);
    gap(s, [[x2 + c2 / 2, y2 + h2 + 0.17], [x2 + bw + g + bw / 2, y2 + h2 + 0.17], [x2 + bw + g + bw / 2, y3]]);
    const y4 = y3 + h3 + 0.3, h4 = 0.6;
    hop(s, x2, y4, bw, h4, "Loại câu hỏi", { fill: DO_NHAT, line: "E6A19B", co: 11, dam: true });
    hop(s, x2 + bw + g, y4, bw, h4, "Giữ câu hỏi", { fill: LUC_NHAT, line: "A9D08E", co: 11, dam: true });
    net(s, x2 + bw / 2, y3 + h3, x2 + bw / 2, y4);
    net(s, x2 + bw + g + bw / 2, y3 + h3, x2 + bw + g + bw / 2, y4);
    if (cap) chuThich(s, X, y4 + h4 + 0.12, W, cap);
  }

  // ---------- Hình 8: hệ số đường dẫn, thanh ngang ----------
  function hinh8(s, X, Y, W, H, cap) {
    const dl = [
      ["Khối bên ngoài → thành công", 0.673, 1], ["Chính trị (PO)", 0.236], ["Kinh tế (EC)", 0.231], ["Quản lý dự án (MR)", 0.213],
      ["Khối nội bộ → thành công", 0.2, 1], ["Khả thi, thiết kế (FD)", 0.197], ["Nguồn lực, vật tư (RM)", 0.186], ["An ninh (SE)", 0.18],
      ["Chủ đầu tư (CL)", 0.169], ["Môi trường, an toàn (EN)", 0.154], ["Người dân địa phương (LP)", 0.152], ["Bất khả kháng (FM)", 0.152],
      ["Đấu thầu, hợp đồng (TC)", 0.143], ["Nhà thầu (CO)", 0.114], ["Tư vấn (CN)", 0.097],
    ];
    const lw = 2.25, px = X + lw + 0.08, pw = W - lw - 0.08 - 0.55;
    const top = Y + 0.4, rh = (H - 0.4 - (cap ? 0.35 : 0)) / dl.length;
    s.addText([{ text: "■ ", options: { color: CAM } }, { text: "khối → thành công dự án    ", options: { color: DEN } },
      { text: "■ ", options: { color: "4472C4" } }, { text: "nhóm → khối bậc 2", options: { color: DEN } }],
      { x: X, y: Y, w: W, h: 0.3, fontSize: 9.5, fontFace: FONT, margin: 0, align: "left" });
    dl.forEach(([t, v, khoi], i) => {
      const y = top + i * rh;
      s.addText(t, { x: X, y, w: lw, h: rh, fontSize: 9.5, bold: !!khoi, color: DEN, fontFace: FONT, align: "right", valign: "middle", margin: 0 });
      const bw = pw * v / 0.7;
      s.addShape(pres.shapes.RECTANGLE, { x: px, y: y + rh * 0.18, w: bw, h: rh * 0.64, fill: { color: khoi ? CAM : "4472C4" }, line: { type: "none" } });
      s.addText(so(v), { x: px + bw + 0.05, y, w: 0.55, h: rh, fontSize: 9, bold: !!khoi, color: DEN, fontFace: FONT, valign: "middle", margin: 0 });
    });
    s.addShape(pres.shapes.LINE, { x: px, y: top, w: 0, h: rh * dl.length, line: { color: "888888", width: 0.75 } });
    if (cap) chuThich(s, X, top + rh * dl.length + 0.05, W, cap);
  }

  // ---------- So sánh giá trị t (cột nhóm) ----------
  function soSanhT(s, X, Y, W, H, cap, bao, khoi, tong) {
    const nhom = ["CL", "CO", "CN", "FD", "TC", "RM", "MR", "EC", "PO", "LP", "EN", "SE", "FM"];
    const mau = [CAM, "4472C4", "A9C4EB"];
    const nhan = ["Bài báo (Bảng 11)", "Mô phỏng: nhóm → khối", "Mô phỏng: tổng hiệu ứng"];
    const lw3 = (W - 0.35) / 3;
    let lx = X + 0.35;
    nhan.forEach((t, i) => {
      s.addShape(pres.shapes.RECTANGLE, { x: lx, y: Y + 0.07, w: 0.12, h: 0.12, fill: { color: mau[i] }, line: { type: "none" } });
      s.addText(t, { x: lx + 0.15, y: Y - 0.02, w: lw3 - 0.17, h: 0.36, fontSize: W < 5 ? 7.5 : 8.5, color: DEN, fontFace: FONT, margin: 0, valign: "top" });
      lx += lw3;
    });
    const px = X + 0.35, py = Y + 0.4, pw = W - 0.4, ph = H - 0.4 - 0.3 - (cap ? 0.32 : 0), ymax = 50;
    [0, 10, 20, 30, 40, 50].forEach((v) => {
      const y = py + ph - ph * v / ymax;
      s.addShape(pres.shapes.LINE, { x: px, y, w: pw, h: 0, line: { color: v ? "E5E7EB" : "888888", width: v ? 0.5 : 0.75 } });
      s.addText(String(v), { x: X, y: y - 0.1, w: 0.3, h: 0.2, fontSize: 8, color: "555555", fontFace: FONT, align: "right", margin: 0 });
    });
    const yt = py + ph - ph * 1.96 / ymax;
    s.addShape(pres.shapes.LINE, { x: px, y: yt, w: pw, h: 0, line: { color: "555555", width: 0.75, dashType: "dash" } });
    const gw = pw / nhom.length, bw = gw * 0.26;
    nhom.forEach((n, i) => {
      [bao[n], khoi[n], tong[n]].forEach((v, k) => {
        const h = ph * v / ymax;
        s.addShape(pres.shapes.RECTANGLE, { x: px + i * gw + gw * 0.11 + k * bw, y: py + ph - h, w: bw, h, fill: { color: mau[k] }, line: { type: "none" } });
      });
      s.addText(n, { x: px + i * gw, y: py + ph + 0.03, w: gw, h: 0.22, fontSize: 8.5, color: DEN, fontFace: FONT, align: "center", margin: 0 });
    });
    s.addText("t = 1,96", { x: px - 0.05, y: yt - 0.2, w: 0.7, h: 0.2, fontSize: 7.5, color: "555555", fontFace: FONT, align: "left", margin: 0 });
    if (cap) chuThich(s, X, py + ph + 0.3, W, cap);
  }

  // ---------- Quy trình tái hiện ba hướng ----------
  function taiHien(s, X, Y, W, H, cap) {
    hop(s, X + W * 0.2, Y, W * 0.6, 0.4, "Bài báo không công bố dữ liệu gốc", { fill: NAVY, mau: "FFFFFF", co: 10.5, dam: true, khongVien: true });
    const g = 0.15, cw = (W - 2 * g) / 3, y = Y + 0.7, ch = H - 0.7 - 0.75 - (cap ? 0.32 : 0);
    const cot = [
      ["Hướng 1: số liệu đã in", ["Gõ lại Bảng 5–9, 11–14", "Tính lại, đối chiếu"], XANH_NHAT, VIEN],
      ["Hướng 2: mô phỏng", ["314 phiếu theo tham số bài báo", "Chạy lại PLS-SEM, HTMT"], CAM_NHAT, "F4B183"],
      ["Hướng 3: dữ liệu thật", ["68 nhà thầu Aceh", "Làm lại 4 bước của Kassem"], "E9E2F3", "B4A7D6"],
    ];
    gap(s, [[X + W / 2, Y + 0.4], [X + W / 2, Y + 0.55]], { mui: false });
    gap(s, [[X + cw / 2, Y + 0.55], [X + W - cw / 2, Y + 0.55]], { mui: false });
    cot.forEach(([t, d, f, l], i) => {
      const x = X + i * (cw + g);
      net(s, x + cw / 2, Y + 0.55, x + cw / 2, y);
      the(s, x, y, cw, ch, t, d, { co: 9, fill: f, line: l });
      net(s, x + cw / 2, y + ch, x + cw / 2, y + ch + 0.3);
    });
    hop(s, X, y + ch + 0.3, W, 0.42, "So sánh với bài báo: chỗ khớp, chỗ lệch, nguyên nhân", { fill: LUC_NHAT, line: "A9D08E", co: 10.5, dam: true, mau: "375623" });
    if (cap) chuThich(s, X, y + ch + 0.78, W, cap);
  }

  // ---------- Mô hình đề xuất ----------
  function deXuat(s, X, Y, W, H, cap) {
    const giu = { fill: XANH_NHAT, co: 11.5, dam: true, mau: NAVY };
    const them = { fill: CAM_NHAT, line: "F4B183", co: 11.5, dam: true, mau: "843C0C" };
    s.addShape(pres.shapes.RECTANGLE, { x: X, y: Y + 0.05, w: 0.18, h: 0.18, fill: { color: XANH_NHAT }, line: { color: VIEN, width: 0.75 } });
    s.addText("giữ từ bài báo", { x: X + 0.24, y: Y, w: 1.4, h: 0.28, fontSize: 9.5, fontFace: FONT, margin: 0, valign: "middle" });
    s.addShape(pres.shapes.RECTANGLE, { x: X + 1.7, y: Y + 0.05, w: 0.18, h: 0.18, fill: { color: CAM_NHAT }, line: { color: "F4B183", width: 0.75 } });
    s.addText("báo cáo đề xuất thêm", { x: X + 1.94, y: Y, w: 2.0, h: 0.28, fontSize: 9.5, fontFace: FONT, margin: 0, valign: "middle" });
    const bw = 2.35, bh = 0.85, xl = X, xr = X + W - bw;
    const yA = Y + 1.35, yB = Y + 2.6;
    hop(s, X + W / 2 - 1.75, Y + 0.45, 3.5, 0.6, "Giai đoạn dự án: xây dựng / vận hành (biến điều tiết)", { ...them, co: 10.5 });
    hop(s, xl, yA, bw, bh, "Rủi ro nội bộ\n(7 nhóm)", giu);
    hop(s, xl, yB, bw, bh, "Rủi ro bên ngoài\n(6 nhóm)", giu);
    hop(s, xr, yA, bw, bh, "Ảnh hưởng cảm nhận\n(5 hậu quả)", giu);
    hop(s, xr, yB, bw, bh, "Kết quả đo thực\n(ngày trễ, % vượt chi phí)", them);
    // hai khối rủi ro gom vào một điểm rồi tỏa sang hai biến kết quả
    const hx = X + W / 2, hy = (yA + yB + bh) / 2;
    gap(s, [[xl + bw, yA + bh / 2], [hx - 0.35, yA + bh / 2], [hx - 0.35, hy], [hx, hy]], { mui: false });
    gap(s, [[xl + bw, yB + bh / 2], [hx - 0.35, yB + bh / 2], [hx - 0.35, hy]], { mui: false });
    gap(s, [[hx, hy], [hx + 0.35, hy], [hx + 0.35, yA + bh / 2], [xr, yA + bh / 2]]);
    gap(s, [[hx + 0.35, hy], [hx + 0.35, yB + bh / 2], [xr, yB + bh / 2]]);
    net(s, hx, Y + 1.05, hx, hy - 0.05, { gach: true, mau: CAM });
    const y3 = yB + bh + 0.3;
    hop(s, X, y3, W, 0.5, "Báo cáo đủ: tổng hiệu ứng từng nhóm, HTMT, PLSpredict; công bố dữ liệu", { ...them, co: 11 });
    hop(s, X, y3 + 0.62, W, 0.5, "Dữ liệu nhiều bối cảnh: Yemen, Aceh, dự án Việt Nam", { ...them, co: 11 });
    if (cap) chuThich(s, X, y3 + 1.2, W, cap);
  }

  // Bảng kiểu bài báo: tiêu đề trên, kẻ đậm trên/dưới, kẻ mảnh dưới tiêu đề cột, không kẻ dọc
  function bangBao(s, X, Y, W, colW, tieuDe, dau, dong, o = {}) {
    const co = o.co || 9, rh = o.rh || 0.26, hd = o.hd || 0.42;
    const xs = colW.reduce((a, w, i) => [...a, a[i] + w], [X]);
    const ke = (y, day) => s.addShape(pres.shapes.LINE, { x: X, y, w: W, h: 0, line: { color: "000000", width: day ? 1.25 : 0.6 } });
    const o1 = (txt, i, y, h, opt = {}) => s.addText(txt, { x: xs[i], y, w: colW[i], h, fontFace: FONT, fontSize: co, color: "000000",
      margin: 0.02, valign: "middle", align: i === 0 ? "left" : "center", ...opt });
    s.addText(tieuDe, { x: X, y: Y, w: W, h: 0.26, fontFace: FONT, fontSize: co + 1.5, color: "000000", margin: 0, align: "left" });
    const yt = Y + 0.3;
    ke(yt, true);
    dau.forEach((d, i) => o1(d, i, yt + 0.02, hd, { bold: true }));
    let y = yt + hd + 0.04;
    ke(y, false);
    dong.forEach((r) => {
      if (r.ngan) { ke(y + 0.01, false); return; }
      const cells = r.o || r;
      cells.forEach((c, i) => o1(c, i, y + 0.01, rh, r.dam ? { bold: true } : (r.mau ? { color: r.mau } : {})));
      y += rh;
    });
    ke(y + 0.03, true);
    if (o.ghiChu) s.addText(o.ghiChu, { x: X, y: y + 0.07, w: W, h: 0.4, fontFace: FONT, fontSize: co - 0.5, italic: true, color: "333333", margin: 0, valign: "top" });
    return y + 0.03;
  }

  return { bangBao, hop, the, net, gap, hinh1, quyTrinh, hinh2, hinh3, hinh6, hinh8, soSanhT, taiHien, deXuat };
};
