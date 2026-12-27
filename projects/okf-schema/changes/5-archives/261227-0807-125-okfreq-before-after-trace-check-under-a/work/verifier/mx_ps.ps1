# H5, H6 and H8 in Windows PowerShell 5.1.
param($okfreq, $M)
"shell: Windows PowerShell $($PSVersionTable.PSVersion), PSDefaultParameterValues: $($PSDefaultParameterValues.Count)"
function Show-Bytes($file) {
    $data = [IO.File]::ReadAllBytes($file)
    ($data[0..3] | ForEach-Object { '{0:x2}' -f $_ }) -join ' '
}
$lines = @(
    ('# exigences fusionn' + [char]0xE9 + 'es'),
    'SwRS-default-001: SwRS-default-006',
    'SwRS-default-002: SwRS-default-007',
    'SwRS-default-003: SwRS-default-007',
    'SwRS-default-004: null'
)
$json = '{"SwRS-default-001": "SwRS-default-006", "SwRS-default-002": "SwRS-default-007", "SwRS-default-003": "SwRS-default-007", "SwRS-default-004": null}'
foreach ($s in 'before', 'after', 'lost') {
    & $okfreq trace "$M/proj-$s/requirements" --json > "$M/h6/$s.json"
    "h6/$s.json saved with >, first bytes: $(Show-Bytes "$M/h6/$s.json")"
    & $okfreq trace "$M/proj-$s/requirements" --json | Set-Content -Encoding utf8 "$M/h5/$s.json"
    "h5/$s.json saved with Set-Content -Encoding utf8, first bytes: $(Show-Bytes "$M/h5/$s.json")"
}
$lines > "$M/h6/map.yml"
$json > "$M/h6/map.json"
$lines | Set-Content -Encoding utf8 "$M/h5/map.yml"
$json | Set-Content -Encoding utf8 "$M/h5/map.json"
foreach ($cell in 'h5', 'h6') {
    foreach ($map in 'map.yml', 'map.json') {
        "$cell/$map first bytes: $(Show-Bytes "$M/$cell/$map")"
        foreach ($s in 'after', 'lost') {
            "> okfreq trace-compare $cell/before.json $cell/$s.json --mapping $cell/$map"
            & $okfreq trace-compare "$M/$cell/before.json" "$M/$cell/$s.json" --mapping "$M/$cell/$map"
            "[exit $LASTEXITCODE]"
        }
    }
}
'--- H8: redirected output, a path outside cp1252'
foreach ($s in 'before', 'after') {
    & $okfreq trace "$M/proj8-$s/requirements" --json > "$M/out8/ps-$s.json"
}
'{}' > "$M/out8/ps-map.yml"
& $okfreq trace-compare "$M/out8/ps-before.json" "$M/out8/ps-after.json" --mapping "$M/out8/ps-map.yml" > "$M/out8/ps.txt"
$code = $LASTEXITCODE
'> okfreq trace-compare out8/ps-before.json out8/ps-after.json --mapping out8/ps-map.yml > F'
Get-Content "$M/out8/ps.txt"
"[exit $code]"
