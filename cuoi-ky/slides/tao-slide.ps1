# Tạo slide cuối kỳ từ khung slide giữa kỳ (v7). Chạy lại được: mỗi lần chép lại từ v7.
# Cách chạy: powershell -ExecutionPolicy Bypass -File tao-slide.ps1 [-PngDir <thư mục ảnh kiểm tra>]
param([string]$PngDir = "")
$ErrorActionPreference = 'Stop'

$root   = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)   # thư mục "Quan ly du an HTTT"
$hinh   = Join-Path $root "cuoi-ky\ket-qua\hinh"
$outDir = $PSScriptRoot
$tpl    = Get-ChildItem $root -Filter "*Slides_v7.pptx" | Select-Object -First 1
$out    = Join-Path $outDir ("23020518_" + [char]0x0110 + [char]0x00E0 + "m " + [char]0x0110 + [char]0x1EA1 + "i D" + [char]0x0169 + "ng_Slides_CuoiKy.pptx")
$pdf    = [IO.Path]::ChangeExtension($out, ".pdf")

# ---------- màu (theo khung giữa kỳ) ----------
function C([string]$hex) { $r=[Convert]::ToInt32($hex.Substring(0,2),16); $g=[Convert]::ToInt32($hex.Substring(2,2),16); $b=[Convert]::ToInt32($hex.Substring(4,2),16); return [int]($r + 256*$g + 65536*$b) }
$NAVY='12357A'; $LIGHT='D6E2F3'; $BORDER='8EA9DB'; $GRID='B8C2CC'; $TEXT='111111'; $GRAY='555555'
$GFILL='E2EFDA'; $GLINE='A9D08E'; $GTEXT='375623'; $RED='B00020'; $ARROW='5B7DB1'
$FONT='Cambria'

# ---------- hàm vẽ ----------
function Add-Box($s, [double]$x, [double]$y, [double]$w, [double]$h, $o) {
  $shape = if ($o.shape -eq 'round') { 5 } else { 1 }
  if ($o.fill -or $o.line) { $b = $s.Shapes.AddShape($shape, $x, $y, $w, $h) } else { $b = $s.Shapes.AddTextbox(1, $x, $y, $w, $h) }
  if ($shape -eq 5) { $b.Adjustments.Item(1) = 0.12 }
  if ($o.fill) { $b.Fill.Visible = -1; $b.Fill.Solid(); $b.Fill.ForeColor.RGB = (C $o.fill) } else { $b.Fill.Visible = 0 }
  if ($o.line) { $b.Line.Visible = -1; $b.Line.ForeColor.RGB = (C $o.line); $b.Line.Weight = 1 } else { $b.Line.Visible = 0 }
  $b.Shadow.Visible = 0
  $tf = $b.TextFrame
  $tf.WordWrap = -1; $tf.AutoSize = 0
  $m = if ($null -ne $o.margin) { $o.margin } else { if ($o.fill -or $o.line) { 6 } else { 0 } }
  $tf.MarginLeft = $m; $tf.MarginRight = $m; $tf.MarginTop = [Math]::Min($m,4); $tf.MarginBottom = [Math]::Min($m,4)
  $tf.VerticalAnchor = switch ($o.anchor) { 'm' {3} 'b' {4} default {1} }
  $items = @($o.text)
  $plain = @(); foreach ($it in $items) { if ($it -is [hashtable]) { $plain += ($it.t -replace '\|','') } else { $plain += ($it -replace '\|','') } }
  $tr = $tf.TextRange
  $tr.Text = ($plain -join "`r")
  $tr.Font.Name = $FONT
  $tr.Font.Size = if ($o.size) { $o.size } else { 16 }
  $tr.Font.Bold = if ($o.bold) { -1 } else { 0 }
  $tr.Font.Italic = if ($o.italic) { -1 } else { 0 }
  $tr.Font.Color.RGB = (C $(if ($o.color) { $o.color } else { $TEXT }))
  $tr.ParagraphFormat.Alignment = switch ($o.align) { 'c' {2} 'r' {3} default {1} }
  $tr.ParagraphFormat.SpaceAfter = if ($null -ne $o.space) { $o.space } else { 0 }
  $tr.ParagraphFormat.SpaceBefore = 0
  if ($o.bullet) {
    $tr.ParagraphFormat.Bullet.Visible = -1; $tr.ParagraphFormat.Bullet.Character = 8226
    $tf.Ruler.Levels(1).FirstMargin = 0; $tf.Ruler.Levels(1).LeftMargin = 14
  } else { $tr.ParagraphFormat.Bullet.Visible = 0 }
  for ($i = 0; $i -lt $items.Count; $i++) {
    $it = $items[$i]; $p = $tr.Paragraphs($i + 1)
    $txt = if ($it -is [hashtable]) { $it.t } else { $it }
    if ($it -is [hashtable]) {
      if ($it.size)  { $p.Font.Size = $it.size }
      if ($null -ne $it.bold) { $p.Font.Bold = $(if ($it.bold) { -1 } else { 0 }) }
      if ($it.color) { $p.Font.Color.RGB = (C $it.color) }
      if ($null -ne $it.italic) { $p.Font.Italic = $(if ($it.italic) { -1 } else { 0 }) }
    }
    $k = $txt.IndexOf('|')
    if ($k -gt 0) { $p.Characters(1, $k).Font.Bold = -1; if ($o.labelColor) { $p.Characters(1, $k).Font.Color.RGB = (C $o.labelColor) } }
  }
  return $b
}

function Add-Arrow($s, $x1, $y1, $x2, $y2, $col = $ARROW) {
  $l = $s.Shapes.AddLine($x1, $y1, $x2, $y2)
  $l.Line.ForeColor.RGB = (C $col); $l.Line.Weight = 1.5; $l.Line.EndArrowheadStyle = 2
  return $l
}
function Add-Line($s, $x1, $y1, $x2, $y2, $col = $GRID, $wt = 1) {
  $l = $s.Shapes.AddLine($x1, $y1, $x2, $y2); $l.Line.ForeColor.RGB = (C $col); $l.Line.Weight = [single]$wt; return $l
}

Add-Type -AssemblyName System.Drawing
# Chèn ảnh theo đường dẫn, giữ tỷ lệ, vừa khung (x,y,w,h), căn giữa ngang, sát trên. crop: tỷ lệ cắt phải / dưới.
function Add-Pic($s, [string]$name, [double]$x, [double]$y, [double]$w, [double]$h, [double]$cropR = 0, [double]$cropB = 0, [string]$va = 't') {
  $path = Join-Path $hinh $name
  $img = [System.Drawing.Image]::FromFile($path); $pw = $img.Width; $ph = $img.Height; $img.Dispose()
  $ratio = ($pw * (1 - $cropR)) / ($ph * (1 - $cropB))
  $tw = $w; $th = $w / $ratio
  if ($th -gt $h) { $th = $h; $tw = $h * $ratio }
  $pic = $s.Shapes.AddPicture($path, 0, -1, $x, $y)
  $pic.LockAspectRatio = 0
  $pic.ScaleHeight(1, -1); $pic.ScaleWidth(1, -1)
  if ($cropR -gt 0) { $pic.PictureFormat.CropRight = $pic.Width * $cropR }
  if ($cropB -gt 0) { $pic.PictureFormat.CropBottom = $pic.Height * $cropB }
  $pic.Width = $tw; $pic.Height = $th
  $pic.LockAspectRatio = -1
  $pic.Left = $x + ($w - $tw) / 2
  $top = if ($va -eq 'm') { $y + ($h - $th) / 2 } else { $y }
  try { $pic.Top = [single]$top } catch { throw "Add-Pic $name top=$top tw=$tw th=$th : $_" }
  $pic.Line.Visible = 0
  return $pic
}

function Add-Tbl($s, [double]$x, [double]$y, [double[]]$cols, [double]$rowH, $data, [double]$size = 16, $hiRows = @(), $opt = @{}) {
  $nr = $data.Count; $nc = $cols.Count
  $tw = ($cols | Measure-Object -Sum).Sum
  $sh = $s.Shapes.AddTable($nr, $nc, $x, $y, $tw, $rowH * $nr)
  $t = $sh.Table
  $t.ApplyStyle("{5940675A-B579-460E-94D1-54222C63F5DA}", $false)
  for ($c = 1; $c -le $nc; $c++) { $t.Columns($c).Width = $cols[$c - 1] }
  for ($r = 1; $r -le $nr; $r++) {
    for ($c = 1; $c -le $nc; $c++) {
      $cell = $t.Cell($r, $c)
      $cs = $cell.Shape
      $cs.Fill.Visible = -1; $cs.Fill.Solid()
      $cs.Fill.ForeColor.RGB = (C $(if ($r -eq 1) { $LIGHT } elseif ($hiRows -contains $r) { 'EEF3FA' } else { 'FFFFFF' }))
      $tf = $cs.TextFrame; $tf.MarginLeft = 5; $tf.MarginRight = 5; $tf.MarginTop = 2; $tf.MarginBottom = 2; $tf.VerticalAnchor = 3
      $tr = $tf.TextRange; $tr.Text = [string]$data[$r - 1][$c - 1]
      $tr.Font.Name = $FONT; $tr.Font.Size = $size; $tr.Font.Color.RGB = (C $TEXT)
      $tr.Font.Bold = $(if ($r -eq 1 -or ($opt.boldCol -and $c -eq $opt.boldCol)) { -1 } else { 0 })
      $tr.ParagraphFormat.Alignment = $(if ($opt.center -and ($opt.center -contains $c)) { 2 } else { 1 })
      foreach ($bd in 1, 2, 3, 4) { $cell.Borders($bd).Visible = -1; $cell.Borders($bd).ForeColor.RGB = (C $GRID); $cell.Borders($bd).Weight = 0.75 }
    }
    $t.Rows($r).Height = $rowH
  }
  return $sh
}

function Set-Notes($s, [string]$txt) {
  foreach ($ph in $s.NotesPage.Shapes.Placeholders) { if ($ph.PlaceholderFormat.Type -eq 2) { $ph.TextFrame.TextRange.Text = $txt; return } }
}

# Thẻ số liệu: số lớn + nhãn
function Add-Stat($s, $x, $y, $w, $h, [string]$num, [string]$lab, $numSize = 26, $fill = $LIGHT, $line = $BORDER, $numColor = $NAVY) {
  return Add-Box $s $x $y $w $h @{ shape='round'; fill=$fill; line=$line; anchor='m'; align='c'; text=@(@{t=$num; size=$numSize; bold=$true; color=$numColor}, @{t=$lab; size=16}) }
}

# ---------- mở PowerPoint ----------
$wasRunning = [bool](Get-Process POWERPNT -ErrorAction SilentlyContinue)
$pp = New-Object -ComObject PowerPoint.Application
foreach ($o in @($pp.Presentations)) { if ($o.Name -like "*Slides_CuoiKy*") { $o.Close() } }
Copy-Item $tpl.FullName $out -Force
$p = $pp.Presentations.Open($out, 0, 0, 0)

# Giữ slide bìa (1), khung nội dung (2), slide cảm ơn (cuối); xóa phần còn lại
for ($i = $p.Slides.Count - 1; $i -ge 3; $i--) { $p.Slides($i).Delete() }
$frame = $p.Slides(2)
$keep = 'Shape 0', 'Text 1', 'Shape 2', 'Shape 3', 'Text 4'
for ($i = $frame.Shapes.Count; $i -ge 1; $i--) { if ($keep -notcontains $frame.Shapes($i).Name) { $frame.Shapes($i).Delete() } }


$TOTAL = 25
$script:n = 0
function New-Content([string]$title) {
  $s = $frame.Duplicate().Item(1)
  $s.MoveTo($p.Slides.Count - 1)
  $script:n++
  $s.Shapes('Text 1').TextFrame.TextRange.Text = $title
  $s.Shapes('Text 4').TextFrame.TextRange.Text = "$($script:n) / $TOTAL"
  $lb = $s.Shapes('Text 4').Duplicate().Item(1)
  $lb.Left = 32; $lb.Top = $s.Shapes('Text 4').Top; $lb.Width = 400
  $lb.TextFrame.TextRange.Text = $script:sec; $lb.TextFrame.TextRange.ParagraphFormat.Alignment = 1
  return $s
}
# Ý phân tích dạng gạch đầu dòng (chữ trước "|" in đậm)
function Add-Bul($s, $x, $y, $w, $h, $items, $size = 17) { return Add-Box $s $x $y $w $h @{ bullet=$true; size=$size; space=6; text=$items } }
# Ô kết luận nền xanh lá
function Add-Concl($s, $x, $y, $w, $h, [string]$txt, $size = 16) { return Add-Box $s $x $y $w $h @{ shape='round'; fill=$GFILL; line=$GLINE; anchor='m'; size=$size; color=$GTEXT; margin=8; text=("Kết luận:| " + $txt) } }
# Chú thích hình
function Add-Cap($s, $x, $y, $w, [string]$txt) { return Add-Box $s $x $y $w 20 @{ italic=$true; color=$GRAY; size=12; align='c'; text=$txt } }
# Tiêu đề nhỏ trong slide
function Add-Head($s, $x, $y, $w, [string]$txt) { return Add-Box $s $x $y $w 26 @{ bold=$true; color=$NAVY; size=17; text=$txt } }

# ---------- phần chữ: gạch đầu dòng tóm tắt dữ liệu trên slide ----------
function Add-Txt($s, $items, $x = 520, $y = 106, $w = 408, $h = 370, $size = 16) {
  return Add-Box $s $x $y $w $h @{ bullet=$true; size=$size; space=10; text=$items }
}

# ---------- slide bìa ----------
$t0 = $p.Slides(1)
$t0.Shapes('Text 5').TextFrame.TextRange.Text = "Phân tích dự án HealthCare.gov theo các lĩnh vực kiến thức quản lý dự án"
$t0.Shapes('Text 6').TextFrame.TextRange.Text = "Báo cáo cuối kỳ môn Quản lý dự án hệ thống thông tin. Nguồn chính: báo cáo tình huống HealthCare.gov của Văn phòng Tổng thanh tra Bộ Y tế Mỹ (OIG, 2016)"
$t0.Shapes('Text 4').TextFrame.TextRange.Text = "Hà Nội, 12/2026"
Set-Notes $t0 "Em xin giới thiệu đề tài cuối kỳ: phân tích dự án HealthCare.gov theo mười lĩnh vực kiến thức quản lý dự án. Phần đầu là chuyện gì đã xảy ra và vì sao, phần sau là nếu được quản lý lại từ năm 2011 thì em sẽ làm gì."

$script:sec = "I. Tổng quan dự án"
# ===== 1 =====
$s = New-Content "Tổng quan dự án HealthCare.gov"
$d = @(@("Thành phần", "Chức năng", "Nhà thầu"),
  @("EIDM", "Tài khoản, định danh", "QSSI (2012)"),
  @("FFM", "Lõi sàn: điều kiện, đăng ký, gói", "CGI Federal (2011)"),
  @("Hub", "Kết nối IRS, SSA, các bang", "QSSI (2011)"),
  @("Hạ tầng", "Năng lực tính toán", "Terremark (2012)"))
Add-Tbl $s 32 106 @(108, 220, 140) 34 $d 15 @() @{ boldCol=1 } | Out-Null
Add-Head $s 32 292 468 "Câu hỏi nghiên cứu" | Out-Null
Add-Box $s 32 322 468 110 @{ shape='round'; fill=$LIGHT; line=$BORDER; size=16; space=4; margin=10; anchor='m'; text=@("1. Dự án lệch kế hoạch bao nhiêu?", "2. Lĩnh vực nào gây ra thất bại?", "3. Quản lý lại từ 2011 thì kịp hạn đến đâu?") } | Out-Null
Add-Box $s 520 106 408 372 @{ bullet=$true; size=16; space=6; text=@(
  "Cổng đăng ký bảo hiểm y tế của sàn liên bang Mỹ, xây để thực thi luật ACA (ký 23/3/2010).",
  "Người dân vào một nơi để xem gói, được xác định điều kiện hưởng trợ cấp, rồi mua bảo hiểm.",
  "CMS (Bộ Y tế Mỹ) làm chủ đầu tư; sàn phục vụ 36 bang không tự lập sàn.",
  "Ba khối EIDM, FFM, Hub cùng hạ tầng Terremark; 6 hợp đồng chính ước tính 464 triệu USD, nhà thầu chính CGI Federal và QSSI.",
  "Hạn ra mắt 1/10/2013 (ban đầu 1/7/2013); kỳ đăng ký đầu 1/10/2013–31/3/2014.",
  "Ra mắt sập trong 2 giờ, ngày đầu 6 người chọn được gói; ổn định từ 1/12/2013; đến 31/3/2014 có 4,8 triệu lượt chọn gói qua HealthCare.gov (7,1 triệu trên mọi sàn).") } | Out-Null
Set-Notes $s "HealthCare.gov là cổng đăng ký bảo hiểm y tế của sàn liên bang Mỹ, xây để thực thi luật ACA ký ngày 23/3/2010: người dân vào một nơi để xem gói, được xét trợ cấp và mua bảo hiểm. CMS thuộc Bộ Y tế làm chủ đầu tư, phục vụ 36 bang không tự lập sàn; hệ thống có ba khối EIDM, FFM, Hub do CGI Federal và QSSI xây, sáu hợp đồng chính ước tính 464 triệu USD. Hạn ra mắt 1/10/2013; ngày đó hệ thống sập trong 2 giờ, chỉ 6 người chọn được gói, đến 1/12 mới ổn định; đến 31/3/2014 có 4,8 triệu lượt chọn gói qua HealthCare.gov, 7,1 triệu trên mọi sàn. Từ đó em đặt ba câu hỏi: lệch kế hoạch bao nhiêu, lĩnh vực nào gây ra, và nếu quản lý lại thì kịp hạn đến đâu."

# ===== 2 =====
$s = New-Content "Dòng thời gian và sự cố ra mắt"
Add-Pic $s "oig_hinh2.png" 32 104 600 203 | Out-Null
Add-Cap $s 32 308 600 "Nguồn: OIG (2016), hình 2 – đếm ngược đến ngày ra mắt, 7–10/2013" | Out-Null
$d = @(@("Thời điểm", "Mốc trước và sau giai đoạn trong hình"),
  @("23/3/2010", "ACA được ký"),
  @("30/9/2011", "Ký hợp đồng FFM và Hub"),
  @("Giữa 2012", "Dời hạn từ 1/7 sang 1/10/2013"),
  @("1/12/2013", "Website ổn định trên 90% thời gian"))
Add-Tbl $s 32 334 @(110, 490) 24 $d 14 @() @{ boldCol=1 } | Out-Null
Add-Txt $s @(
  "Hình của OIG cho thấy hai tháng cuối: Account Lite thất bại 30/7, CGI không trình diễn được website 20/8, ATO tạm 27/9, EIDM sập 29/9.",
  "Phạm vi bị cắt ngay trong giai đoạn này: cuộc họp 20–23/8 bỏ bản tiếng Tây Ban Nha.",
  "Ngày 1/10/2013 có 250.000 người truy cập cùng lúc, gấp 5 lần dự kiến; cả ngày chỉ 6 người chọn được gói.",
  "Hai tháng sau website mới ổn định; kỳ 2 (11/2014) không sập.") 652 106 276 370 | Out-Null
Set-Notes $s "Hình này lấy từ báo cáo OIG: hai tháng đếm ngược đến ngày ra mắt. Gần như mỗi tuần đều có một dấu hiệu xấu: Account Lite thất bại, nhà thầu không trình diễn được website, lo ngại về bảo mật, EIDM sập hai ngày trước ra mắt. Vậy mà ngày 29/9 Giám đốc CMS vẫn báo website sẵn sàng; ngày 1/10 hệ thống sập sau 2 giờ, đến 1/12 mới ổn định.
Demo: mở quan-ly-du-an\healthcare_gov.mpp, View > Tracking Gantt."

# ===== 3 =====
$s = New-Content "Dữ liệu dự án"
Add-Txt $s @(
  "Nguồn: báo cáo OIG 2016 (phỏng vấn 86 người), số đăng ký ASPE 11/2013–5/2014; đối chiếu thêm với báo cáo GAO (2014, 2015) và các phiên điều trần Quốc hội 2013.",
  "Gồm 70 mốc, 42 công việc, 6 hợp đồng, 7 kỳ số đăng ký, 16 rủi ro, 50 phát hiện OIG, tham số PERT; chỗ nguồn không có dùng giả định G1–G22.",
  "Access lưu 11 bảng, mỗi dòng ghi trang nguồn; tham số và giả định ở các sheet TS_ trong Excel; MS Project lập lịch.") 32 106 286 372 | Out-Null
Add-Pic $s "chup_access.png" 332 120 596 120 | Out-Null
Add-Cap $s 332 234 596 "(a) Access: vài dòng đầu bảng MocThoiGian (ngày, sự kiện, nguồn – trang OIG)" | Out-Null
Add-Pic $s "chup_excel.png" 332 274 596 140 | Out-Null
Add-Cap $s 332 394 596 "(b) Excel: vài dòng đầu sheet A16_SPIt, SPI(t) = T_ES/AT" | Out-Null
Set-Notes $s "Dữ liệu của dự án lấy từ báo cáo tình huống của OIG, dựa trên phỏng vấn 86 người và khoảng 2,5 triệu tài liệu nội bộ, cùng các báo cáo đăng ký của ASPE. Em đối chiếu thêm với hai báo cáo của GAO năm 2014, 2015 và các phiên điều trần Quốc hội năm 2013; các số liệu này nằm trong bảng SoLieuGAO. Dữ liệu dự án nằm trong 11 bảng Access, mỗi dòng ghi trang nguồn, như bảng mốc thời gian trong hình; tham số mô hình và giả định để riêng ở các sheet TS_ trong Excel. Excel kết nối với Access để tính; ví dụ sheet SPI(t) lấy ngày kế hoạch và ngày thực tế từ bảng công việc. Chỗ OIG không có số thì em đặt giả định G1–G22 và thử độ nhạy.
Demo: mở Access du-lieu\healthcare_gov.accdb, mở bảng MocThoiGian; rồi excel\1-du-an-cua-ho.xlsx, sửa một ngày trong Access và bấm Data > Refresh All."

$script:sec = "II. Phân tích dự án của họ"
# ===== 4 =====
$s = New-Content "Hồ sơ (1): điều lệ dự án và các bên liên quan"
Add-Pic $s "ma_tran_cac_ben.png" 32 104 540 346 | Out-Null
Add-Cap $s 32 454 540 "Ma trận quyền lực – quan tâm của 16 bên liên quan; màu là mức tham gia hiện tại" | Out-Null
Add-Box $s 590 106 338 370 @{ bullet=$true; size=16; space=10; text=@(
  "Ma trận xếp 16 bên theo quyền lực và mức quan tâm; 10 bên rơi vào ô quản lý chặt.",
  "Bốn khoảng cách tham gia lớn: bang kháng cự, Quốc hội kháng cự, nhà bảo hiểm thiếu môi trường thử, không đơn vị nội bộ nào dẫn dắt.",
  "Dựng lại điều lệ thì ô chủ dự án để trống: hỏi ai dẫn dự án, nhân viên CMS kể ra bốn bộ phận.",
  "CEO dự án được khuyến nghị từ cuối 2011, đến 8/2014 mới thuê.") } | Out-Null
Set-Notes $s "Khi dựng lại điều lệ dự án từ OIG, ô quan trọng nhất là chủ dự án lại để trống. Hỏi ai dẫn dự án, nhân viên CMS kể ra bốn bộ phận khác nhau; CEO dự án được khuyến nghị từ cuối 2011 nhưng đến 8/2014 mới thuê. Trong khi đó 10 trên 16 bên liên quan có quyền lớn và quan tâm cao, với yêu cầu trái nhau, mà không ai đứng ra cân. So mức tham gia hiện tại với mức cần có thì thấy bốn khoảng cách: các bang và Quốc hội đang kháng cự, nhà bảo hiểm thiếu môi trường kiểm thử, còn các đơn vị nội bộ chỉ hỗ trợ chứ không ai dẫn dắt. Vì vậy lĩnh vực Các bên liên quan cũng không đạt."

# ===== 5 =====
$s = New-Content "Hồ sơ (2): cấu trúc phân rã công việc (WBS)"
Add-Pic $s "wbs.png" 32 100 600 376 | Out-Null
Add-Txt $s @(
  "WBS có 8 nhóm, 34 gói việc, dựng từ các mốc trong OIG; nhóm 7 và 8 là việc phát sinh sau ra mắt.",
  "Gói 3.1 (chốt yêu cầu) trễ khoảng 181 ngày: bản mô tả công việc FFM chỉ có yêu cầu chung và không ai ký duyệt.",
  "Bản tiếng Tây Ban Nha và SHOP chỉ bị hoãn vào 8–9/2013, sát ngày ra mắt.") 646 106 282 370 15 | Out-Null
Set-Notes $s "WBS được dựng từ các mốc trong OIG: 8 nhóm, 34 gói việc. Gói yếu nhất là chốt yêu cầu: bản mô tả công việc của FFM chỉ có yêu cầu chung và không ai ký duyệt yêu cầu nghiệp vụ, nên chốt muộn khoảng 6 tháng. Bản tiếng Tây Ban Nha và SHOP chỉ bị hoãn vào 8–9/2013, lúc đó cắt phạm vi không còn giúp được tiến độ."

# ===== 6 =====
$s = New-Content "Hồ sơ (3): sổ rủi ro và ma trận truyền thông"
Add-Pic $s "pim_rui_ro.png" 32 104 606 312 | Out-Null
Add-Box $s 32 420 606 34 @{ italic=$true; color=$GRAY; size=12; align='c'; text="Ma trận xác suất – tác động của 16 rủi ro; điểm P, I chấm tại thời điểm dấu hiệu đầu tiên xuất hiện" } | Out-Null
Add-Txt $s @(
  "Ma trận có 16 rủi ro, 9 nằm ở vùng đỏ; ba rủi ro điểm 25 là yêu cầu chậm chốt, không có chủ dự án, thiếu thời gian kiểm thử.",
  "Cả 16 rủi ro đều đã xảy ra, 14 rủi ro có dấu hiệu trước ngày ra mắt.",
  "Ma trận truyền thông dựng lại cho thấy 18 cảnh báo (7/2011–7/2013) có đến lãnh đạo, nhưng mỗi bên chỉ nhận một phần và không ai tổng hợp.") 656 106 272 370 16 | Out-Null
Set-Notes $s "Sổ đăng ký có 16 rủi ro; điểm P, I chấm tại thời điểm dấu hiệu đầu tiên của từng rủi ro xuất hiện: 9 rủi ro mức cao, và cả 16 đều đã xảy ra. 14 rủi ro có dấu hiệu trước ngày ra mắt: 18 cảnh báo đã gửi lên lãnh đạo, nhưng TurningPoint chỉ báo tới nhân viên kỹ thuật, McKinsey chỉ báo tới lãnh đạo cấp cao, không ai ghép lại. Ma trận truyền thông em đề xuất được thiết kế theo đúng các luồng bị đứt này."

# ===== 7 =====
$s = New-Content "Tiến độ: ra mắt đúng ngày, mốc thực chất trễ"
$d = @(@("Mốc", "Trễ (ngày)"),
  @("Ra mắt (so với 1/7/2013)", "92"),
  @("Website ổn định", "61"),
  @("Bản tiếng Tây Ban Nha", "62"),
  @("Website SHOP", "410"),
  @("Account Lite", "29"),
  @("Chốt yêu cầu (G1)", "181"),
  @("Xong FFM (G2)", "92"),
  @("ATO đầy đủ (G4)", "166"))
Add-Tbl $s 32 106 @(330, 138) 36 $d 16 @(5) @{ center=@(2) } | Out-Null
Add-Pic $s "spi_t_moc.png" 520 104 408 150 | Out-Null
Add-Txt $s @(
  "Ra mắt đúng ngày đã dời, mốc khác đều trễ (SHOP 410 ngày); SPI(t) kiểm thử đầu cuối chỉ 0,63.",
  "Kế hoạch gốc (GAO): thiết kế xong 6/2012, sẵn sàng vận hành 3/2013; đến 4/2013 dời thành 3/2013 và 9/2013.",
  "Kiểm thử đầu cuối thực tế chỉ khoảng 2 tuần, không xong trước ra mắt; CMS cắt phạm vi, dùng ATO tạm để giữ ngày.") 520 262 408 214 | Out-Null
Set-Notes $s "Nếu chỉ nhìn ngày ra mắt thì dự án đúng hạn. Nhưng bảng độ trễ cho thấy các mốc làm hệ thống dùng được thì trễ từ 2 đến 13,5 tháng, và biểu đồ SPI(t) của kiểm thử đầu cuối chỉ 0,63. Theo GAO, kế hoạch gốc là thiết kế xong 6/2012 và sẵn sàng vận hành 3/2013; đến 4/2013 hai mốc này dời thành 3/2013 và 9/2013 (GAO-14-694, tr. 24); kiểm thử đầu cuối thực tế chỉ khoảng 2 tuần và không hoàn tất trước ra mắt (điều trần 24/10/2013; GAO-15-238, tr. 30). Giả định G1–G3 của báo cáo muộn hơn kế hoạch gốc của GAO, nên độ trễ tính ra là ước lượng thận trọng, thực tế có thể còn lớn hơn. CMS giữ ngày bằng cách cắt phạm vi và bỏ kiểm thử, và suốt 2013 không có buổi họp chính thức nào bàn chuyện lùi hạn.
Demo: excel\1-du-an-cua-ho.xlsx, sheet A7_DoTreMoc và A16_SPIt."

# ===== 8 =====
$s = New-Content "Monte Carlo kế hoạch gốc: gần như không thể kịp hạn"
Add-Pic $s "mc_goc_phan_bo.png" 32 104 468 200 | Out-Null
Add-Pic $s "mc_do_nhay_tornado.png" 32 310 468 150 | Out-Null
Add-Txt $s @(
  "Biểu đồ trên: 20.000 lần mô phỏng với thời lượng đã hiệu chỉnh theo thực tế; không lần nào kịp 1/10/2013, P50 là 6/4/2014, P80 là 20/5/2014.",
  "CPM tất định cho 14/1/2014, sớm hơn P50 gần 3 tháng, vì năm nhánh cùng dồn vào kiểm thử đầu cuối.",
  "Biểu đồ dưới: kiểm thử G ảnh hưởng mạnh nhất (ρ = 0,71); trước G không nhánh nào trội, rút nhánh này thì nhánh khác thành găng.") | Out-Null
Set-Notes $s "Em mô phỏng giai đoạn xây dựng 20.000 lần với thời lượng ước lượng ba điểm đã hiệu chỉnh theo thực tế và ba sự kiện rủi ro R03, R04, R07 lấy từ sổ rủi ro. Vì thời lượng đã hiệu chỉnh theo thực tế, kết quả này không phải dự báo độc lập: nó cho thấy với những thời lượng mà các cảnh báo đã nêu, kế hoạch gốc không có chỗ để kịp hạn. Không lần nào kịp 1/10/2013, P50 là 6/4/2014, gần với ngày FFM có giấy phép đầy đủ trên thực tế. Biểu đồ độ nhạy cho thấy kiểm thử đầu cuối quyết định nhiều nhất, còn các nhánh trước đó cùng gần găng nên rút một nhánh thì nhánh khác thay chỗ.
Demo: excel\1-du-an-cua-ho.xlsx, sheet A18_MonteCarloGoc."

# ===== 9 =====
$s = New-Content "Chi phí và mua sắm: 6 hợp đồng tăng 77,6%"
Add-Pic $s "chi_phi_hop_dong.png" 32 104 468 330 | Out-Null
Add-Cap $s 32 376 468 "Giá trị 6 hợp đồng chính: ban đầu và đầu 2014 (triệu USD)" | Out-Null
Add-Txt $s @(
  "Tổng 6 hợp đồng tăng từ 464 lên 824 triệu USD; CPI hàm ý là 464/824 = 0,56.",
  "FFM tăng từ 58 lên 207, Hub từ 69 lên 180: hai hợp đồng này chỉ chiếm 27% ngân sách ban đầu nhưng 72% khoản tăng.",
  "Không có chiến lược mua sắm; FFM là hợp đồng chi phí cộng phí, chỉ 1/4 đề xuất đạt yêu cầu; MarkLogic bị chỉ định dù CGI cảnh báo.",
  "OIG không đề cập khoản dự phòng nào trong ngân sách 464 triệu USD.") | Out-Null
Set-Notes $s "Sáu hợp đồng chính tăng 77,6%, tức CPI hàm ý 0,56, nhưng không đều: FFM và Hub chỉ chiếm 27% ngân sách ban đầu mà gánh 72% khoản tăng. Mua sắm góp phần vào khoản vượt: không có chiến lược; FFM là hợp đồng chi phí cộng phí, CMS trả cả giờ sửa lỗi, và trong 4 đề xuất chỉ đề xuất của CGI đạt yêu cầu nên không có phương án thay thế; nền tảng bị chỉ định dù nhà thầu cảnh báo, và có người không thẩm quyền thêm việc vào hợp đồng, vượt 28 triệu USD; tuy vậy nguồn không cho phép tách mức đóng góp của từng nguyên nhân. OIG cũng không nhắc tới khoản dự phòng nào trong ngân sách.
Demo: excel\1-du-an-cua-ho.xlsx, sheet A8_ChiPhi."

# ===== 10 =====
$s = New-Content "EVM tại ngày ra mắt 1/10/2013"
Add-Pic $s "evm_duong_s.png" 32 104 468 262 | Out-Null
Add-Stat $s 32 376 228 64 "CPI 0,48" "vượt chi" 22 | Out-Null
Add-Stat $s 272 376 228 64 "SPI 0,67" "chậm tiến độ" 22 | Out-Null
Add-Txt $s @(
  "Đường S là giá trị kế hoạch của 464 triệu USD chi trong 30 tháng; tại 1/10/2013 PV là 415,7.",
  "Với giả định EV 278,4 và AC 576,8 triệu USD, CPI là 0,48 và SPI là 0,67: chi nhiều mà phần giao được ít.",
  "Thử 18 tổ hợp giả định, CPI vẫn trong khoảng 0,35–0,66, nên kết luận không phụ thuộc giả định.") | Out-Null
Set-Notes $s "OIG không công bố chi tiêu theo tháng, nên em giả định đường chi theo hình chữ S và ước lượng giá trị đạt được tại ngày ra mắt. Kết quả là CPI 0,48, SPI 0,67: tiền chi nhiều, phần giao được ít, theo giả định G6, G7 về EV và AC. Thử 18 tổ hợp giả định, kết luận vẫn giữ nguyên.
Demo: excel\1-du-an-cua-ho.xlsx, sheet A19_EVM (đổi EV, AC để thử độ nhạy)."

# ===== 11 =====
$s = New-Content "Nguyên nhân sự cố: biểu đồ xương cá"
Add-Pic $s "xuong_ca_ngang.png" 32 100 640 370 | Out-Null
Add-Txt $s @(
  "50 phát hiện của OIG chia 6 nhóm; nhiều nhất là kỹ thuật, kiểm thử (12).",
  "Lãnh đạo, chính sách và nhà thầu mỗi nhóm 9; truyền thông 7, nguồn lực 4.",
  "Lỗi kỹ thuật xảy ra năm 2013, còn các nhóm khác có từ 2010–2012.") 690 106 238 370 | Out-Null
Set-Notes $s "Em mã hóa 50 phát hiện của OIG thành sáu nhóm nguyên nhân; số trong ngoặc là trang OIG. Kỹ thuật và kiểm thử nhiều nhất, nhưng đó là nguyên nhân gần, xảy ra trong năm 2013. Các vấn đề về lãnh đạo, chính sách và mua sắm có từ 2010–2012 và chính chúng tạo điều kiện cho lỗi kỹ thuật.
Demo: excel\1-du-an-cua-ho.xlsx, sheet A23b_XuongCaNgang."

# ===== 12 =====
$s = New-Content "Pareto và chuỗi 5 lần hỏi tại sao"
Add-Pic $s "pareto_nguyen_nhan.png" 32 104 468 250 | Out-Null
$why = "Không kiểm thử đầu cuối", "Thành phần đến muộn", "Yêu cầu chốt 6/2013", "Không ai ký duyệt", "Không có chủ dự án"
for ($i = 0; $i -lt 5; $i++) {
  $x = 32 + $i * 96; $last = ($i -eq 4)
  Add-Box $s $x 372 86 96 @{ shape='round'; fill=$(if ($last) { $NAVY } else { $LIGHT }); line=$(if ($last) { $null } else { $BORDER }); anchor='m'; align='c'; size=14; bold=$last; color=$(if ($last) { 'FFFFFF' } else { $TEXT }); margin=3; text=$why[$i] } | Out-Null
  if ($i -lt 4) { Add-Arrow $s ($x + 87) 420 ($x + 95) 420 | Out-Null }
}
Add-Txt $s @(
  "Chất lượng có nhiều phát hiện nhất (11/50): Account Lite 105 lỗi, hơn 100 truy vấn mỗi thao tác.",
  "Thiết kế cho 50–60 nghìn người, ngày ra mắt ~250 nghìn; kiểm thử tải chỉ đạt 1.100 người, môi trường thử ~10%.",
  "9/2013 FFM mới xong 65%, Hub 75%; kiểm định độc lập thấy 45 lỗi nghiêm trọng nhất, 324 lỗi nghiêm trọng.",
  "Gộp 6/10 lĩnh vực mới đủ 80%; hỏi tại sao 5 lần thì dừng ở chỗ không có chủ dự án.") | Out-Null
Set-Notes $s "Xếp theo lĩnh vực kiến thức, Chất lượng có nhiều phát hiện nhất, 11 trên 50, rồi đến Tích hợp và Truyền thông. Các chỉ số chất lượng cho thấy rõ: Account Lite có 105 lỗi khi kiểm tra, mỗi thao tác trên FFM truy cập cơ sở dữ liệu hơn 100 lần thay vì 1–2 lần, và kiểm thử đầu cuối không hoàn tất trước ra mắt. Hệ thống được thiết kế cho 50–60 nghìn người dùng cùng lúc, nhưng ngày ra mắt có khoảng 250 nghìn người; kiểm thử tải chỉ đạt 1.100 người trên môi trường thử chỉ bằng khoảng 10% môi trường thật (điều trần 13/11/2013). Đến 9/2013 FFM mới xong 65%, Hub 75% (GAO-14-694, tr. 26); kiểm định độc lập ghi nhận 45 lỗi nghiêm trọng nhất và 324 lỗi nghiêm trọng (GAO-15-238, tr. 15). Tuy vậy phải gộp 6 trên 10 lĩnh vực mới đủ 80%, nên nguyên nhân dàn trải. Hỏi tại sao năm lần: không kiểm thử đầu cuối vì thành phần đến muộn, vì yêu cầu chốt đến 6/2013, vì không ai có quyền ký duyệt yêu cầu, vì không có chủ dự án. Chuỗi này trùng với kết luận chính của OIG.
Demo: excel\1-du-an-cua-ho.xlsx, sheet A24_Pareto."

# ===== 13 =====
$s = New-Content "Nguồn lực và truyền thông: thêm người muộn"
Add-Pic $s "kenh_truyen_thong.png" 32 104 468 200 | Out-Null
$d = @(@("Kịch bản (Solver)", "Kết quả"),
  @("Thêm 60 người 7/2013, lý tưởng", "Trễ 15 ngày"),
  @("Thêm 60 người, hiệu ứng Brooks", "Trễ 58 ngày"),
  @("Brooks + gối đầu", "Trễ 45 ngày"),
  @("Nén từ đầu + hạ tầng sớm", "Kịp: 24/8/2013"))
Add-Tbl $s 32 314 @(318, 150) 30 $d 15 @(5) @{ center=@(2) } | Out-Null
Add-Pic $s "oig_hinh1.png" 520 104 408 136 | Out-Null
Add-Cap $s 520 242 408 "Nguồn: OIG (2016), hình 1 – nhân sự CMS cho sàn liên bang, 7–8/2013" | Out-Null
Add-Txt $s @(
  "Hình của OIG: đội CMS tăng từ 51 lên 111 người trong 7–8/2013; số kênh trao đổi vì thế tăng 4,8 lần (1.275 → 6.105).",
  "Bảng Solver: thêm người lúc đó vẫn trễ 15 ngày nếu người mới làm việc ngay, 58 ngày nếu tính hiệu ứng Brooks.",
  "Lần thêm người muộn nhất còn kịp hạn là khoảng 22/2/2013; trong khi đó 30/45 vị trí quản lý ở CCIIO từng bị trống.") 520 268 408 208 | Out-Null
Set-Notes $s "Hình của OIG cho thấy hai tháng trước ra mắt, CMS điều thêm 39 người từ OIS và 21 người nơi khác, đội tăng từ 51 lên 111. Số người tăng 117% nhưng số kênh trao đổi tăng gần 5 lần, đúng điều Brooks cảnh báo; những người giỏi kỹ thuật nhất như CTO, CIO lại không được huy động. Bảng Solver cho thấy kể cả coi người mới làm việc ngay vẫn trễ 15 ngày, tính đường cong học tập thì trễ 58 ngày. Gốc của chuyện thêm người muộn là không có kế hoạch nhân sự: trong 2011–2015, 30 trên 45 vị trí giám đốc và phó giám đốc ở CCIIO từng bị trống, có vị trí qua tay 7 người.
Demo: excel\1-du-an-cua-ho.xlsx, sheet A26_KenhTruyenThong, rồi A25_NenTienDo: Data > Solver > Solve."

# ===== 14 =====
$s = New-Content "Quyết định ra mắt: cây quyết định EMV"
Add-Pic $s "cay_quyet_dinh.png" 32 104 468 330 | Out-Null
Add-Cap $s 32 410 468 "Triệu USD; xác suất sập khi ra mắt đầy đủ 0,8 (giả định)" | Out-Null
Add-Txt $s @(
  "Cây so ba lựa chọn tháng 8–9/2013: ra mắt đầy đủ, mở dần theo nhóm người dùng, hoặc lùi 2 tháng.",
  "Với khả năng sập 0,8, EMV lần lượt là −221, −69 và −180 triệu USD; mở dần là tốt nhất.",
  "Ra mắt đầy đủ chỉ tốt hơn khi khả năng sập dưới khoảng 7%, trong khi kiểm thử tải 4,5 ngày trước đó không đạt.",
  "Ngày 1/10 là cam kết công khai nên câu hỏi ra mắt hay lùi không được đặt ra chính thức.") | Out-Null
Set-Notes $s "Tháng 8–9/2013 CMS có ba lựa chọn: ra mắt đầy đủ, mở dần theo nhóm người dùng, hoặc lùi 2 tháng vì luật chỉ cần bảo hiểm có hiệu lực từ 1/1/2014. Với khả năng sập cao như kết quả kiểm thử tải cho thấy, ra mắt đầy đủ có giá trị kỳ vọng kém nhất. Nhưng ngày 1/10 là cam kết công khai, nên câu hỏi này chưa bao giờ được đặt ra chính thức.
Demo: excel\1-du-an-cua-ho.xlsx, sheet A27_CayQuyetDinh (đổi K để thử độ nhạy)."

# ===== 15 =====
$s = New-Content "Kết quả cho người dùng: sự cố dồn vào 2 tháng đầu"
Add-Pic $s "dang_ky_theo_thoi_gian.png" 32 104 468 226 | Out-Null
Add-Pic $s "oig_hinh3.png" 32 340 468 91 | Out-Null
Add-Cap $s 32 434 468 "Nguồn: OIG (2016), hình 3 – % thời gian website hoạt động, 11/2013" | Out-Null
Add-Pic $s "oig_hinh5.png" 520 104 408 157 | Out-Null
Add-Cap $s 520 262 408 "Nguồn: OIG (2016), hình 5 – so sánh kỳ đăng ký 1 và 2" | Out-Null
Add-Txt $s @(
  "Website chạy 42% thời gian đầu 11/2013, lên trên 90% cuối tháng 11; sau đó tốc độ chọn gói trên sàn liên bang tăng 17,1 lần.",
  "Kỳ 1 đạt mục tiêu đăng ký với 5,4 triệu người; kỳ 2 ngày đầu có khoảng 60.000 đơn thành công, so với 6 ở kỳ 1.",
  "Nhưng tiêu chí hài lòng các bên kỳ 1 không đạt: bang, nhà bảo hiểm phàn nàn, Quốc hội 10 phiên điều trần.") 520 288 408 188 | Out-Null
Set-Notes $s "Biểu đồ số người chọn gói cho thấy sự cố dồn vào hai tháng đầu. Hình 3 của OIG: đầu tháng 11/2013 website chỉ chạy 42% thời gian, cuối tháng 11 lên trên 90%; sau khi sửa xong, tốc độ chọn gói trên sàn liên bang tăng 17 lần. Hình 5 so hai kỳ đăng ký: ngày đầu kỳ 2 có khoảng 60.000 đơn thành công thay vì 6. Theo OIG, kỳ 1 đạt mục tiêu đăng ký, nên dự án thành công về kết quả. Nhưng xét sự hài lòng của các bên và nhà tài trợ thì kỳ 1 không đạt: các bang và nhà bảo hiểm phàn nàn, Quốc hội tổ chức 10 phiên điều trần trước cuối 11/2013, Nhà Trắng phải tự đặt mốc ra mắt lại. Phạm vi, thời gian và chi phí cũng không đạt.
Demo: excel\1-du-an-cua-ho.xlsx, sheet A29_DangKy."

# ===== 16 =====
$s = New-Content "Đối chiếu với nghiên cứu: Anthopoulos và OIG"
$d = @(@("Nhóm (bài báo)", "Bằng chứng OIG"),
  @("Chính trị – kế hoạch", "Hạn công khai, không bàn lùi"),
  @("Kế hoạch phi thực tế", "Chính sách chốt 6/2013"),
  @("Thiết kế – thực tế", "Tải gấp 5 lần dự kiến"),
  @("Quản lý dự án kém", "Không chủ nghiệp vụ"))
Add-Tbl $s 32 106 @(200, 268) 40 $d 16 @() @{ boldCol=1 } | Out-Null
Add-Pic $s "tai_lieu_tham_chieu.png" 32 318 468 150 | Out-Null
Add-Txt $s @(
  "Bảng đối chiếu bốn nhóm nguyên nhân Anthopoulos và cộng sự rút từ báo chí với bằng chứng trong OIG; cả bốn đều khớp.",
  "Điểm chung lớn nhất: hạn chót chính trị lấn át kế hoạch kỹ thuật.",
  "Hình dưới: 79 tài liệu bài báo dẫn, năm trung vị khoảng 2008, nên các nguyên nhân này đã được mô tả trước 2013.") | Out-Null
Set-Notes $s "Bài báo trục của Anthopoulos và cộng sự phân loại nguyên nhân thất bại từ nguồn báo chí; em đối chiếu với OIG và thấy hai nguồn khớp nhau ở điểm chính: hạn chót chính trị lấn át kế hoạch kỹ thuật. Tài liệu tham chiếu của bài báo cho thấy các nguyên nhân này đã được mô tả trước 2013. Trong các bài trích dẫn, Mergel nói về vai trò người chốt yêu cầu trong phát triển linh hoạt, Flyvbjerg về mức dự phòng, là căn cứ cho phần phương án.
Demo: excel\3-tai-lieu.xlsx, sheet C7_BieuDoTaiLieu."

# ===== 17 =====
$s = New-Content "Tổng hợp theo 10 lĩnh vực kiến thức"
$d = @(@("#", "Lĩnh vực", "Điểm", "Vai trò"),
  @("1", "Chất lượng", "0,91", "Nơi lỗi lộ ra"),
  @("2", "Tích hợp", "0,75", "Nguyên nhân gốc"),
  @("3", "Phạm vi", "0,63", "Nguyên nhân gốc"),
  @("4", "Mua sắm", "0,51", "Không đạt"),
  @("5", "Truyền thông", "0,29", "Không đạt"),
  @("6", "Nguồn lực", "0,16", "Không đạt"),
  @("7", "Rủi ro", "0,15", "Không đạt"),
  @("8", "Tiến độ", "0,14", "Hậu quả"),
  @("9", "Chi phí", "0,12", "Hậu quả"),
  @("10", "Các bên liên quan", "0,06", "Không đạt"))
Add-Tbl $s 32 104 @(44, 184, 70, 170) 33 $d 16 @(2, 3, 4) @{ center=@(1, 3) } | Out-Null
Add-Txt $s @(
  "Bảng xếp 10 lĩnh vực theo điểm gộp từ số phát hiện OIG, điểm rủi ro và tác động lên khả năng kịp hạn.",
  "Cả 10 lĩnh vực đều không đạt; ba lĩnh vực đầu vẫn là Chất lượng, Tích hợp, Phạm vi khi xếp theo Borda (Tích hợp và Chất lượng đồng hạng) hoặc bỏ một chỉ số; từ hạng 4 trở xuống thứ tự thay đổi.",
  "Tiến độ và Chi phí xếp thấp vì đó là nơi thất bại lộ ra, không phải nguyên nhân; phương án vì vậy bắt đầu từ Tích hợp và Phạm vi.") | Out-Null
Set-Notes $s "Gộp các phân tích lại, cả mười lĩnh vực đều không đạt; Các bên liên quan điểm thấp nhất nhưng vẫn không đạt vì bốn khoảng cách tham gia đều có hậu quả ghi trong OIG. Điểm của mỗi lĩnh vực lấy trung bình ba nguồn: số phát hiện OIG, điểm rủi ro và mức ảnh hưởng tới khả năng kịp hạn; xếp theo Borda hay bỏ lần lượt từng chỉ số thì ba lĩnh vực đầu vẫn là Chất lượng, Tích hợp, Phạm vi, trong đó theo Borda Tích hợp và Chất lượng đồng hạng; từ hạng 4 trở xuống thứ tự thay đổi. Kết luận của phần phân tích: Tiến độ và Chi phí là hậu quả, gốc ở Tích hợp và Phạm vi, nên phương án bắt đầu từ đó.
Demo: excel\1-du-an-cua-ho.xlsx, sheet A33_TongHopLinhVuc."

$script:sec = "III. Phương án của mình"
# ===== 18 =====
$s = New-Content "Phương án (1): cơ cấu điều hành và RACI"
Add-Box $s 112 104 308 38 @{ shape='round'; fill=$NAVY; anchor='m'; align='c'; bold=$true; color='FFFFFF'; size=16; text="Ban chỉ đạo: quyết định Cổng 3" } | Out-Null
Add-Box $s 112 160 308 38 @{ shape='round'; fill=$NAVY; anchor='m'; align='c'; bold=$true; color='FFFFFF'; size=16; text="Chủ dự án, từ 30/9/2011" } | Out-Null
Add-Line $s 266 142 266 160 $ARROW 1.5 | Out-Null
Add-Line $s 266 198 266 208 $ARROW 1.5 | Out-Null
Add-Line $s 97 208 435 208 $ARROW 1.5 | Out-Null
$sub = @("PMO", "Đơn vị tích hợp", "CCB")
for ($i = 0; $i -lt 3; $i++) {
  $x = 32 + $i * 168
  Add-Line $s ($x + 65) 208 ($x + 65) 216 $ARROW 1.5 | Out-Null
  Add-Box $s $x 216 132 40 @{ shape='round'; fill=$LIGHT; line=$BORDER; anchor='m'; align='c'; size=16; margin=4; text=$sub[$i] } | Out-Null
}
$d = @(@("Quyết định", "Chịu trách nhiệm cuối (A)"),
  @("Chốt phạm vi đợt 1", "Chủ dự án"),
  @("Kiểm thử đầu cuối", "Đơn vị tích hợp"),
  @("Ra mắt hay dừng", "Ban chỉ đạo"))
Add-Tbl $s 32 276 @(220, 248) 36 $d 16 @() @{ boldCol=1 } | Out-Null
Add-Pic $s "oig_hinh4.png" 520 104 408 202 | Out-Null
Add-Cap $s 520 308 408 "Nguồn: OIG (2016), hình 4 – trung tâm điều phối OECC, lập 9/2014" | Out-Null
Add-Txt $s @(
  "Cơ cấu đề xuất từ 30/9/2011: một chủ dự án, đơn vị tích hợp ký cùng FFM và Hub; mỗi quyết định có đúng một người chịu trách nhiệm.",
  "Hình của OIG: sau sự cố CMS mới lập OECC làm đầu mối điều phối chung, đúng vai trò mà phương án đặt từ đầu.") 520 334 408 142 | Out-Null
Set-Notes $s "Em đặt mình vào vị trí chủ dự án ngày 30/9/2011, cùng hạn và cùng ngân sách. Việc đầu tiên là lấp chỗ trống lớn nhất: có một chủ dự án được công bố, một đơn vị tích hợp ký cùng ngày với FFM và Hub, và CCB họp đều; RACI bảo đảm mỗi quyết định có đúng một người chịu trách nhiệm. Hình bên phải lấy từ OIG: đến 9/2014 CMS mới lập Trung tâm điều phối OECC để gom mọi luồng thông tin về một chỗ, tức là chính họ đã đi đến cách làm này sau sự cố. Trong mô hình, bỏ chủ dự án thì khả năng kịp hạn giảm từ 73,4% xuống 29,2%.
Demo: excel\2-phuong-an-cua-minh.xlsx, sheet B2_DieuHanh và B3_RACI."

# ===== 19 =====
$s = New-Content "Phương án (2): phạm vi hai đợt và ràng buộc bên ngoài"
Add-Box $s 32 104 468 34 @{ shape='round'; fill=$NAVY; anchor='m'; bold=$true; color='FFFFFF'; size=16; margin=10; text="Đợt 1 (1/10/2013): qua Cổng 3, mở dần" } | Out-Null
Add-Box $s 32 142 468 118 @{ shape='round'; fill=$LIGHT; line=$BORDER; size=16; bullet=$true; space=3; margin=10; text=@("Tạo tài khoản, xác minh danh tính", "Xét điều kiện, đăng ký cá nhân", "Xem, chọn gói; gửi giao dịch cho nhà bảo hiểm", "Hub nối IRS, SSA, Medicaid bang") } | Out-Null
Add-Box $s 32 272 468 34 @{ shape='round'; fill=$NAVY; anchor='m'; bold=$true; color='FFFFFF'; size=16; margin=10; text="Đợt 2 (sau ra mắt): cổng chất lượng riêng" } | Out-Null
Add-Box $s 32 310 468 92 @{ shape='round'; fill=$LIGHT; line=$BORDER; size=16; bullet=$true; space=3; margin=10; text=@("SHOP; bản tiếng Tây Ban Nha", "Xem gói không cần tài khoản", "Quản lý tài chính tự động") } | Out-Null
Add-Txt $s @(
  "Đợt 1 chỉ gồm phần lõi để người dân đăng ký được; đợt 2 gồm đúng những phần CMS đã phải hoãn trên thực tế.",
  "Phạm vi được chốt tại Cổng 1 (9/2012), khi còn 12 tháng xây dựng, thay vì cắt trong 6 tuần cuối.",
  "Ràng buộc ngoài quyền CMS (phán quyết 6/2012, hạn kế hoạch sàn bang 12/2012, quy định 2/2013) được ghi vào điều lệ.",
  "Trong mô hình, bỏ biện pháp hai đợt này (C4) thì khả năng kịp hạn chỉ còn 9,1%.") | Out-Null
Set-Notes $s "Thực tế CMS cũng đã cắt phạm vi, nhưng cắt vào 8–9/2013 thì không còn tiết kiệm được thời gian. Em chốt phạm vi hai đợt ngay tại Cổng 1 tháng 9/2012, khi còn 12 tháng xây dựng; đợt 2 là đúng những phần CMS đã phải hoãn. Ở kỳ 2, CMS làm đúng cách này, cắt khoảng một nửa chức năng bổ sung, và hệ thống không sập.
Demo: excel\2-phuong-an-cua-minh.xlsx, sheet B4_PhamVi2Dot."

# ===== 20 =====
$s = New-Content "Phương án (3): sáu biện pháp và Monte Carlo"
$d = @(@("Mã", "Biện pháp", "Nếu bỏ"),
  @("C1", "Chủ dự án, khóa yêu cầu", "29,2%"),
  @("C2", "Đơn vị tích hợp từ đầu", "53,7%"),
  @("C3", "Kiểm thử liên tục", "25,7%"),
  @("C4", "Ra mắt hai đợt", "9,1%"),
  @("C5", "Thử nghiệm nền tảng", "58,6%"),
  @("C6", "Hạ tầng sớm 4 tháng", "37,1%"),
  @("C1–C6", "Cả sáu biện pháp", "73,4%"))
Add-Tbl $s 32 106 @(76, 272, 120) 30 $d 16 @(5, 8) @{ boldCol=1; center=@(3) } | Out-Null
Add-Pic $s "monte_carlo_tien_do.png" 520 104 408 366 0.5 0 | Out-Null
Add-Txt $s @(
  "Kết hợp sáu biện pháp, khả năng sẵn sàng trước 1/10/2013 tăng từ dưới 0,01% lên 73,4%; P50 là 31/8/2013.",
  "Cột Nếu bỏ: bỏ C4 giảm mạnh nhất, còn 9,1%; áp riêng từng biện pháp vào kế hoạch gốc thì vẫn dưới 1%.") 32 356 468 120 | Out-Null
Set-Notes $s "Sáu biện pháp lấy từ bài học của OIG được đưa vào cùng mô hình Monte Carlo. Kết hợp cả sáu thì khả năng kịp hạn lên 73,4%; cột bên phải cho thấy bỏ biện pháp nào thì mất bao nhiêu, mạnh nhất là ra mắt hai đợt. Áp riêng từng biện pháp vào kế hoạch gốc thì vẫn dưới 1%, vì đường găng chỉ chuyển sang nhánh khác.
Demo: excel\2-phuong-an-cua-minh.xlsx, sheet B5_XLRisk_DonGian: đặt 1.000 lần lặp trên ribbon XLRisk, bấm Simulate, xem Mean của Kịp hạn gốc (≈ 0) và Kịp hạn đề xuất (≈ 0,73)."

# ===== 21 =====
$s = New-Content "Phương án (4): lịch MS Project và ngân sách dự phòng"
Add-Pic $s "msp_ke_hoach_de_xuat.png" 32 104 468 224 | Out-Null
$d = @(@("Ngân sách (triệu USD)", "Giá trị"), @("Đường cơ sở", "464,0"), @("Dự phòng rủi ro", "42,7"), @("Dự phòng quản lý (5%)", "23,2"), @("Đề xuất", "529,9"))
Add-Tbl $s 32 334 @(330, 138) 28 $d 15 @(5) @{ center=@(2) } | Out-Null
Add-Txt $s @(
  "Lịch đề xuất xong 20/7/2013; đường găng (màu đỏ) đi qua chọn nền tảng, Hub, Cổng 2, kiểm thử và bảo mật.",
  "73 ngày từ 20/7 đến 1/10/2013 là đệm tiến độ, đưa ngày ra mắt lên mức P73.",
  "Dự phòng rủi ro tính từ khoảng cách CPM đến P80; tổng ngân sách 529,9 triệu USD, so với 824 triệu thực tế.") | Out-Null
Set-Notes $s "Lịch đề xuất trong MS Project kết thúc 20/7/2013, đường găng là chọn nền tảng, Hub, Cổng 2, kiểm thử và bảo mật. 73 ngày còn lại đến 1/10 được giữ làm đệm, đưa ngày ra mắt lên mức P73. Ngân sách 529,9 triệu USD gồm dự phòng rủi ro tính từ mô phỏng và 5% dự phòng quản lý; vì vượt chi CNTT thường rất lớn, đây là mức tối thiểu.
Demo: mở quan-ly-du-an\ke_hoach_de_xuat.mpp, Format > Critical Tasks; rồi excel\2-phuong-an-cua-minh.xlsx, sheet B16_DuPhong."

# ===== 22 =====
$s = New-Content "Phương án (5): ngưỡng cảnh báo và chỉ số dẫn trước"
$lv = @(@("≥ 0,95", "Xanh: bình thường", 'E2EFDA', 'A9D08E', '375623'), @("0,90–0,95", "Vàng: chủ dự án xử lý", 'FFF2CC', 'E6C35C', '7F6000'), @("< 0,90", "Đỏ: báo Ban chỉ đạo", 'FBE5E8', 'E8A0AA', $RED))
for ($i = 0; $i -lt 3; $i++) { Add-Box $s 32 (104 + $i * 40) 468 34 @{ shape='round'; fill=$lv[$i][2]; line=$lv[$i][3]; anchor='m'; size=16; color=$lv[$i][4]; margin=10; text=("{0}|   {1}" -f $lv[$i][0], $lv[$i][1]) } | Out-Null }
Add-Box $s 32 228 468 50 @{ shape='round'; fill=$NAVY; anchor='m'; align='c'; color='FFFFFF'; size=17; bold=$true; text="19/2/2013: mốc khóa yêu cầu báo đỏ (G1)" } | Out-Null
$d = @(@("Chỉ số dẫn trước", "Ngưỡng đỏ"),
  @("Hạng mục đợt 1 có yêu cầu sẵn sàng", "Thấp hơn KH 2 kỳ"),
  @("Mức dùng đệm tiến độ", "Quá nửa trước Cổng 2"),
  @("Lỗi nghiêm trọng đang mở", "Tăng 3 tuần liền"),
  @("Tải kiểm thử / tải mục tiêu", "Dưới 100% sau Cổng 2"))
Add-Tbl $s 32 288 @(280, 188) 34 $d 14 @() @{} | Out-Null
Add-Txt $s @(
  "PMO theo dõi SPI(t) và CPI từng mốc với ba mức: từ 0,95 trở lên là xanh, 0,90–0,95 chủ dự án xử lý, dưới 0,90 báo Ban chỉ đạo trong tuần.",
  "Áp lên số liệu thật, với G1 = 31/12/2012, mốc khóa yêu cầu báo đỏ từ 19/2/2013, 223 ngày trước ra mắt; G1 lệch 3 tháng thì từ 9/11/2012 đến 30/5/2013.",
  "Bảng dưới là bốn chỉ số dẫn trước, đo được trước khi sự cố xảy ra, bổ sung cho SPI(t) vốn chỉ phản ánh việc đã trễ.") | Out-Null
Set-Notes $s "OIG ghi nhận lãnh đạo nhiều lần được báo dự án chậm, nhưng không có ngưỡng chính thức nào buộc phải làm gì. Em đặt ba mức cho SPI(t) và CPI; áp lên số liệu thật, mốc khóa yêu cầu lẽ ra đã báo đỏ từ 19/2/2013, sớm 223 ngày, đủ để giảm phạm vi hoặc lùi hạn. Con số này dựa trên giả định G1, ngày khóa yêu cầu theo kế hoạch là 31/12/2012; nếu G1 sớm hay muộn 3 tháng thì ngày báo đỏ là 9/11/2012 hoặc 30/5/2013, tức 325 hoặc 123 ngày trước ra mắt, và trong cả ba trường hợp báo động vẫn đến trước khi yêu cầu thực sự được chốt. Mốc xong FFM báo đỏ 9/9/2013. Bảng điều khiển thêm các chỉ số dẫn trước như tỷ lệ yêu cầu đã sẵn sàng hay số lỗi nghiêm trọng đang mở.
Demo: excel\2-phuong-an-cua-minh.xlsx, sheet B17_NguongEVM, rồi B21_DashboardDeXuat (đổi ngày trạng thái sang 21/2/2013)."

# ===== 23 =====
$s = New-Content "Phương án (6): ba cổng quyết định và ứng phó rủi ro"
$g = @(@("Cổng 1 · cuối 9/2012", "Phạm vi đợt 1 đã duyệt"),
       @("Cổng 2 · 30/5/2013", "Đủ thành phần, đạt tải EIDM"),
       @("Cổng 3 · 3/9/2013", "Sập > 7%: mở dần hoặc lùi"))
for ($i = 0; $i -lt 3; $i++) {
  Add-Box $s (32 + $i * 304) 104 288 66 @{ shape='round'; fill=$LIGHT; line=$BORDER; anchor='m'; align='c'; margin=6; text=@(@{t=$g[$i][0]; bold=$true; color=$NAVY; size=16}, @{t=$g[$i][1]; size=16}) } | Out-Null
  if ($i -lt 2) { Add-Arrow $s (32 + $i * 304 + 289) 137 (32 + $i * 304 + 303) 137 | Out-Null }
}
$d = @(@("Rủi ro (điểm)", "Ứng phó", "Kích hoạt khi", "Phụ trách"),
  @("R01 Yêu cầu chậm chốt (25)", "Khóa qua CCB (C1)", "Yêu cầu chưa sẵn sàng 2 kỳ", "Chủ dự án"),
  @("R02 Không chủ dự án (25)", "Bổ nhiệm 30/9/2011", "Quyết định treo quá 2 tuần", "Ban chỉ đạo"),
  @("R06 Thiếu kiểm thử (25)", "Kiểm thử liên tục (C3)", "Trễ Cổng 2 quá 2 tuần", "Tích hợp"),
  @("R05 Không tích hợp (20)", "Thuê từ đầu (C2)", "–", "Chủ dự án"),
  @("R07 Thiếu năng lực tải (20)", "Hạ tầng sớm (C6)", "Tải dưới mục tiêu", "OIS"))
Add-Tbl $s 32 180 @(270, 220, 266, 140) 32 $d 15 @() @{ boldCol=1 } | Out-Null
Add-Txt $s @(
  "Ba cổng có tiêu chí đo được, không qua thì không sang giai đoạn sau; ở Cổng 3, khả năng sập trên khoảng 7% thì mở dần hoặc lùi hạn (EMV −69 thay vì −221).",
  "Bảng là kế hoạch ứng phó năm rủi ro điểm cao nhất, mỗi rủi ro có chỉ số kích hoạt đo trước và người phụ trách.") 32 384 896 96 | Out-Null
Set-Notes $s "Kiểm thử là chỗ hỏng rõ nhất, nên em đặt ba cổng với tiêu chí đo được: chốt phạm vi, đủ thành phần, và quyết định ra mắt. Quy tắc ở Cổng 3 được viết sẵn: nếu khả năng sập ước lượng từ kiểm thử tải vượt khoảng 7% thì mở dần hoặc lùi hạn. Năm rủi ro điểm cao nhất có chỉ số kích hoạt và người phụ trách, ví dụ yêu cầu chưa sẵn sàng hai kỳ liên tiếp thì chuyển hạng mục sang đợt 2.
Demo: excel\2-phuong-an-cua-minh.xlsx, sheet B18_CongGoNoGo, B19_RuiRoTop5, rồi B20_QuyetDinhCong3: Goal Seek G27 = 0 bằng cách đổi B14 (p* ≈ 0,066)."

# ===== 24 =====
$s = New-Content "So sánh cách CMS quản lý và phương án đề xuất"
$d = @(@("Lĩnh vực", "CMS đã làm", "Phương án đề xuất"),
  @("Tích hợp", "Không chủ dự án, tích hợp từ 10/2013", "Chủ dự án, tích hợp từ 30/9/2011"),
  @("Phạm vi", "Yêu cầu chốt 6/2013, cắt phút cuối", "Hai đợt, khóa đợt 1 từ 9/2012"),
  @("Tiến độ", "Không đệm; kịp hạn < 0,01%", "Đệm 73 ngày; kịp hạn 73,4%"),
  @("Chi phí", "464, OIG không nêu dự phòng; thực tế 824", "529,9 có dự phòng; ngưỡng CPI"),
  @("Chất lượng", "Bỏ kiểm thử đầu cuối; ATO tạm", "Kiểm thử liên tục; 3 cổng"),
  @("Nguồn lực", "Thêm 60 người cuối 7/2013", "Chuyên gia sớm; hạn 22/2/2013"),
  @("Truyền thông", "66 kênh, cảnh báo phân mảnh", "22 kênh; chỉ số dẫn trước"),
  @("Rủi ro", "Ra mắt đầy đủ, EMV −221", "Quy tắc Cổng 3, EMV −69"),
  @("Mua sắm", "Không chiến lược; chỉ định nền tảng", "Thử nghiệm; hạ tầng 6/2012"),
  @("Các bên", "Nhà bảo hiểm thiếu môi trường thử", "Môi trường thử từ Cổng 2"))
Add-Tbl $s 32 104 @(140, 378, 378) 27 $d 15 @() @{ boldCol=1 } | Out-Null
Add-Box $s 32 408 896 70 @{ bullet=$true; size=16; space=4; text=@(
  "Khác biệt lớn nhất: kịp hạn từ dưới 0,01% lên 73,4%, báo đỏ từ 19/2/2013 (G1); con số phụ thuộc giả định, thứ tự thì không.",
  "Khả thi:| sau sự cố CMS đã tự làm: QSSI tích hợp 24/10/2013, dừng phát triển 7/10/2014, App 2.0 chạy thử, OECC, CEO 8/2014.") } | Out-Null
Set-Notes $s "Bảng đặt cách CMS đã làm cạnh phương án đề xuất cho từng lĩnh vực, mỗi dòng gắn với một con số đã phân tích. Em không khẳng định con số 73,4%, vì nó phụ thuộc giả định về hiệu quả biện pháp; điều chắc chắn hơn là thứ tự giữa hai kế hoạch. Về tính khả thi, phần lớn biện pháp không phải ý tưởng mới: sau sự cố CMS đã tự làm, như thuê QSSI làm đơn vị tích hợp ngày 24/10/2013, đặt ngày dừng phát triển 7/10/2014 cho kỳ 2, cho App 2.0 chạy thử với một nhóm người dùng, lập OECC và thuê CEO 8/2014; điểm khác là phương án làm những việc đó từ 2011. Phương án lập khi đã biết kết quả và chưa tính chi phí biện pháp; chúng đáng làm nếu tổng nhỏ hơn khoảng 294 triệu USD.
Demo: excel\2-phuong-an-cua-minh.xlsx, sheet B22_SoSanh và sheet Kiem tra."

$script:sec = "Kết luận"
# ===== 25 =====
$s = New-Content "Kết luận và hạn chế"
$ans = @(
  "Ra mắt đúng ngày chỉ là hình thức: các mốc thực chất trễ 2–13,5 tháng, hợp đồng tăng 77,6%. Kỳ 1 đạt mục tiêu đăng ký nhờ 6 tháng để sửa, nhưng các bên không hài lòng.",
  "Cả 10 lĩnh vực không đạt; gốc ở Tích hợp và Phạm vi: không có chủ dự án, không ai chốt yêu cầu. Chất lượng là nơi lỗi lộ ra, Tiến độ và Chi phí là hậu quả.",
  "Chủ dự án và đơn vị tích hợp từ đầu, phạm vi hai đợt, đệm 73 ngày, ba cổng: khả năng kịp hạn từ gần 0 lên khoảng 73%.")
for ($i = 0; $i -lt 3; $i++) {
  $y = 104 + $i * 84
  Add-Box $s 32 $y 110 74 @{ shape='round'; fill=$NAVY; anchor='m'; align='c'; bold=$true; color='FFFFFF'; size=16; text="Câu hỏi $($i+1)" } | Out-Null
  Add-Box $s 152 $y 776 74 @{ shape='round'; fill=$LIGHT; line=$BORDER; anchor='m'; size=16; margin=10; text=$ans[$i] } | Out-Null
}
Add-Box $s 32 360 896 46 @{ shape='round'; fill=$GFILL; line=$GLINE; anchor='m'; size=17; color=$GTEXT; margin=8; text="Bài học:| đo tiến độ bằng mốc thực chất; chỉ định người chịu trách nhiệm tích hợp ngay từ đầu" } | Out-Null
Add-Bul $s 32 412 896 72 @(
  "Hạn chế:| thời lượng và hiệu quả biện pháp là giả định (G1–G22), lập khi đã biết kết quả; mã hóa 50 phát hiện do một người; Beta-PERT đuôi mỏng; chỉ 6/60 hợp đồng có số liệu",
  "Hướng phát triển:| thử phân phối đuôi dày; áp dụng khung phân tích cho một dự án công ở Việt Nam") 16 | Out-Null
Set-Notes $s "Tóm lại: dự án lệch kế hoạch lớn dù ra mắt đúng ngày đã dời; gốc của thất bại nằm ở Tích hợp và Phạm vi chứ không ở mã nguồn; và nếu có chủ dự án, đơn vị tích hợp, phạm vi hai đợt và các cổng quyết định từ đầu thì khả năng kịp hạn tăng từ gần 0 lên khoảng 73%. Bài học chính là đo tiến độ bằng mốc thực chất và có người chịu trách nhiệm tích hợp. Về hạn chế: thời lượng và hiệu quả các biện pháp là giả định do thiếu tài liệu nội bộ, em đã ghi rõ và thử độ nhạy, và kế hoạch lập khi đã biết kết quả; việc mã hóa 50 phát hiện do một người làm; phân phối Beta-PERT có đuôi mỏng; và chỉ 6 trên 60 hợp đồng có số liệu giá trị. Hướng tiếp theo là thử phân phối đuôi dày và áp dụng khung phân tích cho một dự án công ở Việt Nam."


# ---------- slide cảm ơn ----------
$frame.Delete()

# ---------- chú thích ký hiệu ở đáy từng slide ----------
$LEG = @{
  1 = "ACA: Luật Chăm sóc sức khỏe hợp túi tiền · CMS: Trung tâm Medicare và Medicaid · EIDM: tài khoản, định danh · FFM: sàn liên bang · Hub: trung chuyển dữ liệu · IRS, SSA: cơ quan thuế, an sinh xã hội"
  2 = "ACA: Đạo luật Chăm sóc sức khỏe hợp túi tiền · FFM: sàn liên bang · ATO: giấy phép vận hành · EIDM: tài khoản, xác minh danh tính · CuidadoDeSalud.gov: bản tiếng Tây Ban Nha · Account Lite: bản tạo tài khoản sớm"
  3 = "OIG: Văn phòng Tổng thanh tra Bộ Y tế · ASPE: Văn phòng kế hoạch và đánh giá (Bộ Y tế) · GAO: Cơ quan Kiểm toán Chính phủ Mỹ · PERT: ước lượng ba điểm · G1–G22: giả định của báo cáo · SPI(t) = T_ES/AT"
  4 = "CMS: Trung tâm Medicare và Medicaid · CEO: giám đốc điều hành dự án"
  5 = "WBS: cấu trúc phân rã công việc · FFM: sàn liên bang · SHOP: sàn cho doanh nghiệp nhỏ"
  6 = "Điểm rủi ro S = P × I (thang 1–5), từ 15 trở lên là cao"
  7 = "SPI(t) = T_ES/AT, < 1 là chậm (0,63 → cần 1,6 lần thời gian) · ATO: giấy phép vận hành · SHOP: sàn cho doanh nghiệp nhỏ · GAO: Cơ quan Kiểm toán Chính phủ Mỹ"
  8 = "P50, P80: 50%, 80% khả năng xong trước ngày này · CPM: phương pháp đường găng · ρ: tương quan hạng Spearman · G: kiểm thử đầu cuối · R03, R04, R07: sự kiện rủi ro theo mã sổ rủi ro"
  9 = "FFM: sàn liên bang · CGI: nhà thầu FFM · MarkLogic: nền tảng cơ sở dữ liệu · CPI hàm ý = giá trị ban đầu / giá trị cập nhật, < 1 là vượt chi"
  10 = "CPI = EV/AC, SPI = EV/PV, < 1 là xấu · PV, EV, AC: giá trị kế hoạch, giá trị đạt được, chi thực tế"
  11 = "ATO: giấy phép vận hành · CCB: hội đồng kiểm soát thay đổi · IDIQ: hợp đồng khung · SOW: mô tả công việc · TDL: thư chỉ đạo kỹ thuật · OCIIO: tiền thân của CCIIO · COO: giám đốc vận hành · CTO, CIO: lãnh đạo công nghệ"
  12 = "Lũy kế: tỷ lệ phát hiện cộng dồn · Ngưỡng 80%: mức của quy tắc Pareto 80/20 · FFM: sàn liên bang · Hub: trung chuyển dữ liệu"
  13 = "OIS: văn phòng hệ thống thông tin của CMS · CCIIO: trung tâm phụ trách sàn của CMS · Số kênh = n(n − 1)/2, n là số đầu mối · Brooks: thêm người vào dự án trễ làm trễ thêm · gối đầu: làm song song việc vốn tuần tự"
  14 = "p: xác suất của nhánh · EMV = Σ xác suất × kết quả, chọn phương án EMV lớn nhất"
  15 = "OIG: Văn phòng Tổng thanh tra Bộ Y tế · FFM: sàn liên bang · SBM: sàn do bang vận hành"
  16 = "OIG: Văn phòng Tổng thanh tra Bộ Y tế · Crossref: cơ sở dữ liệu thông tin bài báo, nguồn của hình dưới"
  17 = "Điểm: trung bình 3 chỉ số đã chuẩn hóa về 0–1"
  18 = "OECC: trung tâm điều phối kỳ đăng ký · XOC: trung tâm vận hành kỹ thuật · PMO: văn phòng quản lý dự án · CCB: hội đồng kiểm soát thay đổi · RACI: ma trận phân trách nhiệm, A là người chịu trách nhiệm cuối cùng"
  19 = "SHOP: sàn cho doanh nghiệp nhỏ · Hub: trung chuyển dữ liệu · IRS, SSA: cơ quan thuế, an sinh xã hội · C4: biện pháp ra mắt hai đợt"
  20 = "C1–C6: sáu biện pháp đề xuất · Nếu bỏ: khả năng kịp hạn khi bỏ riêng biện pháp đó · P50: 50% khả năng xong trước ngày này · EF(H): thời điểm sẵn sàng ra mắt"
  21 = "CPM: phương pháp đường găng · P73, P80: 73%, 80% khả năng xong trước ngày này"
  22 = "SPI(t) = T_ES/AT, < 1 là chậm · G1: ngày khóa yêu cầu theo kế hoạch (giả định) · CPI = EV/AC, < 1 là vượt chi · PMO: văn phòng quản lý dự án · KH: kế hoạch"
  23 = "EIDM: tài khoản, xác minh danh tính · EMV: giá trị tiền tệ kỳ vọng · CCB: hội đồng kiểm soát thay đổi · OIS: văn phòng hệ thống thông tin · R01–R07: mã trong sổ rủi ro, số trong ngoặc là điểm S = P × I · C1–C6: biện pháp đề xuất"
  24 = "EMV: giá trị tiền tệ kỳ vọng · CPI = EV/AC, < 1 là vượt chi · ATO: giấy phép vận hành · G1: giả định ngày khóa yêu cầu 31/12/2012 · OECC: trung tâm điều phối · App 2.0: đơn đăng ký rút gọn"
  25 = "G1–G22: giả định của báo cáo, đã kiểm tra độ nhạy"
}
$frameNames = 'Shape 0', 'Text 1', 'Shape 2', 'Shape 3', 'Text 4'
$script:legLog = @()
for ($si = 2; $si -le $p.Slides.Count - 1; $si++) {
  $k = $si - 1
  if (-not $LEG.ContainsKey($k)) { continue }
  $s = $p.Slides($si)
  $lg = $s.Shapes.AddTextbox(1, 32, 480, 896, 20)
  $lg.Name = 'ChuThich'
  $tf = $lg.TextFrame; $tf.WordWrap = -1; $tf.MarginLeft = 0; $tf.MarginRight = 0; $tf.MarginTop = 0; $tf.MarginBottom = 0
  $tr = $tf.TextRange; $tr.Text = "Chú thích: " + $LEG[$k]
  $tr.Font.Name = $FONT; $tr.Font.Size = 12; $tr.Font.Italic = 0; $tr.Font.Color.RGB = (C '404040')
  $tr.Characters(1, 10).Font.Bold = -1
  $tf.AutoSize = 1
  $legTop = 510 - $lg.Height
  $lg.Top = [single]$legTop
  $limit = $legTop - 3
  $others = @(); foreach ($sh in $s.Shapes) { if ($frameNames -notcontains $sh.Name -and $sh.Name -ne 'ChuThich' -and $sh.Name -notlike 'Text 4*' -and $sh.Top -lt 500) { $others += $sh } }
  # nhãn phần ở chân trang là bản sao của 'Text 4' (Top = 516) nên đã bị loại vì Top >= 500
  # 1) chữ nhỏ (chú thích hình, dòng ghi chú) chạm vùng chú thích: đẩy lên
  $moved = @()
  foreach ($sh in $others) {
    if ($sh.Type -ne 13 -and -not $sh.HasTable -and $sh.Height -le 50 -and ($sh.Top + $sh.Height) -gt $limit) {
      $sh.Top = [single]($limit - $sh.Height); $moved += $sh; $script:legLog += "s$k move '$($sh.Name)'"
    }
  }
  # 2) hình chạm: thu nhỏ giữ tỷ lệ
  foreach ($sh in $others) {
    if ($sh.Type -eq 13) {
      $lim = $limit
      foreach ($m in $moved) { if ($m.Top -gt $sh.Top -and ($m.Left -lt $sh.Left + $sh.Width) -and ($m.Left + $m.Width -gt $sh.Left)) { $lim = [Math]::Min($lim, $m.Top - 2) } }
      if ($sh.Top + $sh.Height -gt $lim) {
        $cx = $sh.Left + $sh.Width / 2
        $sh.LockAspectRatio = -1; $sh.Height = [single]($lim - $sh.Top); $sh.Left = [single]($cx - $sh.Width / 2)
        $script:legLog += "s$k shrink pic h=$([int]$sh.Height)"
      }
    }
  }
  # 3) khối lớn (ô chữ, bảng) chạm: ô chữ thu chiều cao, bảng chỉ ghi lại để kiểm tra
  foreach ($sh in $others) {
    if ($sh.Type -eq 13 -or $moved -contains $sh -or $sh.Type -eq 9) { continue }
    if ($sh.Top + $sh.Height -gt $limit) {
      if ($sh.HasTable) { $script:legLog += "s$k TABLE overlap bottom=$([int]($sh.Top + $sh.Height)) limit=$([int]$limit)" }
      elseif ($sh.Top -lt $limit - 24) { $sh.Height = [single]($limit - $sh.Top); $script:legLog += "s$k shrink box '$($sh.Name)'" }
      else { $sh.Top = [single]($limit - $sh.Height); $script:legLog += "s$k move box '$($sh.Name)'" }
    }
  }
}
$script:legLog | ForEach-Object { "LEG: $_" }

$last = $p.Slides($p.Slides.Count)
$last.Shapes('Text 4').TextFrame.TextRange.Text = "Hà Nội, 12/2026"
Set-Notes $last "Em xin cảm ơn cô và các bạn. Mời cô và các bạn đặt câu hỏi."

# ---------- ký hiệu T_ES: viết ES dạng chỉ số dưới ----------
foreach ($sl in $p.Slides) {
  foreach ($sh in $sl.Shapes) {
    if (-not $sh.HasTextFrame) { continue }
    $tr = $sh.TextFrame.TextRange
    $k = $tr.Text.IndexOf('T_ES')
    while ($k -ge 0) {
      $tr.Characters($k + 2, 1).Delete() | Out-Null
      $tr.Characters($k + 2, 2).Font.Subscript = -1
      $k = $tr.Text.IndexOf('T_ES')
    }
  }
}

$p.Save()
$p.SaveAs($pdf, 32)
if ($PngDir) {
  New-Item -ItemType Directory -Force $PngDir | Out-Null
  Get-ChildItem $PngDir -Filter "s*.png" | Remove-Item -Force
  for ($i = 1; $i -le $p.Slides.Count; $i++) { $p.Slides($i).Export((Join-Path $PngDir ("s{0:D2}.png" -f $i)), "PNG", 1600, 900) }
}
$p.Close()
if (-not $wasRunning -and $pp.Presentations.Count -eq 0) { $pp.Quit() }
[System.Runtime.InteropServices.Marshal]::ReleaseComObject($pp) | Out-Null
"OK: $out"
"PDF: $pdf"