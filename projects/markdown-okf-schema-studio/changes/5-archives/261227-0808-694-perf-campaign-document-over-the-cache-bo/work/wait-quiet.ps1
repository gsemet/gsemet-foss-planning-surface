# Returns when the CPU load stayed under 30 % for 6 samples of 10 s, or after 9 minutes.
$end = (Get-Date).AddMinutes(9); $quiet = 0; $seen = @()
while ((Get-Date) -lt $end) {
  $l = (Get-CimInstance Win32_Processor).LoadPercentage; $seen += $l
  if ($l -lt 30) { $quiet++ } else { $quiet = 0 }
  if ($quiet -ge 6) { "QUIET $(Get-Date -Format s)"; exit 0 }
  Start-Sleep 10
}
"BUSY $(Get-Date -Format s) mean=$([math]::Round(($seen | Measure-Object -Average).Average))"
