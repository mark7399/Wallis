@echo off
setlocal

cd /d "%~dp0GPT-SoVITS"

echo Setting up Environment...
set PYTHON=.venv\Scripts\python.exe

echo Setting up FFmpeg...
for /f "tokens=*" %%i in ('%PYTHON% -c "import imageio_ffmpeg; import os; print(os.path.dirname(imageio_ffmpeg.get_ffmpeg_exe()))"') do set FFMPEG_DIR=%%i
echo FFmpeg found at: %FFMPEG_DIR%
set PATH=%FFMPEG_DIR%;%PATH%

echo Setting up Environment for pydub...
set "Path=%FFMPEG_DIR%;%Path%"
echo Path is now: %Path%

echo Starting GPT-SoVITS WebUI...
echo Please wait for the browser to open...
%PYTHON% webui.py zh_CN

pause
