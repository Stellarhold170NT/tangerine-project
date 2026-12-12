# Do mau sac + do sang tu keyframes/palette (khong can nhin anh)
Add-Type -AssemblyName System.Drawing
$dir = "E:\nt170\VSKILL\vAiPlatform\tangerine-project\knowledge\inbox\netshort\zombie-angel"
$out = Join-Path $dir "_analysis"

# 1) Sua ten keyframe: ghep timestamp tu scenes.csv
$scenes = Import-Csv "$out\scenes.csv"
$byEp = $scenes | Group-Object ep
foreach ($g in $byEp) {
    $ep = $g.Name
    $kfDir = "$out\keyframes\$ep"
    if (-not (Test-Path $kfDir)) { continue }
    $rows = $g.Group | Where-Object { $_.dur_s -ge 0.8 } | Select-Object -First 60
    Get-ChildItem $kfDir -Filter "scene*.jpg" | ForEach-Object {
        if ($_.Name -match "^scene(\d+)_") {
            $n = [int]$Matches[1]
            $row = $rows | Where-Object { [int]$_.scene_no -eq $n } | Select-Object -First 1
            if ($row) {
                $newName = "scene{0:d2}_t{1}s.jpg" -f $n, ($row.start_s -replace "\.", "_")
                Rename-Item $_.FullName -NewName $newName -ErrorAction SilentlyContinue
            }
        }
    }
}

# 2) Palette hex per episode (doc pixel tu palette PNG)
$palCsv = "ep,hex_colors`n"
foreach ($p in (Get-ChildItem "$out\palette" -Filter "*.png" | Sort-Object Name)) {
    $bmp = [System.Drawing.Bitmap]::FromFile($p.FullName)
    $colors = @{}
    for ($y = 0; $y -lt $bmp.Height; $y++) {
        for ($x = 0; $x -lt $bmp.Width; $x++) {
            $c = $bmp.GetPixel($x, $y)
            $hex = "#{0:X2}{1:X2}{2:X2}" -f $c.R, $c.G, $c.B
            $colors[$hex] = [int]$colors[$hex] + 1
        }
    }
    $bmp.Dispose()
    $top = ($colors.GetEnumerator() | Sort-Object Value -Descending | Select-Object -First 8).Name -join " "
    $palCsv += "$($p.BaseName),$top`n"
}
$palCsv | Set-Content "$out\palette_hex.csv" -Encoding UTF8
$palCsv

# 3) Do sang + bao hoa trung binh tu keyframes (proxy: downscale 32x32, avg RGB -> luma, saturation)
$lumCsv = "ep,frames,avg_luma_0_255,avg_saturation_0_1`n"
foreach ($g in ($byEp | Sort-Object Name)) {
    $ep = $g.Name
    $kfDir = "$out\keyframes\$ep"
    if (-not (Test-Path $kfDir)) { continue }
    $files = Get-ChildItem $kfDir -Filter "scene*.jpg"
    $luma = 0.0; $sat = 0.0; $n = 0
    foreach ($f in $files) {
        $bmp = [System.Drawing.Bitmap]::FromFile($f.FullName)
        $small = New-Object System.Drawing.Bitmap 32, 32
        $gfx = [System.Drawing.Graphics]::FromImage($small)
        $gfx.DrawImage($bmp, 0, 0, 32, 32)
        $gfx.Dispose()
        for ($y = 0; $y -lt 32; $y++) {
            for ($x = 0; $x -lt 32; $x++) {
                $c = $small.GetPixel($x, $y)
                $luma += 0.299*$c.R + 0.587*$c.G + 0.114*$c.B
                $max = [Math]::Max($c.R, [Math]::Max($c.G, $c.B))
                $min = [Math]::Min($c.R, [Math]::Min($c.G, $c.B))
                $sat += $(if ($max -gt 0) { ($max - $min) / $max } else { 0 })
                $n++
            }
        }
        $small.Dispose(); $bmp.Dispose()
    }
    if ($n -gt 0) {
        $lumCsv += "$ep,$($files.Count),$([math]::Round($luma/$n,1)),$([math]::Round($sat/$n,3))`n"
    }
}
$lumCsv | Set-Content "$out\luma_sat.csv" -Encoding UTF8
$lumCsv
