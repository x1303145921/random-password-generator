@echo off
chcp 936 >nul
title 随机密码生成器 - 下载到桌面
rem ============================================================
rem  随机密码生成器 v1.1.0 - 一键下载到桌面
rem  把整个项目（含图标/README/LICENSE）完整复制到桌面，
rem  复制完成后双击「启动随机密码生成器.vbs」即可使用。
rem  若 README.md / LICENSE 缺失会自动补写（MIT 协议）。
rem ============================================================
setlocal enabledelayedexpansion

rem ---- 定位源目录（本文件所在文件夹，去尾斜杠避免 cmd 引号坑）----
set "SRC=%~dp0"
if "%SRC:~-1%"=="\" set "SRC=%SRC:~0,-1%"

rem ---- 定位桌面（支持重定向）----
set "DESK=%USERPROFILE%\Desktop"
for /f "usebackq tokens=2,*" %%A in (`reg query "HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders" /v Desktop 2^>nul`) do (
    set "DESK=%%B"
)
if not exist "%DESK%" set "DESK=%USERPROFILE%\Desktop"

set "DST=%DESK%\随机密码生成器"
if exist "%DST%" (
    echo [提示] 桌面已存在「随机密码生成器」文件夹
    set /p OVER=是否覆盖更新？[Y/N] 默认N：
    if /i not "!OVER!"=="Y" (
        echo 已取消，未做任何修改。
        pause
        exit /b 0
    )
)

echo 正在复制项目到桌面（排除 .git 版本库目录）...
robocopy "%SRC%" "%DST%" /E /XD .git /NFL /NDL /NJH /NJS >nul
if errorlevel 8 (
    echo [错误] 复制失败，请检查源目录是否存在。
    pause
    exit /b 1
)

rem ---- 兜底补写 README / LICENSE（MIT）----
if not exist "%DST%\README.md" (
    echo 补写 README.md ...
    > "%DST%\README.md" echo # 随机密码生成器
    >> "%DST%\README.md" echo.
    >> "%DST%\README.md" echo 纯本地运行的离线密码工具：随机字符密码 + 密码短语双模式，打开即用，全程不联网。
    >> "%DST%\README.md" echo.
    >> "%DST%\README.md" echo 使用：双击「启动随机密码生成器.vbs」或直接打开 src\index.html。
    >> "%DST%\README.md" echo 说明：借鉴自桌面旧版 Python CLI 密码生成器，重构为浏览器网页工具（无黑窗口、免 Python）。
    >> "%DST%\README.md" echo 许可：MIT License，见 LICENSE 文件。Copyright ^(c^) 2026 颜。
)
if not exist "%DST%\LICENSE" (
    echo 补写 LICENSE（MIT）...
    > "%DST%\LICENSE" echo MIT License
    >> "%DST%\LICENSE" echo.
    >> "%DST%\LICENSE" echo Copyright ^(c^) 2026 颜
    >> "%DST%\LICENSE" echo.
    >> "%DST%\LICENSE" echo Permission is hereby granted, free of charge, to any person obtaining a copy
    >> "%DST%\LICENSE" echo of this software and associated documentation files ^(the "Software"^), to deal
    >> "%DST%\LICENSE" echo in the Software without restriction, including without limitation the rights
    >> "%DST%\LICENSE" echo to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
    >> "%DST%\LICENSE" echo copies of the Software, and to permit persons to whom the Software is
    >> "%DST%\LICENSE" echo furnished to do so, subject to the following conditions:
    >> "%DST%\LICENSE" echo.
    >> "%DST%\LICENSE" echo The above copyright notice and this permission notice shall be included in all
    >> "%DST%\LICENSE" echo copies or substantial portions of the Software.
    >> "%DST%\LICENSE" echo.
    >> "%DST%\LICENSE" echo THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
    >> "%DST%\LICENSE" echo IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
    >> "%DST%\LICENSE" echo FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
    >> "%DST%\LICENSE" echo AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
    >> "%DST%\LICENSE" echo LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
    >> "%DST%\LICENSE" echo OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
    >> "%DST%\LICENSE" echo SOFTWARE.
)

rem ---- 验证关键文件 ----
echo.
echo [验证] 检查关键文件...
set "MISS="
if not exist "%DST%\src\index.html" set "MISS=!MISS! src\index.html"
if not exist "%DST%\assets\icon.ico" set "MISS=!MISS! assets\icon.ico"
if not exist "%DST%\启动随机密码生成器.vbs" set "MISS=!MISS! 启动随机密码生成器.vbs"
if not exist "%DST%\README.md" set "MISS=!MISS! README.md"
if not exist "%DST%\LICENSE" set "MISS=!MISS! LICENSE"
if defined MISS (
    echo [警告] 以下文件缺失：!MISS!
) else (
    echo [完成] 全部关键文件就位。
)

echo.
echo 已复制到：%DST%
echo 双击「启动随机密码生成器.vbs」即可使用。
echo.
pause
