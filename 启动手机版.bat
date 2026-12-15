@echo off
chcp 65001 >nul
title 积木工坊 · 手机版
cd /d "%~dp0"

set "IP="
for /f "usebackq delims=" %%i in (`powershell -NoProfile -Command "(Get-NetIPAddress -AddressFamily IPv4 ^| Where-Object { $_.IPAddress -notlike '169.254*' -and $_.IPAddress -ne '127.0.0.1' } ^| Select-Object -First 1).IPAddress"`) do set "IP=%%i"

echo.
echo   ============================================
echo      积木工坊 · 手机版
echo   ============================================
echo.
if defined IP (
  echo   手机连上和这台电脑同一个 Wi-Fi，然后用手机浏览器打开：
  echo.
  echo       http://%IP%:8000
) else (
  echo   手机连上和这台电脑同一个 Wi-Fi，然后用手机浏览器打开：
  echo       http://电脑的局域网IP:8000
)
echo.
echo   电脑本机打开： http://localhost:8000
echo.
echo   打开后可以在浏览器菜单里选「添加到主屏幕 / 添加到桌面」，
echo   以后像 App 一样点图标就能玩，断网也能玩。
echo.
echo   关掉这个窗口 = 停止服务。
echo   ============================================
echo.

start "" http://localhost:8000/index.html
python -m http.server 8000
