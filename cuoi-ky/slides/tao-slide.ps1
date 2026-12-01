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
    if ($k -gt 0) { $p.Characters(1, $k).Font.Bold = -1 }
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

# ---------- slide bìa ----------
$t0 = $p.Slides(1)
$t0.Shapes('Text 5').TextFrame.TextRange.Text = "Phân tích dự án HealthCare.gov theo các lĩnh vực kiến thức quản lý dự án"
$t0.Shapes('Text 6').TextFrame.TextRange.Text = "Báo cáo cuối kỳ môn Quản lý dự án hệ thống thông tin. Nguồn chính: báo cáo tình huống HealthCare.gov của Văn phòng Tổng Thanh tra Bộ Y tế Mỹ (OIG, 2016)"
$t0.Shapes('Text 4').TextFrame.TextRange.Text = "Hà Nội, 12/2026"
Set-Notes $t0 "Em xin giới thiệu đề tài cuối kỳ: phân tích dự án HealthCare.gov theo mười lĩnh vực kiến thức quản lý dự án, sau đó đề xuất cách quản lý lại dự án từ năm 2011. Phần đầu là phân tích cách họ đã làm, phần sau là phương án của em."


$script:sec = "I. Tổng quan dự án"

# ===== I.1 Tổng quan dự án =====
$s = New-Content "Tổng quan dự án HealthCare.gov"
Add-Bul $s 32 106 430 300 @(
  "Mục tiêu:| thực thi ACA (23/3/2010), mỗi bang có sàn bảo hiểm trước 1/1/2014",
  "Đầu mối duy nhất:| xem gói, xác định điều kiện, mua bảo hiểm",
  "Chủ quản:| HHS; CMS phụ trách từ 1/2011",
  "Quy mô:| 60 hợp đồng; 36 bang dùng sàn liên bang (năm 2010 dự kiến 8)",
  "Hạn:| ra mắt 1/10/2013 (ban đầu 1/7/2013); kỳ đăng ký 1 đến 31/3/2014") 17 | Out-Null
Add-Concl $s 32 414 430 88 "OIG: rủi ro thất bại cao do kỹ thuật phức tạp, hạn cố định, bất định về phạm vi và kinh phí" 15 | Out-Null
$d = @(@("Thành phần", "Chức năng", "Nhà thầu"),
  @("EIDM", "Tài khoản, xác minh danh tính", "QSSI (2012)"),
  @("FFM", "Lõi sàn: điều kiện, đăng ký, gói, thanh toán", "CGI Federal (2011)"),
  @("Data Services Hub", "Kết nối IRS, SSA, Medicaid bang", "QSSI (2011)"),
  @("Hạ tầng", "Năng lực tính toán", "Terremark (11/2012)"))
Add-Tbl $s 484 104 @(112, 196, 136) 46 $d 15 @() @{ boldCol=1 } | Out-Null
Add-Stat $s 484 372 140 100 "464" "triệu USD, 6 hợp đồng" 24 | Out-Null
Add-Stat $s 636 372 140 100 "1/10/2013" "hạn ra mắt" 22 | Out-Null
Add-Stat $s 788 372 140 100 "36 bang" "dùng sàn liên bang" 22 | Out-Null
Set-Notes $s "HealthCare.gov là website của sàn bảo hiểm y tế liên bang Mỹ, xây để thực thi luật ACA ký ngày 23/3/2010; đây là đầu mối duy nhất để người dân xem gói, được xác định điều kiện hưởng trợ cấp và mua bảo hiểm. Hệ thống có ba khối chính EIDM, FFM và Data Services Hub do CGI Federal và QSSI xây, Terremark lo hạ tầng. Sáu hợp đồng chính ước tính 464 triệu USD, hạn ra mắt 1/10/2013, và 36 bang dùng sàn liên bang thay vì khoảng 8 như dự kiến năm 2010."

# ===== I.2 Dòng thời gian =====
$s = New-Content "Dòng thời gian và sự cố ra mắt"
Add-Pic $s "msp_tracking_gantt.png" 32 100 480 372 | Out-Null
Add-Cap $s 32 478 480 "Lịch thực tế 42 công việc trong MS Project (Gantt theo dõi)" | Out-Null
$d = @(@("Thời điểm", "Sự kiện"),
  @("23/3/2010", "ACA được ký"),
  @("30/9/2011", "Ký hợp đồng FFM và Hub"),
  @("Giữa 2012", "Dời hạn 1/7 sang 1/10/2013"),
  @("30/7/2013", "Account Lite thất bại"),
  @("27/9/2013", "ATO tạm 6 tháng cho FFM"),
  @("1/10/2013", "Sập sau 2 giờ, 6 người chọn gói"),
  @("1/12/2013", "Ổn định trên 90% thời gian"),
  @("15/11/2014", "Kỳ 2 bắt đầu, không sập"))
Add-Tbl $s 530 104 @(112, 286) 38 $d 16 @(7) @{ boldCol=1 } | Out-Null
Add-Box $s 530 456 398 46 @{ size=16; text="250.000 người dùng đồng thời,| gấp 5 lần dự kiến" } | Out-Null
Set-Notes $s "Dòng thời gian tóm tắt 70 mốc thu thập từ OIG. Hợp đồng FFM và Hub ký ngày 30/9/2011; giữa 2012 hạn ra mắt dời từ 1/7 sang 1/10/2013. Account Lite thất bại cuối 7/2013 là dấu hiệu sớm; ngày ra mắt có 250.000 người dùng đồng thời, hệ thống gián đoạn trong 2 giờ, chỉ 6 người chọn được gói. Website ổn định từ 1/12/2013, và kỳ 2 không sập.
Demo: mở quan-ly-du-an\healthcare_gov.mpp, View > Tracking Gantt (thanh trên: thực tế, thanh dưới: đường cơ sở)."

# ===== I.3 Câu hỏi, dữ liệu, giả định =====
$s = New-Content "Câu hỏi nghiên cứu, dữ liệu và giả định"
$qs = @("Câu hỏi 1:| dự án lệch kế hoạch bao nhiêu?", "Câu hỏi 2:| lĩnh vực nào góp nhiều nhất vào thất bại?", "Câu hỏi 3:| quản lý lại từ 2011 thì kịp hạn bao nhiêu?")
for ($i = 0; $i -lt 3; $i++) { Add-Box $s (32 + $i * 304) 104 288 62 @{ shape='round'; fill=$LIGHT; line=$BORDER; anchor='m'; size=16; margin=8; text=$qs[$i] } | Out-Null }
$heads = "Nguồn: OIG 2016, ASPE", "Access: 18 bảng, cột nguồn", "Excel: Solver, XLRisk", "MS Project: 2 lịch"
for ($i = 0; $i -lt 4; $i++) {
  $x = 32 + $i * 232
  Add-Box $s $x 180 200 40 @{ shape='round'; fill=$NAVY; anchor='m'; align='c'; bold=$true; color='FFFFFF'; size=15; margin=4; text=$heads[$i] } | Out-Null
  if ($i -lt 3) { Add-Arrow $s ($x + 203) 200 ($x + 229) 200 | Out-Null }
}
$d = @(@("Giả định", "Nội dung (nguồn không có số)", "Kiểm tra độ nhạy"),
  @("G1–G7", "Ngày kế hoạch các mốc; PV đường S; EV 60%, AC 70%", "EV 50–70%, AC 60–80%"),
  @("G9–G11", "Thời lượng PERT, xác suất rủi ro, hiệu quả C1–C6", "±10%; ×0,5 / ×1,5; 75%, 50%"),
  @("G13–G18", "Cây quyết định (K, p sập 0,8); nén tối đa 25%", "K = 0 / 300; lý tưởng / Brooks"),
  @("G21–G22", "Dự phòng quản lý 5%; ngưỡng 0,95 / 0,90", "Thông lệ"))
Add-Tbl $s 32 236 @(100, 500, 296) 38 $d 16 @() @{ boldCol=1 } | Out-Null
Add-Concl $s 32 440 896 60 "số nguồn và số giả định tách riêng; kết luận chính giữ nguyên khi đổi giả định" | Out-Null
Set-Notes $s "Em đặt ba câu hỏi: dự án lệch kế hoạch bao nhiêu, lĩnh vực kiến thức nào góp nhiều nhất vào thất bại, và nếu quản lý lại từ 2011 thì khả năng kịp hạn tăng bao nhiêu. Số liệu lấy từ OIG và ASPE, lưu trong Access, mỗi dòng ghi trang nguồn; Excel kết nối Access để tính, MS Project giữ lịch thực tế và lịch đề xuất. Chỗ nguồn không có số thì đặt giả định G1–G22 và kiểm tra độ nhạy.
Demo: mở Access du-lieu\healthcare_gov.accdb, rồi excel\1-du-an-cua-ho.xlsx (sheet A14_GiaDinh); sửa một ngày trong Access và bấm Data > Refresh All."

$script:sec = "II. Phân tích dự án của họ"

# ===== 3. Điều lệ + các bên =====
$s = New-Content "Hồ sơ (1): điều lệ dự án và các bên liên quan"
$d = @(@("Mục", "Nội dung dựng lại từ OIG"),
  @("Căn cứ", "ACA 23/3/2010; sàn trước 1/1/2014"),
  @("Chủ dự án", "Không có; CEO thuê 8/2014"),
  @("Phạm vi", "EIDM, FFM, Hub, SHOP, tiếng Tây Ban Nha"),
  @("Mốc", "Ra mắt 1/7/2013, dời sang 1/10/2013"),
  @("Ngân sách", "6 hợp đồng: 464 triệu USD"),
  @("Thành công", "Không có tiêu chí đo được"))
Add-Tbl $s 32 104 @(120, 330) 36 $d 16 @(3, 7) @{ boldCol=1 } | Out-Null
Add-Bul $s 32 372 450 130 @(
  "Hai ô trống:| chủ dự án, giám đốc dự án",
  "Hạn 1/10/2013| bị hiểu là hạn luật định (luật: 1/1/2014)") | Out-Null
Add-Pic $s "ma_tran_cac_ben.png" 500 104 428 274 | Out-Null
Add-Cap $s 500 380 428 "Ma trận quyền lực – quan tâm của 16 bên" | Out-Null
Add-Concl $s 500 410 428 90 "10/16 bên cần quản lý chặt, lợi ích trái nhau; không bên nội bộ nào dẫn dắt" | Out-Null
Set-Notes $s "CMS không công bố điều lệ dự án nên em dựng lại từ OIG. Hai ô quan trọng nhất là chủ dự án và giám đốc dự án đều trống: CEO dự án được khuyến nghị từ cuối 2011 nhưng đến 8/2014 mới thuê. Ma trận cho thấy 10 trên 16 bên cần quản lý chặt, gồm cả Nhà Trắng muốn đúng hạn và nhà bảo hiểm muốn được kiểm thử."


# ===== 4. WBS và độ trễ =====
$s = New-Content "Hồ sơ (2): cấu trúc phân rã công việc (WBS)"
Add-Pic $s "wbs.png" 32 100 896 270 | Out-Null
Add-Bul $s 32 384 470 118 @(
  "Gói 3.1 chốt yêu cầu| trễ 181 ngày: yếu nhất",
  "Cắt phạm vi muộn:| tiếng Tây Ban Nha 20–23/8, SHOP 26/9/2013") | Out-Null
Add-Stat $s 520 384 128 100 "8" "nhóm cấp 1" 26 | Out-Null
Add-Stat $s 660 384 128 100 "34" "gói việc" 26 | Out-Null
Add-Stat $s 800 384 128 100 "42" "việc trong MSP" 26 | Out-Null
Set-Notes $s "WBS được dựng theo các mốc trong OIG: 8 nhóm, 34 gói việc; nhóm 7 và 8 là việc phát sinh sau ra mắt, giữ lại để so kế hoạch với thực tế. Gói yếu nhất là 3.1: bản mô tả công việc FFM chỉ có yêu cầu chung, không ai ký duyệt yêu cầu, và chốt muộn khoảng 181 ngày. Phạm vi chỉ bị cắt trong sáu tuần cuối."


# ===== 5. Sổ rủi ro + ma trận truyền thông =====
$s = New-Content "Hồ sơ (3): sổ rủi ro và ma trận truyền thông"
Add-Pic $s "pim_rui_ro.png" 32 100 520 268 | Out-Null
Add-Bul $s 32 384 520 118 @(
  "16 rủi ro:| 9 cao, 6 trung bình, 1 thấp; cả 16 đã xảy ra",
  "14/16| có dấu hiệu trước ra mắt; dự phòng gần như không có") | Out-Null
Add-Head $s 572 104 356 "Luồng thông tin: thực tế theo OIG" | Out-Null
$d = @(@("Luồng", "Thực tế"),
  @("Trạng thái dự án", "Qua nhiều tầng"),
  @("Yêu cầu đã ký", "Không ai ký duyệt"),
  @("Thay đổi (CCB)", "Hay hủy họp"),
  @("Cảnh báo độc lập", "Mỗi bên nhận một phần"),
  @("Quyết định ra mắt", "Không bàn lùi hạn"))
Add-Tbl $s 572 134 @(160, 196) 36 $d 16 @() @{ boldCol=1 } | Out-Null
Add-Concl $s 572 380 356 100 "tin xấu có đến lãnh đạo nhưng bị phân mảnh, không dẫn tới hành động" | Out-Null
Set-Notes $s "Sổ đăng ký có 16 rủi ro, chấm xác suất và tác động ở góc nhìn đầu 2012: 9 mức cao, 6 trung bình, 1 thấp. Cả 16 đều đã xảy ra, và 14 rủi ro có dấu hiệu được ghi nhận trước ngày ra mắt. Ma trận truyền thông em thiết kế theo các luồng mà OIG ghi nhận đã đứt gãy: thông tin xấu có đến lãnh đạo nhưng mỗi bên chỉ nhận một phần."


# ===== II. Tiến độ =====
$s = New-Content "Tiến độ: ra mắt đúng ngày, mốc thực chất trễ"
Add-Pic $s "spi_t_moc.png" 32 100 520 268 | Out-Null
Add-Bul $s 32 380 520 122 @(
  "SPI(t) = 1,0| nếu chỉ xét ngày ra mắt đã dời",
  "Website ổn định 0,92;| SHOP 0,64, kiểm thử đầu cuối 0,63",
  "Cần khoảng 1,6 lần| thời gian kế hoạch để giao đủ phạm vi") 17 | Out-Null
$d = @(@("Mốc", "Trễ (ngày)"),
  @("Ra mắt (so với 1/7/2013)", "92"),
  @("Website ổn định", "61"),
  @("Bản tiếng Tây Ban Nha", "62"),
  @("Website SHOP", "410"),
  @("Account Lite", "29"),
  @("Chốt yêu cầu (G1)", "181"),
  @("Xong FFM (G2)", "92"),
  @("ATO đầy đủ (G4)", "166"))
Add-Tbl $s 572 104 @(250, 106) 34 $d 16 @(5) @{ center=@(2) } | Out-Null
Add-Concl $s 572 422 356 80 "giữ ngày bằng cách cắt phạm vi, bỏ kiểm thử, dùng ATO tạm" | Out-Null
Set-Notes $s "Nếu chỉ nhìn ngày ra mắt đã dời thì dự án đúng hạn, SPI(t) bằng 1. Nhưng các mốc cho thấy hệ thống dùng được thì trễ từ 2 tháng đến 13,5 tháng: website ổn định đạt 0,92, SHOP và kiểm thử đầu cuối chỉ 0,64 và 0,63. Dự án giữ ngày ra mắt bằng cách cắt phạm vi, bỏ kiểm thử đầu cuối và thay ATO đầy đủ bằng ATO tạm.
Demo: excel\1-du-an-cua-ho.xlsx, sheet A7_DoTreMoc và A16_SPIt."

# ===== 7. Monte Carlo kế hoạch gốc =====
$s = New-Content "Monte Carlo kế hoạch gốc: gần như không thể kịp hạn"
Add-Pic $s "mc_goc_phan_bo.png" 32 100 440 236 | Out-Null
Add-Pic $s "mc_do_nhay_tornado.png" 488 100 440 236 | Out-Null
$st = @(@("< 0,01%", "kịp hạn 1/10/2013"), @("6/4/2014", "P50 sẵn sàng"), @("20/5/2014", "P80 sẵn sàng"), @("ρ = 0,71", "kiểm thử G nhạy nhất"))
for ($i = 0; $i -lt 4; $i++) { Add-Stat $s (32 + $i * 228) 344 212 84 $st[$i][0] $st[$i][1] 24 | Out-Null }
Add-Box $s 32 438 896 26 @{ size=16; text="CPM cho 14/1/2014, sớm hơn P50 gần 3 tháng:| năm nhánh cùng dồn vào kiểm thử G" } | Out-Null
Set-Notes $s "Em gộp giai đoạn xây dựng thành 9 hoạt động, ước lượng ba điểm và thêm 3 sự kiện rủi ro từ sổ đăng ký, chạy 20.000 lần. Không lần nào kịp 1/10/2013; P50 là 6/4/2014, gần ngày FFM có ATO đầy đủ trên thực tế. CPM tất định lạc quan hơn gần 3 tháng vì nhiều nhánh song song cùng gần găng.
Demo: excel\1-du-an-cua-ho.xlsx, sheet A18_MonteCarloGoc."


# ===== 8. Chi phí hợp đồng và mua sắm =====
$s = New-Content "Chi phí và mua sắm: 6 hợp đồng tăng 77,6%"
Add-Pic $s "chi_phi_hop_dong.png" 32 100 470 270 | Out-Null
Add-Bul $s 32 384 470 118 @(
  "FFM + Hub:| 27,4% ngân sách ban đầu, 72,2% khoản tăng",
  "Không có dự phòng| nên mọi phát sinh thành vượt chi") | Out-Null
$st = @(@("0,28", "CPI hàm ý FFM"), @("0,38", "CPI hàm ý Hub"), @("0,77", "4 hợp đồng còn lại"), @("0,56", "cả 6 hợp đồng"))
for ($i = 0; $i -lt 4; $i++) { Add-Stat $s (525 + ($i % 2) * 206) (104 + [Math]::Floor($i / 2) * 86) 197 78 $st[$i][0] $st[$i][1] 22 | Out-Null }
Add-Bul $s 525 286 403 130 @(
  "Mua sắm:| không có chiến lược; FFM chỉ 1 đề xuất đạt",
  "MarkLogic| được chỉ định dù CGI cảnh báo",
  "Thêm việc sai thẩm quyền:| +28 triệu USD") 16 | Out-Null
Add-Concl $s 525 410 403 78 "Chi phí, Mua sắm không đạt; vượt chi dồn vào thành phần găng" | Out-Null
Set-Notes $s "Giá trị 6 hợp đồng chính tăng từ 464 lên 824 triệu USD, CPI hàm ý 0,56; riêng FFM tăng từ 58 lên 207. FFM và Hub chỉ chiếm 27,4% ngân sách ban đầu nhưng 72,2% khoản tăng, đều là thành phần trên đường găng kỹ thuật. Về mua sắm, CMS không có chiến lược, chỉ định nền tảng dù nhà thầu đã cảnh báo.
Demo: excel\1-du-an-cua-ho.xlsx, sheet A8_ChiPhi."


# ===== 9. EVM =====
$s = New-Content "EVM tại ngày ra mắt 1/10/2013"
Add-Pic $s "evm_duong_s.png" 32 100 520 282 | Out-Null
Add-Bul $s 32 392 520 110 @(
  "Mỗi USD chi ra| chỉ thu được 0,48 USD giá trị",
  "18 tổ hợp giả định:| CPI 0,35–0,66, SPI 0,56–0,88") | Out-Null
$d = @(@("Chỉ số", "Triệu USD"),
  @("PV", "415,7"), @("EV (60% × 464)", "278,4"), @("AC (70% × 824)", "576,8"),
  @("CV", "−298,4"), @("SV", "−137,3"), @("CPI / SPI", "0,48 / 0,67"),
  @("EAC = BAC/CPI", "961,3"), @("EAC theo CPI × SPI", "1.151,0"), @("EAC báo cáo đầu 2014", "824,0"))
Add-Tbl $s 572 104 @(226, 130) 34 $d 16 @(7) @{ center=@(2) } | Out-Null
Add-Concl $s 572 450 356 52 "vượt chi, chậm ở mọi giả định" | Out-Null
Set-Notes $s "Đường cơ sở chi phí giả định 464 triệu USD chi theo đường S trong 30 tháng. Tại ngày ra mắt PV là 415,7; EV và AC theo giả định là 278,4 và 576,8 triệu USD, cho CPI 0,48 và SPI 0,67. Thử 18 tổ hợp giả định, CPI vẫn dưới 0,66 và SPI dưới 0,88, nên kết luận vượt chi và chậm tiến độ không phụ thuộc giả định.
Demo: excel\1-du-an-cua-ho.xlsx, sheet A19_EVM."


# ===== 10. Xương cá =====
$s = New-Content "Nguyên nhân sự cố: biểu đồ xương cá"
Add-Pic $s "xuong_ca_ngang.png" 40 90 880 418 | Out-Null
Set-Notes $s "Em mã hóa 50 phát hiện của OIG thành sáu nhóm nguyên nhân; số trong ngoặc trên hình là trang OIG. Kỹ thuật và kiểm thử có nhiều phát hiện nhất (12), sau đó là lãnh đạo, chính sách và nhà thầu (mỗi nhóm 9), truyền thông (7), nguồn lực (4). Nhưng các nhóm không cùng tầng: lỗi kỹ thuật là nguyên nhân gần, xảy ra trong 2–9/2013, còn các vấn đề lãnh đạo, chính sách và mua sắm có từ 2010–2012 và tạo điều kiện cho lỗi kỹ thuật.
Demo: excel\1-du-an-cua-ho.xlsx, sheet A23b_XuongCaNgang (bản dọc: A23_XuongCa)."


# ===== 11. Pareto + 5 lần tại sao =====
$s = New-Content "Pareto và chuỗi 5 lần hỏi tại sao"
Add-Pic $s "pareto_nguyen_nhan.png" 32 100 560 295 | Out-Null
Add-Bul $s 612 104 316 290 @(
  "Chất lượng| 11/50 (22%), Tích hợp 8, Truyền thông 7",
  "6/10 lĩnh vực| mới đủ 80%: nguyên nhân dàn trải",
  "Chất lượng| là nơi lỗi biểu hiện, gốc nằm ở Tích hợp") 17 | Out-Null
$why = "Không kiểm thử đầu cuối", "Thành phần đến muộn", "Yêu cầu chốt 6/2013", "Không ai ký duyệt yêu cầu", "Không có chủ dự án"
for ($i = 0; $i -lt 5; $i++) {
  $x = 32 + $i * 182
  $last = ($i -eq 4)
  Add-Box $s $x 412 164 86 @{ shape='round'; fill=$(if ($last) { $NAVY } else { $LIGHT }); line=$(if ($last) { $null } else { $BORDER }); anchor='m'; align='c'; size=16; bold=$last; color=$(if ($last) { 'FFFFFF' } else { $TEXT }); margin=4; text=$why[$i] } | Out-Null
  if ($i -lt 4) { Add-Arrow $s ($x + 166) 455 ($x + 180) 455 | Out-Null }
}
Set-Notes $s "Xếp theo lĩnh vực kiến thức, Chất lượng đứng đầu với 11 phát hiện, nhưng phải gộp 6 trên 10 lĩnh vực mới đủ 80%, nên quy tắc 80/20 không đúng ở đây. Hỏi tại sao năm lần từ việc không kiểm thử đầu cuối: thành phần đến muộn, vì yêu cầu chốt đến 6/2013, vì không ai ký duyệt yêu cầu, vì không có chủ dự án. Chuỗi này trùng với kết luận chính của OIG.
Demo: excel\1-du-an-cua-ho.xlsx, sheet A24_Pareto."


# ===== II. Nguồn lực và truyền thông =====
$s = New-Content "Nguồn lực và truyền thông: thêm người muộn"
Add-Pic $s "kenh_truyen_thong.png" 32 100 450 226 | Out-Null
Add-Bul $s 32 338 450 164 @(
  "+117% người| (51 → 111) nhưng số kênh ×4,8 (1.275 → 6.105)",
  "12 đầu mối chính:| 66 kênh, không ai tổng hợp",
  "Tải thấp chủ yếu do mã:| truy vấn hơn 100 lần thay vì 1–2") 16 | Out-Null
Add-Head $s 506 104 422 "Nén tiến độ bằng Solver (hạn 1/10/2013)" | Out-Null
$d = @(@("Kịch bản", "Kết quả"),
  @("Thêm 60 người 7/2013, lý tưởng", "Trễ 15 ngày"),
  @("Thêm 60 người, hiệu ứng Brooks", "Trễ 58 ngày"),
  @("Brooks + gối đầu", "Trễ 45 ngày"),
  @("Nén từ đầu + hạ tầng sớm (C6)", "Kịp: 24/8/2013"))
Add-Tbl $s 506 134 @(282, 140) 40 $d 16 @(5) @{ center=@(2) } | Out-Null
Add-Stat $s 506 350 422 70 "22/2/2013" "lần thêm người muộn nhất còn kịp hạn" 22 $GFILL $GLINE $GTEXT | Out-Null
Add-Concl $s 506 430 422 72 "thêm người muộn làm chậm thêm; cần đơn vị tích hợp làm đầu mối" | Out-Null
Set-Notes $s "Cuối 7/2013 CMS điều thêm 60 người: số người tăng 117% nhưng số kênh trao đổi n(n−1)/2 tăng 4,8 lần, và giữa 12 đầu mối chính có 66 kênh mà không ai tổng hợp. Em giải bài toán nén tiến độ bằng Solver: kể cả coi người mới làm việc ngay như người cũ vẫn trễ 15 ngày; tính hiệu ứng Brooks thì trễ 58 ngày. Muốn kịp, nén từ đầu phải kèm ký hạ tầng sớm, và quyết định thêm người phải trước khoảng 22/2/2013.
Demo: excel\1-du-an-cua-ho.xlsx, sheet A26_KenhTruyenThong, rồi A25_NenTienDo: Data > Solver > Solve."

# ===== 14. Cây quyết định =====
$s = New-Content "Quyết định ra mắt: cây quyết định EMV"
Add-Pic $s "cay_quyet_dinh.png" 32 100 560 372 | Out-Null
Add-Cap $s 32 478 560 "Triệu USD; xác suất sập khi ra mắt đầy đủ 0,8 (giả định G13–G16)" | Out-Null
$opts = @(@("(a) Ra mắt đầy đủ", "−221", 'FBE5E8', 'E8A0AA', $RED), @("(b) Mở dần theo nhóm", "−69", $GFILL, $GLINE, $GTEXT), @("(c) Lùi 2 tháng", "−180", $LIGHT, $BORDER, $NAVY))
for ($i = 0; $i -lt 3; $i++) {
  $y = 104 + $i * 74
  Add-Box $s 612 $y 316 66 @{ shape='round'; fill=$opts[$i][2]; line=$opts[$i][3]; anchor='m'; margin=10; text=@(@{t=$opts[$i][0]; size=16; bold=$true}, @{t=("EMV " + $opts[$i][1]); size=22; bold=$true; color=$opts[$i][4]}) } | Out-Null
}
Add-Bul $s 612 332 316 170 @(
  "(a) chỉ hơn (b)| khi xác suất sập dưới khoảng 7%",
  "Kiểm thử tải| 5 ngày trước ra mắt: không đạt",
  "Mở dần không giảm hậu quả| thì lùi hạn tốt nhất") 16 | Out-Null
Set-Notes $s "Tháng 8–9/2013 CMS có ba lựa chọn: ra mắt đầy đủ, mở dần theo nhóm người dùng, hoặc lùi 2 tháng vì luật chỉ yêu cầu bảo hiểm có hiệu lực từ 1/1/2014. Với xác suất sập 0,8, ra mắt đầy đủ có EMV kém nhất, âm 221 triệu USD. Phương án này chỉ tốt hơn khi xác suất sập dưới khoảng 7%, trong khi kiểm thử tải 5 ngày trước đó không đạt.
Demo: excel\1-du-an-cua-ho.xlsx, sheet A27_CayQuyetDinh (đổi K để thử độ nhạy)."


# ===== 15. Kết quả cho người dùng =====
$s = New-Content "Kết quả cho người dùng: sự cố dồn vào 2 tháng đầu"
Add-Pic $s "dang_ky_theo_thoi_gian.png" 32 100 540 298 | Out-Null
Add-Bul $s 32 408 540 94 @(
  "7.109.268 người| chọn gói đến 31/3/2014, xấp xỉ dự báo 7 triệu của CBO",
  "Theo OIG:| đạt mục tiêu kỳ 1, 5,4 triệu người qua sàn liên bang") 16 | Out-Null
Add-Head $s 592 104 336 "Người chọn gói mỗi ngày" | Out-Null
$d = @(@("Sàn", "Trước 1/12", "Sau 1/12", "Bội số"),
  @("Liên bang", "2.249", "38.512", "×17,1"),
  @("Bang", "3.729", "17.228", "×4,6"),
  @("Tổng", "5.978", "55.740", "×9,3"))
Add-Tbl $s 592 134 @(90, 88, 88, 70) 38 $d 16 @(2) @{ center=@(2, 3, 4) } | Out-Null
Add-Bul $s 592 300 336 100 @("Hai tháng đầu:| sàn liên bang chậm hơn sàn bang", "Sau khi sửa:| nhanh hơn 3,7 lần") 16 | Out-Null
Add-Concl $s 592 410 336 92 "đạt tiêu chí kết quả, không đạt phạm vi – thời gian – chi phí" | Out-Null
Set-Notes $s "Theo số liệu ASPE, trong hai tháng đầu sàn liên bang chậm hơn các sàn bang; sau khi website được sửa xong ngày 1/12/2013, tốc độ chọn gói trên sàn liên bang tăng 17,1 lần. Đến 31/3/2014 có hơn 7,1 triệu người chọn gói, xấp xỉ dự báo của CBO, dù phép so chỉ gần đúng. Theo ba định nghĩa thành công của Schwalbe, dự án đạt mục tiêu kết quả nhưng không đạt phạm vi, thời gian, chi phí.
Demo: excel\1-du-an-cua-ho.xlsx, sheet A29_DangKy."


# ===== 24. Cơ sở học thuật =====
$s = New-Content "Đối chiếu với nghiên cứu: Anthopoulos và OIG"
Add-Head $s 32 104 470 "Anthopoulos và cộng sự (2016), GIQ" | Out-Null
$d = @(@("Nhóm nguyên nhân", "Bằng chứng trong OIG"),
  @("Chính trị – kế hoạch", "Hạn công khai, không bàn lùi"),
  @("Kế hoạch phi thực tế", "Chính sách chốt 2 và 6/2013"),
  @("Thiết kế – thực tế", "Tải gấp 5 lần dự kiến"),
  @("Quản lý dự án kém", "Không chủ nghiệp vụ, kiểm thử"))
Add-Tbl $s 32 134 @(200, 270) 36 $d 16 @() @{ boldCol=1 } | Out-Null
Add-Bul $s 32 326 470 176 @(
  "Mergel:| agile cần người chốt yêu cầu → chủ dự án",
  "Flyvbjerg:| vượt chi CNTT đuôi dày → dự phòng tối thiểu",
  "Gil-García:| gắn với chấp nhận của người dân → mở dần") 16 | Out-Null
Add-Pic $s "tai_lieu_tham_chieu.png" 522 104 406 141 | Out-Null
Add-Cap $s 522 248 406 "79 tài liệu tham chiếu (Crossref), năm trung vị khoảng 2008" | Out-Null
Add-Pic $s "bai_trich_dan.png" 522 274 406 141 | Out-Null
Add-Cap $s 522 418 406 "409 bài trích dẫn (OpenAlex), đỉnh năm 2020" | Out-Null
Add-Concl $s 522 444 406 58 "các nguyên nhân đã được mô tả trước 2013" 15 | Out-Null
Set-Notes $s "Bài báo trục của Anthopoulos và cộng sự phân loại lý do thất bại của dự án chính phủ điện tử; em đối chiếu từng nhóm với bằng chứng trong OIG và thấy hai nguồn khớp ở chẩn đoán chính. Tài liệu tham chiếu của bài báo cho thấy các nguyên nhân này đã được mô tả trước năm 2013. Trong các bài trích dẫn, Mergel, Flyvbjerg và Gil-García là căn cứ cho vai trò chủ dự án, mức dự phòng và cách mở dần theo nhóm người dùng.
Demo: excel\3-tai-lieu.xlsx, sheet C7_BieuDoTaiLieu."


# ===== 16. Tổng hợp 10 lĩnh vực =====
$s = New-Content "Tổng hợp theo 10 lĩnh vực kiến thức"
$d = @(@("Hạng", "Lĩnh vực", "Điểm", "Vai trò"),
  @("1", "Chất lượng", "0,91", "Nơi lỗi biểu hiện"),
  @("2", "Tích hợp", "0,75", "Nguyên nhân gốc"),
  @("3", "Phạm vi", "0,63", "Nguyên nhân gốc"),
  @("4", "Mua sắm", "0,51", "Không đạt"),
  @("5", "Truyền thông", "0,29", "Không đạt"),
  @("6", "Nguồn lực", "0,16", "Không đạt"),
  @("7", "Rủi ro", "0,15", "Không đạt"),
  @("8", "Tiến độ", "0,14", "Nơi thất bại lộ ra"),
  @("9", "Chi phí", "0,12", "Nơi thất bại lộ ra"),
  @("10", "Các bên liên quan", "0,06", "Đạt một phần"))
Add-Tbl $s 32 106 @(62, 200, 80, 218) 34 $d 16 @(2, 3, 4) @{ center=@(1, 3) } | Out-Null
Add-Stat $s 620 106 308 92 "9/10" "lĩnh vực không đạt" 30 | Out-Null
Add-Bul $s 620 212 308 190 @(
  "Điểm| = trung bình 3 chỉ số: phát hiện OIG, điểm rủi ro, mức giảm P(kịp hạn)",
  "3 hạng đầu| giữ nguyên khi đổi cách tính", "Gốc:| Tích hợp, Phạm vi; lộ ra: Tiến độ, Chi phí") 16 | Out-Null
Add-Concl $s 620 410 308 92 "phương án ưu tiên Tích hợp và Phạm vi" | Out-Null
Set-Notes $s "Điểm tổng hợp là trung bình ba chỉ số đã chuẩn hóa: số phát hiện OIG, tổng điểm rủi ro, và mức giảm xác suất kịp hạn khi bỏ biện pháp của lĩnh vực đó. Chín trên mười lĩnh vực không đạt; ba lĩnh vực đầu giữ nguyên thứ hạng khi xếp theo Borda hoặc bỏ từng chỉ số. Tích hợp và Phạm vi là nguyên nhân gốc, Chất lượng là nơi lỗi biểu hiện, nên phương án bắt đầu từ Tích hợp và Phạm vi.
Demo: excel\1-du-an-cua-ho.xlsx, sheet A33_TongHopLinhVuc."


$script:sec = "III. Phương án của mình"

# ===== 17. Phương án (1): điều hành + RACI =====
$s = New-Content "Phương án (1): cơ cấu điều hành và RACI"
Add-Box $s 112 104 260 38 @{ shape='round'; fill=$NAVY; anchor='m'; align='c'; bold=$true; color='FFFFFF'; size=16; text="Ban chỉ đạo: quyết định Cổng 3" } | Out-Null
Add-Box $s 112 164 260 38 @{ shape='round'; fill=$NAVY; anchor='m'; align='c'; bold=$true; color='FFFFFF'; size=16; text="Chủ dự án, từ 30/9/2011" } | Out-Null
Add-Line $s 242 142 242 164 $ARROW 1.5 | Out-Null
Add-Line $s 242 202 242 214 $ARROW 1.5 | Out-Null
Add-Line $s 97 214 387 214 $ARROW 1.5 | Out-Null
$sub = @("PMO: lịch, EVM, rủi ro", "Đơn vị tích hợp", "CCB: 2 tuần/lần")
for ($i = 0; $i -lt 3; $i++) {
  $x = 32 + $i * 145
  Add-Line $s ($x + 65) 214 ($x + 65) 224 $ARROW 1.5 | Out-Null
  Add-Box $s $x 224 130 54 @{ shape='round'; fill=$LIGHT; line=$BORDER; anchor='m'; align='c'; size=16; margin=4; text=$sub[$i] } | Out-Null
}
Add-Box $s 32 290 420 34 @{ shape='round'; fill=$GFILL; line=$GLINE; anchor='m'; align='c'; size=16; color=$GTEXT; text="Đánh giá độc lập: báo cáo thẳng Ban chỉ đạo" } | Out-Null
Add-Head $s 480 104 448 "Mỗi vai trò lấp một chỗ trống theo OIG" | Out-Null
Add-Bul $s 480 136 448 190 @(
  "Chủ dự án:| khuyến nghị cuối 2011, thuê 8/2014",
  "Đơn vị tích hợp:| thực tế thuê 24/10/2013",
  "CCB:| thực tế hay hủy họp",
  "Đánh giá độc lập:| cảnh báo từng bị phân mảnh") 16 | Out-Null
$d = @(@("RACI", "BCĐ", "Chủ DA", "PMO", "Tích hợp", "CCIIO", "OIS", "Nhà thầu", "Độc lập"),
  @("Chốt phạm vi đợt 1", "I", "A", "C", "C", "R", "C", "C", "I"),
  @("Kiểm thử đầu cuối", "I", "C", "I", "A/R", "C", "C", "R", "C"),
  @("Ra mắt hay dừng", "A", "R", "C", "C", "C", "C", "I", "C"))
Add-Tbl $s 32 334 @(208, 86, 86, 86, 86, 86, 86, 86, 86) 35 $d 16 @() @{ boldCol=1; center=@(2, 3, 4, 5, 6, 7, 8, 9) } | Out-Null
Set-Notes $s "Em đặt mình vào vị trí chủ dự án ngày 30/9/2011, cùng hạn và cùng ngân sách ban đầu. Chuỗi hỏi tại sao dừng ở chỗ không có chủ dự án, nên quyết định đầu tiên là cơ cấu điều hành: mỗi vai trò lấp một chỗ trống mà OIG đã ghi nhận. Ma trận RACI bảo đảm mỗi quyết định chỉ có một người chịu trách nhiệm cuối cùng.
Demo: excel\2-phuong-an-cua-minh.xlsx, sheet B3_RACI (đổi một A thành R, ô kết luận báo lỗi)."


# ===== 18. Phương án (2): phạm vi hai đợt =====
$s = New-Content "Phương án (2): phạm vi hai đợt và ràng buộc bên ngoài"
Add-Box $s 32 104 448 34 @{ shape='round'; fill=$NAVY; anchor='m'; bold=$true; color='FFFFFF'; size=16; margin=10; text="Đợt 1 (1/10/2013): qua Cổng 3, mở dần" } | Out-Null
Add-Box $s 32 142 448 118 @{ shape='round'; fill=$LIGHT; line=$BORDER; size=16; bullet=$true; space=3; margin=10; text=@("Tạo tài khoản, xác minh danh tính", "Xác định điều kiện, đăng ký cá nhân", "Xem, chọn gói; gửi giao dịch cho nhà bảo hiểm", "Hub kết nối IRS, SSA, Medicaid bang") } | Out-Null
Add-Box $s 32 276 448 34 @{ shape='round'; fill=$NAVY; anchor='m'; bold=$true; color='FFFFFF'; size=16; margin=10; text="Đợt 2 (sau ra mắt): cổng chất lượng riêng" } | Out-Null
Add-Box $s 32 314 448 92 @{ shape='round'; fill=$LIGHT; line=$BORDER; size=16; bullet=$true; space=3; margin=10; text=@("SHOP; bản tiếng Tây Ban Nha", "Xem gói không cần tài khoản", "Quản lý tài chính tự động") } | Out-Null
Add-Bul $s 32 420 448 82 @("Chốt tại Cổng 1 (9/2012),| còn 12 tháng xây dựng", "Đợt 2| đúng là phần CMS đã phải hoãn") 16 | Out-Null
Add-Head $s 510 104 418 "Ràng buộc ngoài quyền CMS" | Out-Null
Add-Bul $s 510 136 418 140 @(
  "Phán quyết Tòa án Tối cao| 6/2012",
  "Hạn kế hoạch sàn bang| 14/12/2012",
  "Quy định quyền lợi gói| 2/2013") 16 | Out-Null
Add-Bul $s 510 250 418 120 @(
  "Ghi vào điều lệ;| đợt 1 chịu được 8–36 bang",
  "WBS:| tách gói 3.1 theo đợt, thêm nhóm tích hợp") 16 | Out-Null
Add-Concl $s 510 410 418 92 "kỳ 2 CMS cắt khoảng nửa chức năng bổ sung và hệ thống không sập" | Out-Null
Set-Notes $s "Phạm vi tối thiểu cho ngày ra mắt CMS đã xác định, nhưng chỉ vào 8/2013. Em chốt phạm vi hai đợt ngay tại Cổng 1 tháng 9/2012, khi còn 12 tháng xây dựng; các hạng mục đợt 2 đều là phần CMS đã phải hoãn trên thực tế. Ba ràng buộc bên ngoài được ghi vào điều lệ, và đợt 1 thiết kế để chịu được từ 8 đến 36 bang dùng sàn liên bang.
Demo: excel\2-phuong-an-cua-minh.xlsx, sheet B4_PhamVi2Dot."


# ===== 19. Phương án (3): sáu biện pháp + Monte Carlo =====
$s = New-Content "Phương án (3): sáu biện pháp và Monte Carlo"
$d = @(@("Mã", "Biện pháp", "Nếu bỏ"),
  @("C1", "Chủ dự án, khóa yêu cầu", "29,2%"),
  @("C2", "Đơn vị tích hợp từ đầu", "53,7%"),
  @("C3", "Kiểm thử liên tục", "25,7%"),
  @("C4", "Ra mắt hai đợt", "9,1%"),
  @("C5", "Thử nghiệm nền tảng", "58,6%"),
  @("C6", "Hạ tầng sớm 4 tháng", "37,1%"),
  @("C1–C6", "Cả sáu biện pháp", "73,4%"))
Add-Tbl $s 32 104 @(70, 250, 110) 36 $d 16 @(5, 8) @{ boldCol=1; center=@(3) } | Out-Null
Add-Bul $s 32 404 430 98 @(
  "Từng biện pháp riêng:| dưới 1% (tốt nhất C3: 0,3%)",
  "Bỏ C4 giảm mạnh nhất:| găng chuyển sang A → D, E1") 16 | Out-Null
Add-Pic $s "monte_carlo_tien_do.png" 482 104 446 200 | Out-Null
Add-Box $s 482 316 446 66 @{ shape='round'; fill=$GFILL; line=$GLINE; anchor='m'; align='c'; color=$GTEXT; text=@(@{t="< 0,01% → 73,4%"; size=24; bold=$true}, @{t="xác suất sẵn sàng trước 1/10/2013"; size=16}) } | Out-Null
Add-Bul $s 482 394 446 108 @(
  "P50 31/8/2013 · P80 12/10/2013",
  "Độ nhạy:| 22–98% khi thời lượng ±10%; 5,5% nếu biện pháp chỉ đạt 50%") 16 | Out-Null
Set-Notes $s "Sáu biện pháp lấy từ bài học của OIG được đưa vào mô hình Monte Carlo dưới dạng thay đổi tham số. Không biện pháp đơn lẻ nào đủ, áp riêng từng cái vẫn dưới 1% vì đường găng di chuyển giữa các nhánh; kết hợp cả sáu cho 73,4%. Con số này nhạy với giả định hiệu quả, nên kế hoạch cần thêm đệm tiến độ và quy tắc ra mắt theo giai đoạn.
Demo: excel\2-phuong-an-cua-minh.xlsx, sheet B5_XLRisk_DonGian: đặt 1.000 lần lặp trên ribbon XLRisk, bấm Simulate, xem Mean của Kịp hạn gốc (≈ 0) và Kịp hạn đề xuất (≈ 0,73)."


# ===== 20. Phương án (4): lịch MSP + ngân sách =====
$s = New-Content "Phương án (4): lịch MS Project và ngân sách dự phòng"
Add-Pic $s "msp_ke_hoach_de_xuat.png" 32 100 600 282 | Out-Null
Add-Bul $s 32 392 600 110 @(
  "Đường găng| A → D → Cổng 2 → G → H, xong 20/7/2013",
  "Đệm 73 ngày| đến 1/10/2013, tức mức P73 của mô phỏng", "P80 vượt hạn 11 ngày:| quy tắc Cổng 3 xử lý") 17 | Out-Null
Add-Head $s 652 104 276 "Ngân sách (triệu USD)" | Out-Null
$d = @(@("Khoản mục", "Giá trị"), @("Đường cơ sở", "464,0"), @("Dự phòng rủi ro", "42,7"), @("Dự phòng quản lý", "23,2"), @("Đề xuất", "529,9"), @("Thực tế 2014", "824,0"))
$tb = Add-Tbl $s 652 134 @(176, 100) 36 $d 16 @(5) @{ center=@(2) }
$tb.Table.Cell(5, 1).Shape.TextFrame.TextRange.Font.Bold = -1; $tb.Table.Cell(5, 2).Shape.TextFrame.TextRange.Font.Bold = -1
Add-Bul $s 652 360 276 142 @(
  "Dự phòng rủi ro| = CPM → P80, nhân 15,47/tháng",
  "9,2% BAC| chỉ là mức tối thiểu") 16 | Out-Null
Set-Notes $s "Lịch đề xuất trong MS Project gồm 9 hoạt động sau khi áp sáu biện pháp, ba cổng và một khoảng đệm. Đường găng A, D, Cổng 2, G, H kết thúc 20/7/2013, còn 73 ngày đệm, đưa ngày ra mắt lên mức P73. Ngân sách 529,9 triệu USD: dự phòng rủi ro tính từ khoảng cách CPM đến P80 nhân với tốc độ chi, cộng dự phòng quản lý 5%; vì vượt chi CNTT có đuôi dày nên đây là mức tối thiểu.
Demo: mở quan-ly-du-an\ke_hoach_de_xuat.mpp, Format > Critical Tasks; rồi excel\2-phuong-an-cua-minh.xlsx, sheet B16_DuPhong."


# ===== 21. Phương án (5): ngưỡng cảnh báo + dẫn trước =====
$s = New-Content "Phương án (5): ngưỡng cảnh báo và chỉ số dẫn trước"
$lv = @(@("≥ 0,95", "Xanh", 'E2EFDA', 'A9D08E', '375623'), @("0,90–0,95", "Vàng: chủ dự án xử lý", 'FFF2CC', 'E6C35C', '7F6000'), @("< 0,90", "Đỏ: báo Ban chỉ đạo", 'FBE5E8', 'E8A0AA', $RED))
Add-Head $s 32 104 400 "Ngưỡng SPI(t), CPI" | Out-Null
for ($i = 0; $i -lt 3; $i++) {
  Add-Box $s 32 (134 + $i * 42) 400 36 @{ shape='round'; fill=$lv[$i][2]; line=$lv[$i][3]; anchor='m'; size=16; color=$lv[$i][4]; margin=10; text=("{0}|   {1}" -f $lv[$i][0], $lv[$i][1]) } | Out-Null
}
$d = @(@("Mốc (số liệu thật)", "Báo đỏ", "Trước ra mắt"),
  @("Khóa yêu cầu", "19/2/2013", "223 ngày"),
  @("Hoàn thành FFM", "9/9/2013", "22 ngày"),
  @("Kiểm thử đầu cuối", "9/12/2013", "sau ra mắt"))
Add-Tbl $s 460 104 @(190, 126, 152) 36 $d 16 @(2) @{ center=@(2, 3) } | Out-Null
Add-Box $s 32 272 896 54 @{ shape='round'; fill=$NAVY; anchor='m'; align='c'; color='FFFFFF'; size=20; bold=$true; text="19/2/2013: mốc khóa yêu cầu đã báo đỏ, 223 ngày trước ra mắt" } | Out-Null
$d = @(@("Chỉ số dẫn trước", "Ngưỡng đỏ", "Lĩnh vực"),
  @("Hạng mục đợt 1 có yêu cầu sẵn sàng", "Thấp hơn kế hoạch 2 kỳ", "Phạm vi"),
  @("Mức dùng đệm tiến độ", "Quá nửa trước Cổng 2", "Tiến độ"),
  @("Lỗi nghiêm trọng đang mở", "Tăng 3 tuần liên tiếp", "Chất lượng"),
  @("Tải kiểm thử / tải mục tiêu", "Dưới 100% sau Cổng 2", "Chất lượng"))
Add-Tbl $s 32 334 @(400, 300, 196) 31 $d 16 @() @{} | Out-Null
Set-Notes $s "PMO theo dõi SPI(t) từng mốc và CPI với ba mức: xanh, vàng thì chủ dự án xử lý, đỏ thì báo Ban chỉ đạo trong tuần. Áp lên số liệu thật, mốc khóa yêu cầu lẽ ra đã báo đỏ từ 19/2/2013, 223 ngày trước ra mắt, đủ sớm để giảm phạm vi hoặc lùi hạn; mốc kiểm thử đầu cuối chỉ báo sau ngày ra mắt, nên Cổng 1 đặt ở mốc khóa yêu cầu. Bảng điều khiển thêm các chỉ số dẫn trước, đo được trước khi sự cố xảy ra.
Demo: excel\2-phuong-an-cua-minh.xlsx, sheet B17_NguongEVM, rồi B21_DashboardDeXuat (đổi ngày trạng thái sang 21/2/2013)."


# ===== 22. Phương án (6): ba cổng + ứng phó rủi ro =====
$s = New-Content "Phương án (6): ba cổng quyết định và ứng phó rủi ro"
$g = @(@("Cổng 1 · cuối 9/2012", "Phạm vi đợt 1 đã duyệt", "Không đạt: sang đợt 2"),
       @("Cổng 2 · 30/5/2013", "Đủ thành phần, tải EIDM", "Không đạt: giảm đợt 1"),
       @("Cổng 3 · 3/9/2013", "Kiểm thử, tải, ATO đầy đủ", "P(sập) > 7%: mở dần, lùi"))
Add-Line $s 32 113 928 113 $ARROW 2 | Out-Null
for ($i = 0; $i -lt 3; $i++) {
  $x = 32 + $i * 308
  $dm = $s.Shapes.AddShape(4, $x + 131, 104, 18, 18); $dm.Fill.ForeColor.RGB = (C $NAVY); $dm.Line.Visible = 0
  Add-Box $s $x 126 280 88 @{ shape='round'; fill=$LIGHT; line=$BORDER; anchor='m'; align='c'; margin=6; text=@(@{t=$g[$i][0]; bold=$true; color=$NAVY; size=17}, @{t=$g[$i][1]; size=16}, @{t=$g[$i][2]; size=16; italic=$true; color=$GRAY}) } | Out-Null
}
$d = @(@("Rủi ro (điểm)", "Ứng phó", "Kích hoạt khi", "Phụ trách"),
  @("R01 Yêu cầu chậm chốt (25)", "Khóa qua CCB (C1)", "Yêu cầu chưa sẵn sàng 2 kỳ", "Chủ dự án"),
  @("R02 Không chủ dự án (25)", "Bổ nhiệm 30/9/2011", "Quyết định treo quá 2 tuần", "Ban chỉ đạo"),
  @("R06 Thiếu kiểm thử (25)", "Kiểm thử liên tục (C3)", "Trễ Cổng 2 quá 2 tuần", "Tích hợp"),
  @("R05 Không tích hợp (20)", "Thuê từ đầu (C2)", "–", "Chủ dự án"),
  @("R07 Thiếu năng lực tải (20)", "Hạ tầng sớm (C6)", "Tải dưới mục tiêu", "OIS"))
Add-Tbl $s 32 226 @(270, 220, 266, 140) 34 $d 16 @() @{ boldCol=1 } | Out-Null
Add-Concl $s 32 438 896 38 "quy tắc Cổng 3 viết sẵn, cảnh báo buộc phải dẫn tới quyết định" | Out-Null
Set-Notes $s "Chất lượng đứng đầu vì kiểm thử bị dồn về cuối rồi bị bỏ, nên em đặt ba cổng với tiêu chí đo được; không qua cổng thì không sang giai đoạn sau. Ở Cổng 3, nếu xác suất sập ước lượng từ kiểm thử tải và lỗi còn mở vượt khoảng 7% thì ra mắt theo giai đoạn, quy tắc này viết sẵn để cảnh báo buộc phải dẫn tới quyết định. Năm rủi ro điểm cao nhất có chỉ số kích hoạt dẫn trước và người phụ trách.
Demo: excel\2-phuong-an-cua-minh.xlsx, sheet B18_CongGoNoGo, rồi B20_QuyetDinhCong3: Goal Seek G27 = 0 bằng cách đổi B14 (p* ≈ 0,066)."


# ===== 23. Đối chiếu 10 lĩnh vực =====
$s = New-Content "So sánh cách CMS quản lý và phương án đề xuất"
$d = @(@("Lĩnh vực", "CMS đã làm", "Phương án đề xuất"),
  @("Tích hợp", "Không chủ dự án, tích hợp từ 10/2013", "Chủ dự án, tích hợp từ 30/9/2011"),
  @("Phạm vi", "Yêu cầu chốt 6/2013, cắt phút cuối", "Hai đợt, khóa đợt 1 từ 9/2012"),
  @("Tiến độ", "Không đệm; kịp hạn < 0,01%", "Đệm 73 ngày; kịp hạn 73,4%"),
  @("Chi phí", "464, không dự phòng; thực tế 824", "529,9 có dự phòng; ngưỡng CPI"),
  @("Chất lượng", "Bỏ kiểm thử đầu cuối; ATO tạm", "Kiểm thử liên tục; 3 cổng"),
  @("Nguồn lực", "Thêm 60 người cuối 7/2013", "Chuyên gia sớm; hạn 22/2/2013"),
  @("Truyền thông", "66 kênh, cảnh báo phân mảnh", "22 kênh; chỉ số dẫn trước"),
  @("Rủi ro", "Ra mắt đầy đủ, EMV −221", "Quy tắc Cổng 3, EMV −69"),
  @("Mua sắm", "Không chiến lược; chỉ định nền tảng", "Thử nghiệm; hạ tầng 6/2012"),
  @("Các bên", "Nhà bảo hiểm thiếu môi trường thử", "Môi trường thử từ Cổng 2"))
Add-Tbl $s 32 104 @(140, 378, 378) 34 $d 16 @() @{ boldCol=1 } | Out-Null
Set-Notes $s "Bảng đặt cách CMS đã làm cạnh phương án đề xuất cho từng lĩnh vực, mỗi dòng gắn với một con số đã phân tích ở trên. Khác biệt lớn nhất là xác suất kịp hạn từ gần 0 lên 73,4%, và cảnh báo đỏ từ 19/2/2013. Con số 73,4% phụ thuộc giả định hiệu quả biện pháp, nên điều chắc chắn hơn là thứ tự giữa hai kế hoạch.
Demo: excel\2-phuong-an-cua-minh.xlsx, sheet B22_SoSanh và sheet Kiem tra."


$script:sec = "Kết luận"

# ===== 25. Kết luận và hạn chế =====
$s = New-Content "Kết luận và hạn chế"
$ans = @(
  "Ra mắt đúng ngày chỉ về hình thức: SPI(t) 0,63–0,92; hợp đồng +77,6% (CPI 0,56); kế hoạch gốc < 0,01% kịp hạn. Kỳ 1 vẫn đạt: 5,4 triệu người.",
  "9/10 lĩnh vực không đạt. Gốc: Tích hợp, Phạm vi; biểu hiện: Chất lượng; lộ ra: Tiến độ, Chi phí.",
  "Chủ dự án và đơn vị tích hợp từ 30/9/2011, hai đợt, đệm 73 ngày, 529,9 triệu USD, 3 cổng: kịp hạn từ gần 0 lên 73,4%; báo đỏ từ 19/2/2013.")
for ($i = 0; $i -lt 3; $i++) {
  $y = 104 + $i * 84
  Add-Box $s 32 $y 110 74 @{ shape='round'; fill=$NAVY; anchor='m'; align='c'; bold=$true; color='FFFFFF'; size=16; text="Câu hỏi $($i+1)" } | Out-Null
  Add-Box $s 152 $y 776 74 @{ shape='round'; fill=$LIGHT; line=$BORDER; anchor='m'; size=16; margin=10; text=$ans[$i] } | Out-Null
}
Add-Box $s 32 360 896 46 @{ shape='round'; fill=$GFILL; line=$GLINE; anchor='m'; size=17; color=$GTEXT; margin=8; text="Bài học:| đo tiến độ bằng mốc thực chất; chỉ định người chịu trách nhiệm tích hợp ngay từ đầu" } | Out-Null
Add-Bul $s 32 416 896 88 @(
  "Hạn chế:| không có tài liệu nội bộ (giả định G1–G22); lập khi đã biết kết quả; chưa tính chi phí biện pháp",
  "Hướng tiếp:| mô phỏng trên lịch MS Project chi tiết, phân phối đuôi dày, dự án công ở Việt Nam") 16 | Out-Null
Set-Notes $s "Trả lời ba câu hỏi: dự án lệch kế hoạch lớn dù ra mắt đúng ngày đã dời; nguyên nhân gốc nằm ở Tích hợp và Phạm vi; kế hoạch đề xuất đưa xác suất kịp hạn từ gần 0 lên khoảng 73%. Bài học chính là đo tiến độ bằng mốc thực chất và có người chịu trách nhiệm tích hợp từ đầu. Hạn chế lớn nhất là không có tài liệu nội bộ nên nhiều số là giả định, đã ghi rõ và kiểm tra độ nhạy."


# ---------- slide cảm ơn ----------
$frame.Delete()

# ---------- chú thích ký hiệu ở đáy từng slide ----------
$LEG = @{
  1 = "ACA: Luật Chăm sóc sức khỏe hợp túi tiền · HHS: Bộ Y tế · CMS: Trung tâm Medicare và Medicaid · OIG: Văn phòng Tổng Thanh tra Bộ Y tế · EIDM: tài khoản, xác minh danh tính · FFM: sàn liên bang · Hub: trung chuyển dữ liệu · IRS, SSA: cơ quan thuế, an sinh xã hội"
  2 = "ACA: Luật Chăm sóc sức khỏe hợp túi tiền · FFM: sàn liên bang · Hub: trung chuyển dữ liệu · ATO: giấy phép vận hành (bảo mật) · Account Lite: bản tạo tài khoản sớm"
  3 = "OIG: Văn phòng Tổng Thanh tra Bộ Y tế · ASPE: Văn phòng kế hoạch và đánh giá · PV, EV, AC: giá trị kế hoạch, giá trị đạt được, chi thực tế · PERT: ước lượng ba điểm · C1–C6: sáu biện pháp đề xuất · K: chi phí uy tín một lần sập"
  4 = "ACA: Luật Chăm sóc sức khỏe hợp túi tiền · EIDM: tài khoản, xác minh danh tính · FFM: sàn liên bang · Hub: trung chuyển dữ liệu · SHOP: sàn cho doanh nghiệp nhỏ · CEO: giám đốc điều hành dự án"
  5 = "WBS: cấu trúc phân rã công việc · MSP: MS Project · SHOP: sàn cho doanh nghiệp nhỏ"
  6 = "S = P × I (thang 1–5): điểm rủi ro, từ 15 trở lên là cao · CCB: hội đồng kiểm soát thay đổi"
  7 = "SPI(t) = ES/AT, < 1 là chậm (0,63 → cần 1,6 lần thời gian) · ATO: giấy phép vận hành · SHOP: sàn cho doanh nghiệp nhỏ · G1–G4: giả định ngày kế hoạch"
  8 = "P50, P80: 50%, 80% khả năng xong trước ngày này · ρ: tương quan hạng Spearman · CPM: phương pháp đường găng · G: kiểm thử đầu cuối"
  9 = "CPI hàm ý = giá trị ban đầu / giá trị cập nhật, < 1 là vượt chi · FFM: sàn liên bang · Hub: trung chuyển dữ liệu"
  10 = "PV, EV, AC: giá trị kế hoạch, giá trị đạt được, chi thực tế · CV = EV − AC · SV = EV − PV · CPI = EV/AC, SPI = EV/PV (< 1 là xấu) · BAC: ngân sách · EAC: dự báo khi làm xong"
  11 = "ATO: giấy phép vận hành · CCB: hội đồng kiểm soát thay đổi · IDIQ: hợp đồng khung · SOW: mô tả công việc · TDL: thư chỉ đạo kỹ thuật · OCIIO: tiền thân của CCIIO · CTO, CIO: lãnh đạo công nghệ"
  13 = "K(n) = n(n − 1)/2: số kênh giữa n đầu mối · Brooks: thêm người vào dự án đang trễ làm trễ thêm · C6: ký hợp đồng hạ tầng sớm 4 tháng"
  14 = "EMV = Σ xác suất × kết quả, chọn phương án EMV lớn nhất · G13–G16: giả định về chi phí và xác suất sập"
  15 = "CBO: Văn phòng Ngân sách Quốc hội · OIG: Văn phòng Tổng Thanh tra Bộ Y tế · FFM: sàn liên bang · SBM: sàn do bang vận hành"
  16 = "GIQ: tạp chí Government Information Quarterly · OIG: Văn phòng Tổng Thanh tra Bộ Y tế"
  17 = "Điểm: trung bình 3 chỉ số đã chuẩn hóa về 0–1 · OIG: Văn phòng Tổng Thanh tra · P(kịp hạn): xác suất xong trước 1/10/2013"
  18 = "RACI: R thực hiện · A chịu trách nhiệm cuối cùng (mỗi dòng một A) · C tham vấn · I thông báo · BCĐ: Ban chỉ đạo · PMO: văn phòng quản lý dự án · CCB: hội đồng kiểm soát thay đổi · CCIIO, OIS: bộ phận chính sách, hệ thống thông tin của CMS"
  19 = "EIDM: tài khoản, xác minh danh tính · Hub: trung chuyển dữ liệu · IRS, SSA: cơ quan thuế, an sinh xã hội · SHOP: sàn cho doanh nghiệp nhỏ · WBS: cấu trúc phân rã công việc · CMS: Trung tâm Medicare và Medicaid"
  20 = "C1–C6: sáu biện pháp đề xuất · Nếu bỏ: xác suất kịp hạn khi bỏ riêng biện pháp đó · P50, P80: 50%, 80% khả năng xong trước ngày này"
  21 = "CPM: phương pháp đường găng · P73, P80: 73%, 80% khả năng xong trước ngày này · BAC: ngân sách cơ sở · A, D, G, H: chọn nền tảng, xây Hub, kiểm thử đầu cuối, bảo mật"
  22 = "SPI(t) = ES/AT, < 1 là chậm · CPI = EV/AC, < 1 là vượt chi · FFM: sàn liên bang"
  23 = "ATO: giấy phép vận hành · EIDM: tài khoản, xác minh danh tính · CCB: hội đồng kiểm soát thay đổi · OIS: văn phòng hệ thống thông tin · R01–R07: mã trong sổ rủi ro, số trong ngoặc là điểm S = P × I"
  24 = "EMV: giá trị tiền tệ kỳ vọng · CPI = EV/AC, < 1 là vượt chi · ATO: giấy phép vận hành · CMS: Trung tâm Medicare và Medicaid"
  25 = "SPI(t) = ES/AT, CPI = EV/AC: < 1 là chậm, vượt chi · G1–G22: giả định của báo cáo"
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
  $tr.Font.Name = $FONT; $tr.Font.Size = 11; $tr.Font.Italic = 0; $tr.Font.Color.RGB = (C '404040')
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