param([Parameter(Mandatory=$true)][string]$VideoPath,[Parameter(Mandatory=$true)][string]$OutputDir,[switch]$ContactSheet,[double]$StartSeconds=0,[double]$EndSeconds=-1,[switch]$KeepNoticeBand)
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$null=[Windows.Storage.StorageFile,Windows.Storage,ContentType=WindowsRuntime]
$null=[Windows.Media.Editing.MediaClip,Windows.Media.Editing,ContentType=WindowsRuntime]
$null=[Windows.Media.Editing.MediaComposition,Windows.Media.Editing,ContentType=WindowsRuntime]
$null=[Windows.Graphics.Imaging.ImageStream,Windows.Graphics.Imaging,ContentType=WindowsRuntime]
$convert=[System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object { $_.Name -eq 'AsTask' -and $_.IsGenericMethod -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' } | Select-Object -First 1
function Await-Result($Operation,[Type]$Type) {
    $task=$convert.MakeGenericMethod($Type).Invoke($null,@($Operation))
    if (-not $task.Wait(30000)) { throw 'Media operation timed out' }
    return $task.Result
}
$file=Await-Result ([Windows.Storage.StorageFile]::GetFileFromPathAsync($VideoPath)) ([Windows.Storage.StorageFile])
$clip=Await-Result ([Windows.Media.Editing.MediaClip]::CreateFromFileAsync($file)) ([Windows.Media.Editing.MediaClip])
$composition=New-Object Windows.Media.Editing.MediaComposition
$null=[System.Collections.Generic.ICollection[Windows.Media.Editing.MediaClip]].GetMethod('Add').Invoke($composition.Clips,@($clip))
$encoding=$clip.GetVideoEncodingProperties()
$duration=$clip.OriginalDuration.TotalSeconds
$width=[Math]::Min(1600,[int]$encoding.Width)
$height=[int]([double]$encoding.Height*$width/$encoding.Width)
New-Item -ItemType Directory -Path $OutputDir -Force | Out-Null
@{duration=$duration;width=$encoding.Width;height=$encoding.Height;fpsNumerator=$encoding.FrameRate.Numerator;fpsDenominator=$encoding.FrameRate.Denominator} | ConvertTo-Json -Compress
if ($ContactSheet) {
    Add-Type -AssemblyName System.Drawing
    $bitmap=New-Object Drawing.Bitmap(1008,990)
    $graphics=[Drawing.Graphics]::FromImage($bitmap)
    $graphics.Clear([Drawing.Color]::Black)
    $font=New-Object Drawing.Font('Arial',10)
    try {
        $finish=$duration-0.05
        if ($EndSeconds -ge 0) { $finish=[Math]::Min($finish,$EndSeconds) }
        if ($StartSeconds -lt 0 -or $StartSeconds -gt $finish) { throw 'Invalid contact time interval' }
        for ($index=0; $index -lt 8; $index++) {
            $time=$StartSeconds+($finish-$StartSeconds)*$index/7
            $operation=$composition.GetThumbnailAsync([TimeSpan]::FromSeconds($time),$width,$height,[Windows.Media.Editing.VideoFramePrecision]::NearestFrame)
            $thumb=Await-Result $operation ([Windows.Graphics.Imaging.ImageStream])
            $input=[System.IO.WindowsRuntimeStreamExtensions]::AsStreamForRead($thumb)
            $memory=New-Object IO.MemoryStream
            try {
                $input.CopyTo($memory); $memory.Position=0
                $picture=[Drawing.Image]::FromStream($memory)
                try {
                    $x=($index%4)*252; $y=[Math]::Floor($index/4)*495
                    $graphics.DrawImage($picture,[int]$x,[int]($y+20),252,475)
                    # Do not retain incidental alliance/user notice text.
                    if (-not $KeepNoticeBand) { $graphics.FillRectangle([Drawing.Brushes]::Black,[int]$x,[int]($y+148),252,37) }
                    $graphics.DrawString(('t={0:N2}s' -f $time),$font,[Drawing.Brushes]::White,[single]$x,[single]$y)
                } finally { $picture.Dispose() }
            } finally { $memory.Dispose(); $input.Dispose(); $thumb.Dispose() }
        }
        $bitmap.Save((Join-Path $OutputDir 'contact.jpg'),[Drawing.Imaging.ImageFormat]::Jpeg)
    } finally { $font.Dispose(); $graphics.Dispose(); $bitmap.Dispose() }
    Write-Output ('Contact sheet written to '+$OutputDir)
    exit 0
}
for ($i=0; $i -le [Math]::Floor(($duration-0.01)*4); $i++) {
    $time=$i/4.0
    $operation=$composition.GetThumbnailAsync([TimeSpan]::FromSeconds($time),$width,$height,[Windows.Media.Editing.VideoFramePrecision]::NearestFrame)
    $thumb=Await-Result $operation ([Windows.Graphics.Imaging.ImageStream])
    $input=[System.IO.WindowsRuntimeStreamExtensions]::AsStreamForRead($thumb)
    $path=Join-Path $OutputDir ('frame-{0:D3}.jpg' -f $i)
    $output=[IO.File]::Create($path)
    try { $input.CopyTo($output) } finally { $output.Dispose(); $input.Dispose(); $thumb.Dispose() }
}
Write-Output ('Frames written to '+$OutputDir)
