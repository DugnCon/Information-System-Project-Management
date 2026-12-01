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
  $pic.Top = if ($va -eq 'm') { $y + ($h - $th) / 2 } else { $y }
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

$TOTAL = 15
$script:n = 0
function New-Content([string]$title) {
  $s = $frame.Duplicate().Item(1)
  $s.MoveTo($p.Slides.Count - 1)
  $script:n++
  $s.Shapes('Text 1').TextFrame.TextRange.Text = $title
  $s.Shapes('Text 4').TextFrame.TextRange.Text = "$($script:n) / $TOTAL"
  return $s
}

# ---------- slide bìa ----------
$t0 = $p.Slides(1)
$t0.Shapes('Text 5').TextFrame.TextRange.Text = "Phân tích dự án HealthCare.gov theo các lĩnh vực kiến thức quản lý dự án"
$t0.Shapes('Text 6').TextFrame.TextRange.Text = "Báo cáo cuối kỳ môn Quản lý dự án hệ thống thông tin. Nguồn chính: báo cáo tình huống HealthCare.gov của Văn phòng Tổng Thanh tra Bộ Y tế Mỹ (OIG, 2016)"
$t0.Shapes('Text 4').TextFrame.TextRange.Text = "Hà Nội, 12/2026"
Set-Notes $t0 "Em xin giới thiệu đề tài cuối kỳ: phân tích dự án HealthCare.gov theo mười lĩnh vực kiến thức quản lý dự án, sau đó đề xuất cách quản lý lại dự án từ năm 2011."

# ---------- 1. Bối cảnh ----------
$s = New-Content "Bối cảnh dự án và câu hỏi nghiên cứu"
Add-Box $s 32 112 470 380 @{ bullet=$true; size=18; space=10; text=@(
  "ACA ký 23/3/2010:| mỗi bang có sàn bảo hiểm trước 1/1/2014",
  "HealthCare.gov:| sàn liên bang cho 36 bang; CMS phụ trách từ 1/2011",
  "Quy mô:| 60 hợp đồng; 3 khối EIDM, FFM, Data Services Hub",
  "Ra mắt 1/10/2013:| gián đoạn sau 2 giờ, 6 người chọn được gói",
  "1/12/2013| mới ổn định; kỳ 1 vẫn đạt mục tiêu đăng ký",
  "Nguồn:| báo cáo tình huống OIG (2016), số liệu đăng ký ASPE") } | Out-Null
$qs = @("Dự án lệch kế hoạch bao nhiêu về tiến độ, chi phí và kết quả?",
        "Lĩnh vực kiến thức nào góp nhiều nhất vào thất bại?",
        "Nếu quản lý lại từ 2011: kế hoạch gồm gì, khả năng kịp hạn tăng bao nhiêu?")
for ($i = 0; $i -lt 3; $i++) {
  $y = 115 + $i * 100
  Add-Box $s 530 $y 92 84 @{ shape='round'; fill=$NAVY; anchor='m'; align='c'; bold=$true; color='FFFFFF'; size=16; text="Câu hỏi $($i+1)" } | Out-Null
  Add-Box $s 630 $y 298 84 @{ shape='round'; fill=$LIGHT; line=$BORDER; anchor='m'; size=16; text=$qs[$i] } | Out-Null
}
Add-Box $s 530 420 398 52 @{ shape='round'; fill=$GFILL; line=$GLINE; anchor='m'; align='c'; size=16; color=$GTEXT; bold=$true; text="3/2010 – 2/2015 · 10 lĩnh vực PMBOK" } | Out-Null
Set-Notes $s "HealthCare.gov là cổng đăng ký bảo hiểm y tế của sàn liên bang Mỹ, xây để thực thi luật ACA. Ngày ra mắt 1/10/2013 hệ thống gián đoạn sau 2 giờ, ngày đầu chỉ 6 người chọn được gói; đến 1/12/2013 mới ổn định. Em đặt ba câu hỏi: lệch kế hoạch bao nhiêu, lĩnh vực nào gây ra, và nếu quản lý lại thì kịp hạn được bao nhiêu."

# ---------- 2. Dữ liệu và công cụ ----------
$s = New-Content "Dữ liệu và công cụ"
$heads = "Nguồn", "Access: lưu dữ liệu", "Excel: tính toán", "MS Project: lịch"
$bodies = @(
  @("OIG 2016: 70 mốc, 50 phát hiện", "ASPE: số người chọn gói", "Thiếu số liệu: giả định G1–G22, có kiểm tra độ nhạy"),
  @("healthcare_gov.accdb", "18 bảng", "Mỗi dòng có cột nguồn (trang OIG)"),
  @("Kết nối Access, Refresh All", "Solver: nén tiến độ", "XLRisk: Monte Carlo 20.000 lần", "Goal Seek: ngưỡng quyết định"),
  @("Lịch thực tế: 42 công việc, 2 đường cơ sở", "Lịch đề xuất: 3 cổng, đệm 73 ngày"))
for ($i = 0; $i -lt 4; $i++) {
  $x = 32 + $i * 232
  Add-Box $s $x 112 200 46 @{ shape='round'; fill=$NAVY; anchor='m'; align='c'; bold=$true; color='FFFFFF'; size=17; text=$heads[$i] } | Out-Null
  Add-Box $s $x 168 200 200 @{ shape='round'; fill=$LIGHT; line=$BORDER; size=16; space=8; bullet=$true; margin=8; text=$bodies[$i] } | Out-Null
  if ($i -lt 3) { Add-Arrow $s ($x + 203) 135 ($x + 229) 135 | Out-Null }
}
Add-Box $s 32 396 896 52 @{ shape='round'; fill=$GFILL; line=$GLINE; anchor='m'; align='c'; size=16; color=$GTEXT; text="CPM · SPI(t) · EVM · ma trận xác suất – tác động · Monte Carlo · xương cá, Pareto · cây quyết định EMV · số kênh truyền thông" } | Out-Null
Add-Box $s 32 462 896 30 @{ italic=$true; color=$GRAY; size=16; align='c'; text="Sửa một số trong Access → Refresh All → bảng và biểu đồ trong Excel cập nhật theo" } | Out-Null
Set-Notes $s "Số liệu lấy từ báo cáo OIG và các báo cáo đăng ký của ASPE, lưu trong Access, mỗi dòng ghi trang nguồn; chỗ nguồn thiếu thì đặt giả định và kiểm tra độ nhạy. Excel kết nối với Access để tính: Solver cho bài toán nén tiến độ, XLRisk cho Monte Carlo. MS Project giữ lịch thực tế và lịch đề xuất.
Demo: mở Access du-lieu\healthcare_gov.accdb (18 bảng, cột nguồn), rồi mở excel\1-du-an-cua-ho.xlsx, sửa một ngày trong Access và bấm Data > Refresh All."

# ---------- 3. Hồ sơ 9 sản phẩm ----------
$s = New-Content "Hồ sơ dự án: 9 sản phẩm dựng lại từ OIG"
$cards = @(
  @("Điều lệ dự án", "Ô chủ dự án: trống"),
  @("Các bên liên quan", "16 bên, 10 cần quản lý chặt"),
  @("WBS", "8 nhóm, 34 gói việc"),
  @("Lịch, Gantt", "42 công việc, 2 đường cơ sở"),
  @("Đường cơ sở chi phí", "464 triệu USD, không dự phòng"),
  @("Nguồn lực", "51 → 111 người trong 2 tháng"),
  @("Sổ đăng ký rủi ro", "16 rủi ro, 9 mức cao"),
  @("Ma trận truyền thông", "9 luồng, thực tế đứt gãy"),
  @("Bảng điều khiển", "7 chỉ số, đều là chỉ số trễ"))
for ($i = 0; $i -lt 9; $i++) {
  $cx = 32 + ($i % 3) * 168; $cy = 108 + [Math]::Floor($i / 3) * 132
  Add-Box $s $cx $cy 152 118 @{ shape='round'; fill=$LIGHT; line=$BORDER; anchor='m'; align='c'; margin=6; text=@(@{t=$cards[$i][0]; bold=$true; color=$NAVY; size=17}, @{t=$cards[$i][1]; size=16}); space=6 } | Out-Null
}
Add-Pic $s "dashboard.png" 548 100 380 372 | Out-Null
Add-Box $s 548 478 380 24 @{ italic=$true; color=$GRAY; size=12; align='c'; text="Bảng điều khiển dự án (Excel)" } | Out-Null
Set-Notes $s "CMS không công bố sản phẩm quản lý dự án nào, nên em dựng lại chín sản phẩm từ dữ kiện có nguồn trong OIG. Mỗi sản phẩm cho thấy một chỗ thiếu: điều lệ không có chủ dự án, ngân sách không có dự phòng, bảng điều khiển chỉ có chỉ số trễ. Lịch 42 công việc nằm trong MS Project."

# ---------- 4. Tiến độ ----------
$s = New-Content "Tiến độ: ra mắt đúng ngày, mốc thực chất trễ"
Add-Pic $s "msp_tracking_gantt.png" 32 100 520 405 | Out-Null
Add-Pic $s "spi_t_moc.png" 572 104 356 190 | Out-Null
$rows = @(@("1,0", "SPI(t) nếu chỉ xét ngày ra mắt"), @("0,92", "Website ổn định, trễ 61 ngày"), @("0,64 · 0,63", "SHOP · kiểm thử đầu cuối"), @("410 ngày", "SHOP trễ so với kế hoạch"))
for ($i = 0; $i -lt 4; $i++) {
  $y = 300 + $i * 51
  Add-Box $s 572 $y 128 44 @{ shape='round'; fill=$LIGHT; line=$BORDER; anchor='m'; align='c'; bold=$true; color=$NAVY; size=20; text=$rows[$i][0] } | Out-Null
  Add-Box $s 708 $y 220 44 @{ anchor='m'; size=16; text=$rows[$i][1] } | Out-Null
}
Set-Notes $s "Nếu chỉ nhìn ngày ra mắt đã dời thì dự án đúng hạn, SPI(t) bằng 1. Nhưng các mốc cho thấy hệ thống dùng được thì trễ: website ổn định đạt 0,92, SHOP và kiểm thử đầu cuối chỉ 0,64 và 0,63. Dự án giữ ngày ra mắt bằng cách cắt phạm vi, bỏ kiểm thử đầu cuối và dùng ATO tạm.
Demo: mở MS Project quan-ly-du-an\healthcare_gov.mpp, View > Tracking Gantt; rồi excel\1-du-an-cua-ho.xlsx, sheet A16_SPIt."

# ---------- 5. Monte Carlo kế hoạch gốc ----------
$s = New-Content "Monte Carlo kế hoạch gốc: gần như không thể kịp hạn"
Add-Pic $s "mc_goc_phan_bo.png" 32 100 440 236 | Out-Null
Add-Pic $s "mc_do_nhay_tornado.png" 488 100 440 236 | Out-Null
$st = @(@("< 0,01%", "kịp hạn 1/10/2013"), @("6/4/2014", "P50 sẵn sàng"), @("20/5/2014", "P80 sẵn sàng"), @("ρ = 0,71", "kiểm thử G nhạy nhất"))
for ($i = 0; $i -lt 4; $i++) { Add-Stat $s (32 + $i * 228) 352 212 100 $st[$i][0] $st[$i][1] 26 | Out-Null }
Add-Box $s 32 464 896 36 @{ italic=$true; color=$GRAY; size=14; align='c'; text="20.000 lần lặp · 9 hoạt động ước lượng ba điểm + 3 sự kiện rủi ro · CPM cho 14/1/2014, sớm hơn P50 gần 3 tháng" } | Out-Null
Set-Notes $s "Em gộp giai đoạn xây dựng thành 9 hoạt động, ước lượng ba điểm và thêm 3 sự kiện rủi ro từ sổ đăng ký, chạy 20.000 lần. Không lần nào kịp 1/10/2013; P50 là 6/4/2014, gần với ngày FFM có ATO đầy đủ trên thực tế. Kiểm thử đầu cuối là hoạt động nhạy nhất vì luôn nằm trên đường găng.
Demo: excel\1-du-an-cua-ho.xlsx, sheet A18_MonteCarloGoc; có thể chạy lại bằng XLRisk ở excel\2-phuong-an-cua-minh.xlsx, sheet B5_XLRisk_DonGian (1.000 lần lặp, Simulate, đầu ra Kịp hạn gốc)."

# ---------- 6. Chi phí và mua sắm ----------
$s = New-Content "Chi phí và mua sắm: 6 hợp đồng tăng 77,6%"
Add-Pic $s "chi_phi_hop_dong.png" 32 100 470 270 | Out-Null
Add-Box $s 32 384 470 120 @{ bullet=$true; size=16; space=6; text=@(
  "Mua sắm:| không có chiến lược; FFM chỉ 1 đề xuất đạt",
  "Chỉ định MarkLogic| dù CGI đã cảnh báo",
  "Thêm việc sai thẩm quyền:| vượt 28 triệu USD") } | Out-Null
Add-Pic $s "evm_duong_s.png" 525 100 403 222 | Out-Null
$st = @(@("0,28", "CPI FFM"), @("0,38", "CPI Hub"), @("0,56", "CPI 6 hợp đồng"), @("0,48", "CPI ngày ra mắt"), @("0,67", "SPI ngày ra mắt"), @("−360", "VAC (triệu USD)"))
for ($i = 0; $i -lt 6; $i++) { Add-Stat $s (525 + ($i % 3) * 137) (334 + [Math]::Floor($i / 3) * 86) 129 78 $st[$i][0] $st[$i][1] 22 | Out-Null }
Set-Notes $s "Giá trị 6 hợp đồng chính tăng từ 464 lên 824 triệu USD, CPI hàm ý 0,56; riêng FFM tăng từ 58 lên 207 triệu USD. Tại ngày ra mắt, với giả định về EV và AC, CPI 0,48 và SPI 0,67, kết luận không đổi trong cả 18 tổ hợp độ nhạy. Về mua sắm, CMS không có chiến lược, chỉ định nền tảng dù nhà thầu đã cảnh báo."

# ---------- 7. Nguyên nhân gốc ----------
$s = New-Content "Nguyên nhân gốc: xương cá và Pareto"
Add-Pic $s "xuong_ca.png" 32 98 352 408 | Out-Null
Add-Pic $s "pareto_nguyen_nhan.png" 404 100 524 252 | Out-Null
Add-Box $s 404 358 524 26 @{ size=16; align='c'; text="Chất lượng| 11/50 (22%) · 6/10 lĩnh vực mới đủ 80%" } | Out-Null
$why = "Không kiểm thử đầu cuối", "Thành phần đến muộn", "Yêu cầu chốt 6/2013", "Không ai ký duyệt yêu cầu", "Không có chủ dự án"
for ($i = 0; $i -lt 5; $i++) {
  $x = 404 + $i * 107
  $last = ($i -eq 4)
  Add-Box $s $x 400 93 92 @{ shape='round'; fill=$(if ($last) { $NAVY } else { $LIGHT }); line=$(if ($last) { $null } else { $BORDER }); anchor='m'; align='c'; size=15; bold=$last; color=$(if ($last) { 'FFFFFF' } else { $TEXT }); margin=4; text=$why[$i] } | Out-Null
  if ($i -lt 4) { Add-Arrow $s ($x + 94) 446 ($x + 106) 446 | Out-Null }
}
Set-Notes $s "Em mã hóa 50 phát hiện của OIG theo nhóm nguyên nhân và theo lĩnh vực kiến thức. Chất lượng có nhiều phát hiện nhất, nhưng phải gộp 6 lĩnh vực mới đủ 80%, nên nguyên nhân dàn trải. Hỏi tại sao năm lần từ việc không kiểm thử đầu cuối thì dừng ở chỗ không có chủ dự án, trùng với kết luận chính của OIG."

# ---------- 8. Nguồn lực và truyền thông ----------
$s = New-Content "Nguồn lực và truyền thông: thêm người muộn"
Add-Pic $s "kenh_truyen_thong.png" 32 100 470 236 | Out-Null
Add-Box $s 32 352 470 150 @{ bullet=$true; size=17; space=8; text=@(
  "Cuối 7/2013| thêm 60 người: 51 → 111 (+117%)",
  "Số kênh| 1.275 → 6.105, gấp 4,8 lần",
  "12 đầu mối chính:| 66 kênh, không ai tổng hợp") } | Out-Null
Add-Box $s 525 104 403 30 @{ bold=$true; color=$NAVY; size=17; text="Nén tiến độ bằng Solver (hạn 1/10/2013)" } | Out-Null
$d = @(@("Kịch bản", "Kết quả"), @("Thêm 60 người, lý tưởng", "Trễ 15 ngày"), @("Thêm 60 người, hiệu ứng Brooks", "Trễ 58 ngày"), @("Brooks + gối đầu", "Trễ 45 ngày"), @("Nén từ đầu + hạ tầng sớm", "Kịp: 24/8/2013"))
Add-Tbl $s 525 140 @(263, 140) 42 $d 16 @(5) @{ center=@(2) } | Out-Null
Add-Box $s 525 366 403 92 @{ shape='round'; fill=$GFILL; line=$GLINE; anchor='m'; align='c'; color=$GTEXT; text=@(@{t="22/2/2013"; size=24; bold=$true}, @{t="lần thêm người muộn nhất còn kịp hạn"; size=16}) } | Out-Null
Set-Notes $s "Cuối 7/2013 CMS điều thêm 60 người: số người tăng 117% nhưng số kênh trao đổi tăng 4,8 lần. Em giải bài toán nén tiến độ bằng Solver: kể cả coi người mới làm việc ngay như người cũ vẫn trễ 15 ngày; tính hiệu ứng Brooks thì trễ 58 ngày. Muốn kịp thì phải thêm người trước khoảng 22/2/2013, sớm hơn thực tế 5 tháng."

# ---------- 9. Quyết định ra mắt ----------
$s = New-Content "Quyết định ra mắt: cây quyết định EMV"
Add-Pic $s "cay_quyet_dinh.png" 32 100 560 372 | Out-Null
Add-Box $s 32 478 560 24 @{ italic=$true; color=$GRAY; size=12; align='c'; text="Triệu USD; xác suất sập khi ra mắt đầy đủ 0,8 (giả định G13–G16)" } | Out-Null
$opts = @(@("(a) Ra mắt đầy đủ", "−221", 'FBE5E8', 'E8A0AA', $RED), @("(b) Mở dần theo nhóm", "−69", $GFILL, $GLINE, $GTEXT), @("(c) Lùi 2 tháng", "−180", $LIGHT, $BORDER, $NAVY))
for ($i = 0; $i -lt 3; $i++) {
  $y = 106 + $i * 78
  Add-Box $s 612 $y 316 68 @{ shape='round'; fill=$opts[$i][2]; line=$opts[$i][3]; anchor='m'; margin=10; text=@(@{t=$opts[$i][0]; size=16; bold=$true}, @{t=("EMV " + $opts[$i][1]); size=22; bold=$true; color=$opts[$i][4]}) } | Out-Null
}
Add-Box $s 612 352 316 140 @{ bullet=$true; size=16; space=6; text=@(
  "(a) chỉ hơn (b)| khi xác suất sập dưới khoảng 7%",
  "Kiểm thử tải| 5 ngày trước ra mắt: không đạt",
  "Kỳ 2:| CMS đã mở dần App 2.0") } | Out-Null
Set-Notes $s "Tháng 8–9/2013 CMS có ba lựa chọn: ra mắt đầy đủ, mở dần theo nhóm người dùng, hoặc lùi 2 tháng vì luật chỉ yêu cầu bảo hiểm có hiệu lực từ 1/1/2014. Với xác suất sập 0,8, ra mắt đầy đủ có EMV kém nhất, âm 221 triệu USD. Phương án này chỉ tốt hơn khi xác suất sập dưới khoảng 7%, trong khi kiểm thử tải 5 ngày trước đó đã không đạt."

# ---------- 10. Tổng hợp 10 lĩnh vực ----------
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
Add-Tbl $s 32 106 @(62, 200, 80, 218) 36 $d 16 @(2, 3, 4) @{ center=@(1, 3) } | Out-Null
Add-Stat $s 620 106 308 92 "9/10" "lĩnh vực không đạt" 30 | Out-Null
Add-Pic $s "dang_ky_theo_thoi_gian.png" 620 212 308 180 | Out-Null
Add-Box $s 620 400 308 100 @{ shape='round'; fill=$GFILL; line=$GLINE; size=16; color=$GTEXT; margin=8; anchor='m'; text=@("Kết quả: đạt mục tiêu đăng ký kỳ 1", "5,4 triệu người chọn gói qua sàn liên bang; tốc độ ×17,1 sau 1/12/2013") } | Out-Null
Set-Notes $s "Điểm tổng hợp lấy trung bình ba chỉ số: số phát hiện OIG, tổng điểm rủi ro, và mức giảm xác suất kịp hạn khi bỏ biện pháp của lĩnh vực đó. Chín trên mười lĩnh vực không đạt; ba lĩnh vực đầu giữ nguyên thứ hạng khi đổi cách tính. Tích hợp và Phạm vi là nguyên nhân gốc, Chất lượng là nơi lỗi biểu hiện. Dù vậy, theo OIG dự án vẫn đạt mục tiêu đăng ký kỳ 1."

# ---------- 11. Phương án: điều hành, RACI, phạm vi ----------
$s = New-Content "Phương án (1): điều hành, RACI, phạm vi hai đợt"
Add-Box $s 112 106 260 40 @{ shape='round'; fill=$NAVY; anchor='m'; align='c'; bold=$true; color='FFFFFF'; size=16; text="Ban chỉ đạo: quyết định Cổng 3" } | Out-Null
Add-Box $s 112 172 260 40 @{ shape='round'; fill=$NAVY; anchor='m'; align='c'; bold=$true; color='FFFFFF'; size=16; text="Chủ dự án, từ 30/9/2011" } | Out-Null
Add-Line $s 242 146 242 172 $ARROW 1.5 | Out-Null
Add-Line $s 242 212 242 226 $ARROW 1.5 | Out-Null
Add-Line $s 97 226 387 226 $ARROW 1.5 | Out-Null
$sub = @("PMO: lịch, EVM, rủi ro", "Đơn vị tích hợp: ký cùng FFM, Hub", "CCB: 2 tuần/lần, không hủy")
for ($i = 0; $i -lt 3; $i++) {
  $x = 32 + $i * 145
  Add-Line $s ($x + 65) 226 ($x + 65) 238 $ARROW 1.5 | Out-Null
  Add-Box $s $x 238 130 70 @{ shape='round'; fill=$LIGHT; line=$BORDER; anchor='m'; align='c'; size=15; margin=4; text=$sub[$i] } | Out-Null
}
Add-Box $s 32 320 420 34 @{ shape='round'; fill=$GFILL; line=$GLINE; anchor='m'; align='c'; size=15; color=$GTEXT; text="Đánh giá độc lập: báo cáo thẳng lên Ban chỉ đạo" } | Out-Null
Add-Box $s 32 368 420 30 @{ bold=$true; color=$NAVY; size=17; text="RACI: mỗi quyết định đúng một A" } | Out-Null
Add-Box $s 32 400 420 104 @{ size=16; space=4; bullet=$true; text=@("Chốt phạm vi đợt 1 →| A: Chủ dự án", "Kiểm thử đầu cuối →| A: Đơn vị tích hợp", "Ra mắt hay dừng →| A: Ban chỉ đạo") } | Out-Null
Add-Box $s 480 106 448 34 @{ shape='round'; fill=$NAVY; anchor='m'; bold=$true; color='FFFFFF'; size=16; margin=10; text="Đợt 1 (1/10/2013): qua Cổng 3, mở dần theo nhóm" } | Out-Null
Add-Box $s 480 144 448 118 @{ shape='round'; fill=$LIGHT; line=$BORDER; size=16; bullet=$true; space=3; margin=10; text=@("Tạo tài khoản, xác minh danh tính", "Xác định điều kiện, đăng ký cá nhân", "Xem, chọn gói; gửi giao dịch cho nhà bảo hiểm", "Hub kết nối IRS, SSA, Medicaid bang") } | Out-Null
Add-Box $s 480 280 448 34 @{ shape='round'; fill=$NAVY; anchor='m'; bold=$true; color='FFFFFF'; size=16; margin=10; text="Đợt 2 (sau ra mắt): cổng chất lượng riêng" } | Out-Null
Add-Box $s 480 318 448 92 @{ shape='round'; fill=$LIGHT; line=$BORDER; size=16; bullet=$true; space=3; margin=10; text=@("SHOP; bản tiếng Tây Ban Nha", "Xem gói không cần tài khoản", "Quản lý tài chính tự động") } | Out-Null
Add-Box $s 480 424 448 44 @{ italic=$true; color=$GRAY; size=16; text="Chốt tại Cổng 1 (9/2012), thay vì cắt trong 6 tuần cuối" } | Out-Null
Set-Notes $s "Em đặt mình vào vị trí chủ dự án ngày 30/9/2011, cùng hạn và cùng ngân sách ban đầu. Việc đầu tiên là cơ cấu điều hành: một chủ dự án được công bố, đơn vị tích hợp ký cùng ngày với FFM và Hub, CCB họp đều; ma trận RACI bảo đảm mỗi quyết định chỉ có một người chịu trách nhiệm cuối cùng. Phạm vi chia hai đợt và chốt từ 9/2012: những phần thực tế đã phải hoãn được đưa sang đợt 2 ngay từ đầu."

# ---------- 12. Lịch đề xuất + Monte Carlo ----------
$s = New-Content "Phương án (2): lịch MS Project và Monte Carlo"
Add-Pic $s "msp_ke_hoach_de_xuat.png" 32 100 564 266 | Out-Null
$cs = @("C1 Chủ dự án, khóa yêu cầu", "C2 Đơn vị tích hợp từ đầu", "C3 Kiểm thử liên tục", "C4 Ra mắt hai đợt", "C5 Thử nghiệm nền tảng", "C6 Hạ tầng sớm 4 tháng")
for ($i = 0; $i -lt 6; $i++) {
  $k = $cs[$i].IndexOf(' ')
  Add-Box $s (32 + ($i % 3) * 192) (380 + [Math]::Floor($i / 3) * 64) 180 56 @{ shape='round'; fill=$LIGHT; line=$BORDER; anchor='m'; align='c'; size=15; margin=4; text=($cs[$i].Substring(0, $k) + "|" + $cs[$i].Substring($k)) } | Out-Null
}
Add-Pic $s "monte_carlo_tien_do.png" 612 100 316 236 0.5 0 | Out-Null
Add-Box $s 612 344 316 62 @{ shape='round'; fill=$GFILL; line=$GLINE; anchor='m'; align='c'; color=$GTEXT; text=@(@{t="< 0,01% → 73,4%"; size=24; bold=$true}, @{t="xác suất sẵn sàng trước 1/10/2013"; size=15}) } | Out-Null
Add-Box $s 612 414 316 92 @{ size=16; space=3; bullet=$true; text=@("Kết thúc 20/7/2013,| đệm 73 ngày", "P50 31/8/2013 · P80 12/10/2013", "Độ nhạy: 5–98%") } | Out-Null
Set-Notes $s "Sáu biện pháp lấy từ bài học của OIG được đưa vào lịch MS Project: đường găng A, D, Cổng 2, G, H, kết thúc 20/7/2013 và còn 73 ngày đệm trước ra mắt. Monte Carlo cho xác suất kịp hạn tăng từ gần 0 lên 73,4%. Không biện pháp đơn lẻ nào đủ, áp riêng từng cái vẫn dưới 1%; bỏ C4 thì giảm mạnh nhất, còn 9,1%.
Demo: mở quan-ly-du-an\ke_hoach_de_xuat.mpp, Format > Critical Tasks; rồi excel\2-phuong-an-cua-minh.xlsx, sheet B5_XLRisk_DonGian, đặt 1.000 lần lặp, Simulate, xem đầu ra Kịp hạn đề xuất (khoảng 0,73)."

# ---------- 13. Ngân sách, ngưỡng, cổng ----------
$s = New-Content "Phương án (3): dự phòng, ngưỡng cảnh báo, cổng"
Add-Box $s 32 104 330 28 @{ bold=$true; color=$NAVY; size=17; text="Ngân sách 6 hợp đồng (triệu USD)" } | Out-Null
$d = @(@("Khoản mục", "Giá trị"), @("Đường cơ sở", "464,0"), @("Dự phòng rủi ro (CPM → P80)", "42,7"), @("Dự phòng quản lý (5%)", "23,2"), @("Ngân sách đề xuất", "529,9"), @("Thực tế đầu 2014", "824,0"))
$tb = Add-Tbl $s 32 136 @(240, 90) 36 $d 16 @(5) @{ center=@(2) }
$tb.Table.Cell(5, 1).Shape.TextFrame.TextRange.Font.Bold = -1; $tb.Table.Cell(5, 2).Shape.TextFrame.TextRange.Font.Bold = -1
Add-Box $s 392 104 536 28 @{ bold=$true; color=$NAVY; size=17; text="Ngưỡng SPI(t), CPI của PMO" } | Out-Null
$lv = @(@("≥ 0,95", "Xanh", 'E2EFDA', 'A9D08E', '375623'), @("0,90–0,95", "Vàng: chủ dự án xử lý", 'FFF2CC', 'E6C35C', '7F6000'), @("< 0,90", "Đỏ: báo Ban chỉ đạo trong tuần", 'FBE5E8', 'E8A0AA', $RED))
for ($i = 0; $i -lt 3; $i++) {
  Add-Box $s 392 (138 + $i * 44) 536 38 @{ shape='round'; fill=$lv[$i][2]; line=$lv[$i][3]; anchor='m'; size=16; color=$lv[$i][4]; margin=10; text=("{0}|   {1}" -f $lv[$i][0], $lv[$i][1]) } | Out-Null
}
Add-Box $s 392 276 536 74 @{ shape='round'; fill=$NAVY; anchor='m'; align='c'; color='FFFFFF'; text=@(@{t="19/2/2013: báo đỏ, 223 ngày trước ra mắt"; size=22; bold=$true}, @{t="mốc khóa yêu cầu, tính trên số liệu thực tế"; size=16}) } | Out-Null
$g = @(@("Cổng 1 · cuối 9/2012", "Chốt phạm vi, ưu tiên đợt 1"), @("Cổng 2 · 30/5/2013", "Đủ thành phần, môi trường kiểm thử"), @("Cổng 3 · 3/9/2013", "P(sập) > 7% → mở dần hoặc lùi hạn"))
Add-Line $s 32 395 928 395 $ARROW 2 | Out-Null
for ($i = 0; $i -lt 3; $i++) {
  $x = 32 + $i * 308
  $dm = $s.Shapes.AddShape(4, $x + 134, 386, 18, 18); $dm.Fill.ForeColor.RGB = (C $NAVY); $dm.Line.Visible = 0
  Add-Box $s $x 412 280 88 @{ shape='round'; fill=$LIGHT; line=$BORDER; anchor='m'; align='c'; margin=6; text=@(@{t=$g[$i][0]; bold=$true; color=$NAVY; size=17}, @{t=$g[$i][1]; size=16}) } | Out-Null
}
Set-Notes $s "Ngân sách đề xuất 529,9 triệu USD: dự phòng rủi ro tính từ khoảng cách giữa ngày kết thúc theo CPM và P80, cộng dự phòng quản lý 5%. PMO theo dõi SPI(t) với ngưỡng vàng 0,95, đỏ 0,90; áp lên số liệu thật thì mốc khóa yêu cầu đã báo đỏ từ 19/2/2013, 223 ngày trước ra mắt, đủ sớm để giảm phạm vi hoặc lùi hạn. Ba cổng có tiêu chí đo được; ở Cổng 3, nếu xác suất sập ước lượng trên khoảng 7% thì mở dần hoặc lùi hạn.
Demo: excel\2-phuong-an-cua-minh.xlsx, các sheet dự phòng (B16), ngưỡng SPI(t) (B17) và Goal Seek ở sheet quyết định Cổng 3 (B20)."

# ---------- 14. So sánh ----------
$s = New-Content "So sánh kế hoạch gốc và kế hoạch đề xuất"
$d = @(@("Chỉ số", "Kế hoạch gốc (thực tế)", "Kế hoạch đề xuất"),
  @("P(sẵn sàng trước 1/10/2013)", "< 0,01%", "73,4% (độ nhạy 5–98%)"),
  @("P50 / P80 sẵn sàng", "6/4/2014 / 20/5/2014", "31/8/2013 / 12/10/2013"),
  @("Kết thúc theo CPM", "14/1/2014, không có đệm", "20/7/2013, đệm 73 ngày"),
  @("Phạm vi ngày ra mắt", "Cắt trong 6 tuần cuối", "Chốt hai đợt từ 9/2012"),
  @("Ngân sách (triệu USD)", "464, không nêu dự phòng; thực tế 824", "529,9 gồm dự phòng"),
  @("Báo động tiến độ sớm nhất", "Không có ngưỡng chính thức", "19/2/2013"),
  @("Kênh giữa 12 đầu mối", "66, không ai tổng hợp", "22, qua đơn vị tích hợp"),
  @("Quyết định ra mắt", "Ra mắt đầy đủ, EMV −221", "Theo Cổng 3, mở dần, EMV −69"))
Add-Tbl $s 32 106 @(260, 318, 318) 40 $d 16 @() @{ boldCol=1 } | Out-Null
Add-Box $s 32 474 896 28 @{ italic=$true; color=$GRAY; size=14; text="Chi phí của các biện pháp chưa tính: đáng làm nếu tổng nhỏ hơn 294,1 triệu USD (824 − 529,9)" } | Out-Null
Set-Notes $s "Bảng đặt hai kế hoạch cạnh nhau theo các chỉ số định lượng. Con số 73,4% phụ thuộc giả định về hiệu quả biện pháp, nên điều chắc chắn hơn là thứ tự giữa hai kế hoạch. Kế hoạch đề xuất lập khi đã biết kết quả và chưa tính chi phí biện pháp; chúng đáng làm nếu tổng chi phí nhỏ hơn 294,1 triệu USD."

# ---------- 15. Kết luận ----------
$s = New-Content "Kết luận"
$ans = @(
  "Ra mắt đúng ngày chỉ về hình thức: SPI(t) 0,63–0,92; 6 hợp đồng +77,6% (CPI 0,56); kế hoạch gốc < 0,01% kịp hạn. Kỳ 1 vẫn đạt: 5,4 triệu người chọn gói.",
  "9/10 lĩnh vực không đạt. Gốc: Tích hợp, Phạm vi; biểu hiện: Chất lượng; lộ ra: Tiến độ, Chi phí.",
  "Chủ dự án và đơn vị tích hợp từ 30/9/2011, phạm vi hai đợt, đệm 73 ngày, 529,9 triệu USD, 3 cổng: kịp hạn từ gần 0 lên 73,4%; báo đỏ từ 19/2/2013.")
for ($i = 0; $i -lt 3; $i++) {
  $y = 108 + $i * 92
  Add-Box $s 32 $y 110 80 @{ shape='round'; fill=$NAVY; anchor='m'; align='c'; bold=$true; color='FFFFFF'; size=16; text="Câu hỏi $($i+1)" } | Out-Null
  Add-Box $s 152 $y 776 80 @{ shape='round'; fill=$LIGHT; line=$BORDER; anchor='m'; size=17; margin=10; text=$ans[$i] } | Out-Null
}
Add-Box $s 32 386 896 62 @{ shape='round'; fill=$GFILL; line=$GLINE; anchor='m'; align='c'; size=18; bold=$true; color=$GTEXT; text="Bài học: đo tiến độ bằng mốc thực chất, không bằng ngày ra mắt; chỉ định người chịu trách nhiệm tích hợp ngay từ đầu" } | Out-Null
Add-Box $s 32 458 896 44 @{ italic=$true; color=$GRAY; size=14; text="Hạn chế: không có tài liệu nội bộ, nhiều số là giả định G1–G22 đã kiểm tra độ nhạy; kế hoạch đề xuất lập khi đã biết kết quả. Hướng tiếp: áp dụng cho dự án hệ thống thông tin công ở Việt Nam." } | Out-Null
Set-Notes $s "Trả lời ba câu hỏi: dự án lệch kế hoạch lớn dù ra mắt đúng ngày đã dời; nguyên nhân gốc nằm ở Tích hợp và Phạm vi; kế hoạch đề xuất đưa xác suất kịp hạn từ gần 0 lên khoảng 73%. Các nguyên nhân này khớp với bài báo của Anthopoulos và cộng sự (2016) và đã được mô tả trong văn liệu trước năm 2013. Bài học chính là đo tiến độ bằng mốc thực chất và có người chịu trách nhiệm tích hợp từ đầu."

# ---------- slide cảm ơn ----------
$frame.Delete()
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
