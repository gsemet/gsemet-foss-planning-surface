
test('PROBE', async ($, on) => {
  mock.clock(on)
  guardWorld(on, 'ok', false, [], SCRATCH)
  const { agentId } = await spawn($, WORKER_PROMPT)
  const B = String.fromCharCode(92)
  const fwd = SCRATCH, bs = SCRATCH.split('/').join(B), gb = '/c' + SCRATCH.slice(2)
  const out: string[] = []
  const show = (s: string) => s.split(bs).join('<Sbs>').split(fwd).join('<S>').split(gb).join('<S/c>').split(FOLDER).join('<CR>').split(WT).join('<WT>')
  const rec = (label: string, r: any) => out.push(`${show(label)} => ${r.deny === undefined ? 'PASS' : 'DENY ' + show(r.deny)}`)
  for (const d of [bs, gb, fwd]) for (const f of ['fetch.py', 'run.log']) for (const t of ['Write', 'Edit', 'NotebookEdit']) rec(`${t} ${d}/${f}`, await write($, agentId, t, `${d}/${f}`))
  for (const d of [fwd, gb]) for (const c of [`echo x > ${d}/a.sh`, `cp ${WT}/x.py ${d}/a.py`, `cp ${WT}/x.py ${d}/`, `mv ${WT}/x.py ${d}/sub`, `echo x | tee ${d}/a.py`, `sed -i s/a/b/ ${d}/a.sh`, `cp ${WT}/a.log ${d}/`, `echo x > ${d}/a.log`, `rm ${d}/a.py`]) rec(`Bash ${c}`, await shell($, agentId, c, 'Bash'))
  for (const c of [`Set-Content -Path ${bs}${B}a.ps1 -Value y`, `'x' | Out-File ${bs}${B}a.py`, `Copy-Item ${WT}/x.py ${bs}`, `[IO.File]::WriteAllText('${fwd}/a.py','x')`, `Set-Content -Path ${bs}${B}a.log -Value y`]) rec(`PowerShell ${c}`, await shell($, agentId, c))
  for (const c of [`cat > ${fwd}/a.py <<EOF
x
EOF`, `New-Item -Path ${fwd}/a.py -ItemType File`, `Add-Content ${gb}/a.bat x`]) rec(`extra ${c}`, await shell($, agentId, c, c.startsWith('cat') ? 'Bash' : 'PowerShell'))
  for (const c of ['echo x > /dev/null', 'v=$(cat a 2>/dev/null)', 'echo x 2>/dev/null)', 'echo x > /tmp/a.log', 'echo x > /tmp/a.py', 'cp a.py /tmp/']) rec(`Bash ${c}`, await shell($, agentId, c, 'Bash'))
  for (const c of ["'x' > $null", "'x' > NUL"]) rec(`PowerShell ${c}`, await shell($, agentId, c))
  for (const p of ['/tmp/a.log', '/tmp/a.py', `${WT}/a.py`, `${FOLDER}/work/scratch/a.py`]) rec(`Write ${p}`, await write($, agentId, 'Write', p))
  rec('Write (no agent: main session) <S>/a.py', await write($, undefined, 'Write', `${fwd}/a.py`))
  expect(out.join('\n')).toBe('')
})
