@echo off
chcp 936 >nul
title 安装到桌面 - 随机密码生成器
setlocal EnableDelayedExpansion
cd /d "%~dp0"

rem 检查必要文件
if not exist "src\index.html" goto :missing
if not exist "启动随机密码生成器.vbs" goto :missing
if not exist "assets\icon.ico" goto :missing

set "PWD_DIR=%~dp0"
set "PWD_DIR=%PWD_DIR:~0,-1%"
powershell -NoProfile -ExecutionPolicy Bypass -Command "$d=[Environment]::GetFolderPath('Desktop'); $s=(New-Object -ComObject WScript.Shell).CreateShortcut((Join-Path $d '随机密码生成器.lnk')); $s.TargetPath=(Join-Path $env:PWD_DIR '启动随机密码生成器.vbs'); $s.WorkingDirectory=$env:PWD_DIR; $s.IconLocation=(Join-Path $env:PWD_DIR 'assets\icon.ico')+',0'; $s.Description='随机密码生成器 - 双击启动'; $s.Save()"
if errorlevel 1 goto :fail
set "PWD_DIR="

echo.
echo  安装完成！桌面已出现「随机密码生成器」图标，双击即可使用。
echo  提示：图标可随时删除，不影响程序本体。
pause
exit /b 0

:missing
echo  缺少必要文件，请确认本脚本位于解压目录内且文件完整。
pause
exit /b 1

:fail
echo  创建快捷方式失败，请重试；或右键「启动随机密码生成器.vbs」手动发送到桌面。
pause
exit /b 1
