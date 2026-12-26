@echo off
rem cmd.exe cell: traces saved with ">" by cmd itself. Usage: mx_cmd.cmd <okfreq> <mx folder>
setlocal
set OKFREQ=%~f1
set M=%~f2
if not exist "%M%\cmd" mkdir "%M%\cmd"
ver
for %%s in (before after lost) do "%OKFREQ%" trace "%M%\proj-%%s\requirements" --json > "%M%\cmd\%%s.json"
(
echo SwRS-default-001: SwRS-default-006
echo SwRS-default-002: SwRS-default-007
echo SwRS-default-003: SwRS-default-007
echo SwRS-default-004: null
) > "%M%\cmd\map.yml"
for %%s in (after lost) do call :compare %%s
exit /b 0

:compare
echo ^> okfreq trace-compare cmd/before.json cmd/%1.json --mapping cmd/map.yml
"%OKFREQ%" trace-compare "%M%\cmd\before.json" "%M%\cmd\%1.json" --mapping "%M%\cmd\map.yml"
echo [exit %errorlevel%]
exit /b 0
