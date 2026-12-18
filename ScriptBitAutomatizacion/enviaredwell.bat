@echo off
setlocal

:: Obtener la fecha de AYER en formato yyyyMMdd usando PowerShell (corrigiendo el '6' que no es válido)
for /f %%a in ('powershell -NoProfile -Command "(Get-Date).AddDays(-1).ToString('yyyy6MMdd')"') do set nombre_fecha=%%a

:: Mostrar la fecha de ayer formateada
echo Fecha de ayer: %nombre_fecha%

:: Configura tus variables
set FILE_PATH=C:\download-2025.3.17_11.50.53-root-(192.168.0.166)\SendAutomaticSAP-GrupoBi\resultado\CUC_EDGEWELL_209759\EDGEWELL_209759_%nombre_fecha%.zip
set USER=root
set HOST=intranet.gelvezdistribuciones.com
set PASS=Leyenda2001+
set DEST_PATH=/home/Info/GrupoBit/CUC_EDGEWELL_209759/
set PORT=2222

:: Aceptar fingerprint automáticamente (solo necesario la primera vez)
echo y | plink -P %PORT% -l %USER% -pw %PASS% %HOST% exit

:: Enviar archivo con pscp pasando la contraseña
pscp -P %PORT% -pw %PASS% "%FILE_PATH%" %USER%@%HOST%:%DEST_PATH%

endlocal
