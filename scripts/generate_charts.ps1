Add-Type -AssemblyName System.Drawing

$outDir = "C:\Users\harsh\Documents\TP\Mit\portfolio_staging\13-zepto-quick-commerce-sales-sla-analytics\assets\charts"
New-Item -ItemType Directory -Force -Path $outDir | Out-Null

function New-Canvas {
    param([int]$W = 1280, [int]$H = 720)
    $bmp = New-Object System.Drawing.Bitmap($W, $H)
    $g = [System.Drawing.Graphics]::FromImage($bmp)
    $g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
    $g.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::ClearTypeGridFit
    $g.Clear([System.Drawing.Color]::White)
    return @{ Bmp = $bmp; G = $g }
}

$fontTitle    = New-Object System.Drawing.Font("Segoe UI", 20, [System.Drawing.FontStyle]::Bold)
$fontSubtitle = New-Object System.Drawing.Font("Segoe UI", 11, [System.Drawing.FontStyle]::Regular)
$fontAxis     = New-Object System.Drawing.Font("Segoe UI", 10, [System.Drawing.FontStyle]::Bold)
$fontLabel    = New-Object System.Drawing.Font("Segoe UI", 9.5, [System.Drawing.FontStyle]::Regular)
$fontVal      = New-Object System.Drawing.Font("Segoe UI", 9.5, [System.Drawing.FontStyle]::Bold)
$fontFoot     = New-Object System.Drawing.Font("Segoe UI", 8.5, [System.Drawing.FontStyle]::Italic)

$brushPurple = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(109, 40, 217))
$brushTeal   = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(13, 148, 136))
$brushRed    = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(220, 38, 38))
$brushAmber  = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(217, 119, 6))
$brushDark   = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(15, 23, 42))
$brushMuted  = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(71, 85, 105))
$brushCard   = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(248, 250, 252))

$penGrid = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(226, 232, 240), 1)
$penAxis = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(100, 116, 139), 1.5)
$sfCenter = New-Object System.Drawing.StringFormat; $sfCenter.Alignment = [System.Drawing.StringAlignment]::Center
$sfRight  = New-Object System.Drawing.StringFormat; $sfRight.Alignment  = [System.Drawing.StringAlignment]::Far

# ==============================================================================
# CHART 1: Revenue by Product Category (Pareto Concentration)
# ==============================================================================
$c = New-Canvas; $g = $c.G
$g.DrawString('Zepto Quick-Commerce: Revenue by Product Category (Rs 5.01M)', $fontTitle, $brushDark, 60, 28)
$g.DrawString('Top 3 categories (Grocery Rs 1.48M, Personal Care Rs 1.25M, Beverages Rs 1.02M) generate 75.0% of total sales', $fontSubtitle, $brushMuted, 60, 64)

$left = 110; $top = 135; $right = 1210; $bottom = 605; $plotW = $right - $left; $plotH = $bottom - $top
$maxY = 1600000.0
for ($v = 0; $v -le 1600000; $v += 400000) {
    $y = $bottom - ($v / $maxY) * $plotH
    $g.DrawLine($penGrid, $left, $y, $right, $y)
    $g.DrawString(("Rs {0:F1}L" -f ($v / 100000.0)), $fontLabel, $brushMuted, $left - 10, $y - 8, $sfRight)
}
$g.DrawLine($penAxis, $left, $bottom, $right, $bottom); $g.DrawLine($penAxis, $left, $top, $left, $bottom)

$cats = @(
    @('Grocery',       1481783, $brushPurple),
    @('Personal Care', 1253595, $brushPurple),
    @('Beverages',     1023266, $brushPurple),
    @('Snacks',        461932,  $brushTeal),
    @('Dairy',         384661,  $brushTeal),
    @('Health',        180600,  $brushMuted),
    @('Fruits',        135900,  $brushMuted),
    @('Electronics',   71500,   $brushMuted),
    @('Vegetables',    20930,   $brushMuted)
)
$slot = $plotW / $cats.Count
for ($i = 0; $i -lt $cats.Count; $i++) {
    $cx = $left + ($i + 0.5) * $slot
    $bh = ([double]$cats[$i][1] / $maxY) * $plotH
    $g.FillRectangle($cats[$i][2], [float]($cx - 34), [float]($bottom - $bh), [float]68, [float]$bh)
    $g.DrawString(("{0:F1}L" -f ([double]$cats[$i][1] / 100000.0)), $fontVal, $cats[$i][2], [float]$cx, [float]($bottom - $bh - 22), $sfCenter)
    $g.DrawString($cats[$i][0], $fontLabel, $brushDark, [float]$cx, $bottom + 14, $sfCenter)
}
$g.DrawString('Source: Zepto Quick-Commerce 6-Table Analysis (10,000 Orders across 100 Zepto Hubs).', $fontFoot, $brushMuted, 60, 680)
$c.Bmp.Save((Join-Path $outDir "01_category_revenue_pareto.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $c.Bmp.Dispose()

# ==============================================================================
# CHART 2: Day-of-Week Sales Trend (Mid-Week Peak)
# ==============================================================================
$c = New-Canvas; $g = $c.G
$g.DrawString('Day-of-Week Quick-Commerce Demand Pattern (Mid-Week Peak)', $fontTitle, $brushDark, 60, 28)
$g.DrawString('Sales peak on Wednesday (Rs 7.92L) and Thursday (Rs 7.92L) — +27.1% above Saturday trough (Rs 6.23L)', $fontSubtitle, $brushMuted, 60, 64)

$maxY = 900000.0
for ($v = 0; $v -le 900000; $v += 300000) {
    $y = $bottom - ($v / $maxY) * $plotH
    $g.DrawLine($penGrid, $left, $y, $right, $y)
    $g.DrawString(("Rs {0:F1}L" -f ($v / 100000.0)), $fontLabel, $brushMuted, $left - 10, $y - 8, $sfRight)
}
$g.DrawLine($penAxis, $left, $bottom, $right, $bottom); $g.DrawLine($penAxis, $left, $top, $left, $bottom)

$dows = @(
    @('Sunday',    670359, $brushMuted),
    @('Monday',    683797, $brushMuted),
    @('Tuesday',   743042, $brushTeal),
    @('Wednesday', 791819, $brushPurple),
    @('Thursday',  791845, $brushPurple),
    @('Friday',    710226, $brushTeal),
    @('Saturday',  623079, $brushAmber)
)
$slot = $plotW / $dows.Count
for ($i = 0; $i -lt $dows.Count; $i++) {
    $cx = $left + ($i + 0.5) * $slot
    $bh = ([double]$dows[$i][1] / $maxY) * $plotH
    $g.FillRectangle($dows[$i][2], [float]($cx - 42), [float]($bottom - $bh), [float]84, [float]$bh)
    $g.DrawString(("Rs {0:F2}L" -f ([double]$dows[$i][1] / 100000.0)), $fontVal, $dows[$i][2], [float]$cx, [float]($bottom - $bh - 22), $sfCenter)
    $g.DrawString($dows[$i][0], $fontAxis, $brushDark, [float]$cx, $bottom + 14, $sfCenter)
}
$g.DrawString('Insight: Align dark-store rider rosters and mid-week replenishment toward Wed/Thu demand peaks.', $fontFoot, $brushMuted, 60, 680)
$c.Bmp.Save((Join-Path $outDir "02_day_of_week_sales_trend.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $c.Bmp.Dispose()

# ==============================================================================
# CHART 3: Delivery SLA Breach & Radius-Capping Recovery
# ==============================================================================
$c = New-Canvas; $g = $c.G
$g.DrawString('Delivery SLA Diagnosis: 79.9% Late Breach & Radius-Cap Fix', $fontTitle, $brushDark, 60, 28)
$g.DrawString('Uncapped 1-10 km dispatches overwhelm 15-min SLAs; capping radius at 3.5 km recovers On-Time SLA from 20.1% to 92.0%', $fontSubtitle, $brushMuted, 60, 64)

$left = 110; $top = 135; $right = 680; $bottom = 605; $plotW = $right - $left; $plotH = $bottom - $top
for ($v = 0; $v -le 100; $v += 25) {
    $y = $bottom - ($v / 100.0) * $plotH
    $g.DrawLine($penGrid, $left, $y, $right, $y)
    $g.DrawString("$v%", $fontLabel, $brushMuted, $left - 10, $y - 8, $sfRight)
}
$g.DrawLine($penAxis, $left, $bottom, $right, $bottom); $g.DrawLine($penAxis, $left, $top, $left, $bottom)

# Baseline vs Simulated On-Time %
$hBase = (20.1 / 100.0) * $plotH; $hCap = (92.0 / 100.0) * $plotH
$g.FillRectangle($brushRed,  [float]190, [float]($bottom - $hBase), [float]130, [float]$hBase)
$g.FillRectangle($brushTeal, [float]440, [float]($bottom - $hCap),  [float]130, [float]$hCap)
$g.DrawString('20.1% On-Time', $fontVal, $brushRed,  255, [float]($bottom - $hBase - 24), $sfCenter)
$g.DrawString('92.0% On-Time', $fontVal, $brushTeal, 505, [float]($bottom - $hCap - 24), $sfCenter)
$g.DrawString("Baseline`n(1-10 km Uncapped)", $fontAxis, $brushDark, 255, $bottom + 10, $sfCenter)
$g.DrawString("Simulated`n(3.5 km Radius Cap)", $fontAxis, $brushDark, 505, $bottom + 10, $sfCenter)

# Right operational triage card
$g.FillRectangle($brushCard, 730, 135, 490, 470); $g.DrawRectangle($penGrid, 730, 135, 490, 470)
$g.DrawString('Operational Root-Cause & SLA Action Plan', $fontAxis, $brushPurple, 755, 160)
$ops = @(
    @('1. Distance-to-SLA Mismatch', 'Uniform 1-10 km routes exceed 15-min physics at 18 km/h.'),
    @('2. Geofence Dark Stores to <= 3.5 km', 'Cuts travel time below 11 min after 4-min pick/pack.'),
    @('3. Micro-Hub Rebalancing', 'Route >4 km fringe orders to adjacent Zepto Hubs.'),
    @('4. Notebook Bug Audit Completed', 'Fixed ascending=False Brand sort & mislabeled axes.')
)
$oy = 215
foreach ($o in $ops) {
    $g.DrawString($o[0], $fontVal, $brushDark, 755, $oy)
    $g.DrawString($o[1], $fontLabel, $brushMuted, 770, $oy + 24)
    $oy += 88
}
$g.DrawString('Source: src/zepto_analytics.py & notebooks/zepto_quick_commerce_eda_fixed.ipynb.', $fontFoot, $brushMuted, 60, 680)
$c.Bmp.Save((Join-Path $outDir "03_delivery_sla_recovery.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $c.Bmp.Dispose()

# ==============================================================================
# CHART 4: Return Rate by Category (Cold-Chain Risk Highlight)
# ==============================================================================
$c = New-Canvas; $g = $c.G
$g.DrawString('Return Rate by Category: Cold-Chain Perishables Lead Attrition', $fontTitle, $brushDark, 60, 28)
$g.DrawString('Vegetables (13.6%) and Dairy (11.8%) drive highest return rates; top returned SKU is Sprite 2L (37 returns)', $fontSubtitle, $brushMuted, 60, 64)

$left = 110; $top = 135; $right = 1210; $bottom = 605; $plotW = $right - $left; $plotH = $bottom - $top
$maxY = 16.0
for ($v = 0; $v -le 16; $v += 4) {
    $y = $bottom - ($v / $maxY) * $plotH
    $g.DrawLine($penGrid, $left, $y, $right, $y)
    $g.DrawString("$v%", $fontLabel, $brushMuted, $left - 10, $y - 8, $sfRight)
}
$g.DrawLine($penAxis, $left, $bottom, $right, $bottom); $g.DrawLine($penAxis, $left, $top, $left, $bottom)

$rets = @(
    @('Vegetables',    13.6, $brushRed),
    @('Dairy',         11.8, $brushRed),
    @('Snacks',        10.4, $brushAmber),
    @('Beverages',     10.0, $brushAmber),
    @('Grocery',       9.8,  $brushTeal),
    @('Personal Care', 9.4,  $brushTeal),
    @('Fruits',        9.4,  $brushTeal),
    @('Electronics',   9.0,  $brushMuted),
    @('Health',        5.8,  $brushMuted)
)
$slot = $plotW / $rets.Count
for ($i = 0; $i -lt $rets.Count; $i++) {
    $cx = $left + ($i + 0.5) * $slot
    $bh = ([double]$rets[$i][1] / $maxY) * $plotH
    $g.FillRectangle($rets[$i][2], [float]($cx - 34), [float]($bottom - $bh), [float]68, [float]$bh)
    $g.DrawString(("{0:F1}%" -f [double]$rets[$i][1]), $fontVal, $rets[$i][2], [float]$cx, [float]($bottom - $bh - 22), $sfCenter)
    $g.DrawString($rets[$i][0], $fontLabel, $brushDark, [float]$cx, $bottom + 14, $sfCenter)
}
$g.DrawString('Source: Zepto Returns Table (1,000 Returns, Rs 4,79,203 Total Refunds; Stale Product & Damaged Item).', $fontFoot, $brushMuted, 60, 680)
$c.Bmp.Save((Join-Path $outDir "04_return_rate_cold_chain.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $c.Bmp.Dispose()

Write-Output "Generated 4 Zepto Quick-Commerce charts successfully in $outDir"
