@echo off
chcp 65001 >nul
echo ================================
echo    تفعيل RTL للعربي في Antigravity
echo ================================
echo.

echo جاري نسخ الملف المعدل...
copy /Y "%~dp0cascade-panel_RTL_FIXED.html" "%LOCALAPPDATA%\Programs\Antigravity\resources\app\extensions\antigravity\cascade-panel.html"

if %errorlevel% equ 0 (
    echo.
    echo ✅ تم بنجاح!
    echo.
    echo دلوقتي:
    echo 1. اقفل Antigravity خالص
    echo 2. افتحه تاني
    echo 3. هتلاقي العربي مظبوط RTL
    echo.
) else (
    echo.
    echo ❌ في مشكلة! تأكد إن:
    echo 1. Antigravity مقفول تماماً
    echo 2. الملف cascade-panel_RTL_FIXED.html موجود في نفس المجلد
    echo.
)

pause
