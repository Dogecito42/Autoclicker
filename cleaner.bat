@echo off
chcp 65001 >nul
color 0E
title Limpiar Caché de Iconos de Windows

echo.
echo ===============================================================
echo   🧹 Limpiar Caché de Iconos de Windows
echo ===============================================================
echo.
echo Este script eliminará el caché de iconos de Windows
echo para que se muestre correctamente el nuevo icono.
echo.
pause

echo.
echo Paso 1: Deteniendo el Explorador de Windows...
taskkill /f /im explorer.exe >nul 2>&1

echo Paso 2: Eliminando caché de iconos...
del /a /q "%localappdata%\IconCache.db" >nul 2>&1
del /a /f /q "%localappdata%\Microsoft\Windows\Explorer\iconcache*" >nul 2>&1
del /a /f /q "%localappdata%\Microsoft\Windows\Explorer\thumbcache*" >nul 2>&1

echo Paso 3: Reiniciando el Explorador de Windows...
timeout /t 2 >nul
start explorer.exe

echo.
echo ===============================================================
echo   ✅ ¡Caché limpiado exitosamente!
echo ===============================================================
echo.
echo Ahora:
echo   1. Ejecuta de nuevo: python build_exe.py
echo   2. El nuevo icono debería aparecer
echo   3. Si no, reinicia el PC
echo.
pause