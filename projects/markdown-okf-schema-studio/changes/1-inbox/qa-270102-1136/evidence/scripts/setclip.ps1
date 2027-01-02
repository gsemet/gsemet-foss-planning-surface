# usage: setclip.ps1 <text|html|image> <file>  : puts the file's content on the system clipboard
param($kind, $file)
Add-Type -AssemblyName System.Windows.Forms, System.Drawing
if ($kind -eq "image") { $i=[Drawing.Image]::FromFile($file); [Windows.Forms.Clipboard]::SetImage($i); $i.Dispose(); exit }
$c = [IO.File]::ReadAllText($file, [Text.Encoding]::UTF8)
if ($kind -eq "text") { [Windows.Forms.Clipboard]::SetText($c); exit }
$pre="<html><body><!--StartFragment-->"; $post="<!--EndFragment--></body></html>"
$hdr="Version:0.9`r`nStartHTML:{0:D8}`r`nEndHTML:{1:D8}`r`nStartFragment:{2:D8}`r`nEndFragment:{3:D8}`r`n"
$e=[Text.Encoding]::UTF8; $h=$e.GetByteCount(($hdr -f 0,0,0,0))
$html = ($hdr -f $h, ($h+$e.GetByteCount($pre+$c+$post)), ($h+$pre.Length), ($h+$pre.Length+$e.GetByteCount($c))) + $pre+$c+$post
$d = New-Object Windows.Forms.DataObject
$d.SetData("HTML Format", (New-Object IO.MemoryStream (,$e.GetBytes($html))))
$d.SetText(($c -replace '<[^>]+>',''))
[Windows.Forms.Clipboard]::SetDataObject($d, $true)
