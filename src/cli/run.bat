@echo off
chcp 65001 >nul
title 随机密码生成器 · 命令行版
cd /d "%~dp0"

rem 依次尝试 py 启动器 / python 命令 / 同目录 exe
where py >nul 2>nul
if %errorlevel%==0 (
    py -3 "password_generator.py"
    goto :end
)
where python >nul 2>nul
if %errorlevel%==0 (
    python "password_generator.py"
    goto :end
)
if exist "dist\随机密码生成器.exe" (
    "dist\随机密码生成器.exe"
    goto :end
)
echo [错误] 未找到 Python 环境，请安装 Python 3，或使用网页版（src\index.html）。
pause
:end
pause
