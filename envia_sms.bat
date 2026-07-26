@echo off
cls
color 0A
title SMS Automatico - Demo

echo ========================================
echo    DEMO DE FLUJO PARA SMS AUTOMATIZADOS
echo ========================================
echo Este archivo es una muestra para portafolio.
echo No contiene clientes reales ni envia mensajes.
echo ========================================
echo.

REM --- CONFIGURACION DEMO ---
set PLATFORM_TOOLS=C:\Android\Sdk\platform-tools
set COORD_NUEVO_MENSAJE_X=570
set COORD_NUEVO_MENSAJE_Y=1429
set COORD_CAMPO_TEXTO_X=293
set COORD_CAMPO_TEXTO_Y=1460
set COORD_ENVIAR_X=661
set COORD_ENVIAR_Y=940

REM --- CONTACTOS DE EJEMPLO ---
set CONTACTO1=CLIENTE DEMO UNO,5550000001
set CONTACTO2=CLIENTE DEMO DOS,5550000002
set TOTAL=2

echo Modo demo activo.
echo Contactos de ejemplo: %TOTAL%
echo.

for /l %%i in (1,1,%TOTAL%) do (
    call :PREVIEW_SMS %%i
)

echo.
echo ========================================
echo    PREVISUALIZACION COMPLETADA
echo ========================================
pause
exit /b

:PREVIEW_SMS
setlocal enabledelayedexpansion
set CONTACTO=!CONTACTO%1!

for /f "tokens=1,2 delims=," %%a in ("!CONTACTO!") do (
    set NOMBRE=%%a
    set NUMERO=%%b
)

echo ----------------------------------------
echo Contacto %1 de %TOTAL%
echo Nombre: !NOMBRE!
echo Numero: !NUMERO!
echo Mensaje: Hola !NOMBRE!, tenemos informacion pendiente para compartirle.
echo Acciones simuladas:
echo - Abrir app de mensajes
echo - Capturar numero
echo - Capturar mensaje
echo - Confirmar antes de enviar
echo.

endlocal
goto :eof
