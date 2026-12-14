@echo off
set "DATA_FOLDER=%~dp0..\Esoteric Ebb_Data"

for %%P in ("%~dp0undo\*.xdelta") do (
    "%~dp0xdelta3.exe" -d -f -s "%DATA_FOLDER%\%%~nP" "%%P" "%DATA_FOLDER%\%%~nP.new"
    if not errorlevel 1 move /y "%DATA_FOLDER%\%%~nP.new" "%DATA_FOLDER%\%%~nP" >nul
)

echo Done. No messages above means every file was restored.
pause
