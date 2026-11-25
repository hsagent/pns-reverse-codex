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
Add-Type -AssemblyName System.Drawing
for ($i=0; $i -le 20; $i++) {
    $time=$i/4.0
    $thumb=Await-Result ($composition.GetThumbnailAsync([TimeSpan]::FromSeconds($time),1600,900,[Windows.Media.Editing.VideoFramePrecision]::NearestFrame)) ([Windows.Graphics.Imaging.ImageStream])
    $input=[System.IO.WindowsRuntimeStreamExtensions]::AsStreamForRead($thumb)
    $memory=New-Object IO.MemoryStream
    try {
        $input.CopyTo($memory); $memory.Position=0
        $picture=[Drawing.Bitmap]::new($memory)
        try {
            if($picture.Width -ne 1600 -or $picture.Height -ne 900){throw 'Unexpected frame dimensions'}
            $game=$picture.Clone([Drawing.Rectangle]::new(1098,34,420,794),[Drawing.Imaging.PixelFormat]::Format24bppRgb)
            try {$game.Save((Join-Path $OutputDir ('game-{0:D3}.png' -f $i)),[Drawing.Imaging.ImageFormat]::Png)} finally {$game.Dispose()}
        } finally {$picture.Dispose()}
    } finally {$memory.Dispose();$input.Dispose();$thumb.Dispose()}
}
Write-Output 'Saved21 game-only crops at4fps;crop[1098,34,420,794] from1600x900 thumbnails'
