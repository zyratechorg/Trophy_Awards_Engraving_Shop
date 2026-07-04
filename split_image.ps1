Add-Type -AssemblyName System.Drawing
$imgPath = "C:\Users\Dell\.gemini\antigravity-ide\brain\e6c41dd8-6834-4fc8-962e-36cfc3deb5fc\media__1783153690589.jpg"
$img = [System.Drawing.Image]::FromFile($imgPath)

$halfHeight = [math]::Floor($img.Height / 2)

$bmp1 = New-Object System.Drawing.Bitmap $img.Width, $halfHeight
$g1 = [System.Drawing.Graphics]::FromImage($bmp1)
$rect1 = New-Object System.Drawing.Rectangle 0, 0, $img.Width, $halfHeight
$g1.DrawImage($img, $rect1, $rect1, [System.Drawing.GraphicsUnit]::Pixel)
$g1.Dispose()
$bmp1.Save("d:\projects\trophy & Awards Engraving Shop Website\images\logo-light.jpg", [System.Drawing.Imaging.ImageFormat]::Jpeg)
$bmp1.Dispose()

$bmp2 = New-Object System.Drawing.Bitmap $img.Width, $halfHeight
$g2 = [System.Drawing.Graphics]::FromImage($bmp2)
$rectDest2 = New-Object System.Drawing.Rectangle 0, 0, $img.Width, $halfHeight
$rectSrc2 = New-Object System.Drawing.Rectangle 0, $halfHeight, $img.Width, $halfHeight
$g2.DrawImage($img, $rectDest2, $rectSrc2, [System.Drawing.GraphicsUnit]::Pixel)
$g2.Dispose()
$bmp2.Save("d:\projects\trophy & Awards Engraving Shop Website\images\logo-dark.jpg", [System.Drawing.Imaging.ImageFormat]::Jpeg)
$bmp2.Dispose()

$img.Dispose()
Write-Host "Images split successfully."
