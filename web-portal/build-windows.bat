@echo off
setlocal

set "ROOT=%~dp0.."
set "SRC=%ROOT%\src"
set "PYTHON=%~dp0.build-env\Scripts\python.exe"
if not exist "%PYTHON%" (
    python -m venv "%~dp0.build-env"
    if errorlevel 1 exit /b 1
)

pushd "%~dp0"
"%PYTHON%" -m pip install --no-cache-dir --timeout 120 --retries 5 -r requirements.txt pywebview==6.2.1 pyinstaller==6.16.0 pillow==13.0.0
if errorlevel 1 (
    popd
    exit /b 1
)

"%PYTHON%" make_icon.py
if errorlevel 1 (
    popd
    exit /b 1
)

"%PYTHON%" -m PyInstaller --clean --noconfirm --onefile --windowed ^
    --name UniversalMusicDownload ^
    --icon app.ico ^
    --paths "%SRC%" ^
    --add-data "app.ico;web-portal" ^
    --add-data "static;web-portal\static" ^
    --collect-all fake_useragent ^
    --collect-all musicdl ^
    --collect-all webview ^
    desktop.py
if errorlevel 1 (
    popd
    exit /b 1
)

echo.
echo Build complete: %~dp0dist\UniversalMusicDownload.exe
popd
