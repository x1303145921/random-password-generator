' ============================================================
' 随机密码生成器 · 便携启动器（无黑窗口，双击即用）
' 1. 自动定位网页文件（src\index.html 或 index.html 均兼容）
' 2. 优先用 Edge 打开（多路径探测 32/64 位），其次 Chrome（含用户级安装），最后系统默认
' 3. 静默修复损坏的 .html 文件关联（HKCU 用户级、可逆、免管理员）
' ============================================================
Option Explicit

Dim fso, shell, baseDir, htmlPath, edgePath, chromePath, appName
Set fso = CreateObject("Scripting.FileSystemObject")
Set shell = CreateObject("WScript.Shell")
appName = "随机密码生成器"

' ---- 1. 定位网页文件（兼容两种目录布局）----
baseDir = fso.GetParentFolderName(WScript.ScriptFullName)

If fso.FileExists(baseDir & "\src\index.html") Then
    htmlPath = baseDir & "\src\index.html"
ElseIf fso.FileExists(baseDir & "\index.html") Then
    htmlPath = baseDir & "\index.html"
Else
    MsgBox "找不到网页文件（index.html）。" & vbCrLf & vbCrLf & _
           "请确认已完整解压，且启动器与 src 文件夹位于同一目录。", 16, appName
    WScript.Quit 1
End If

' ---- 2. 探测 Edge（系统级固定路径）----
edgePath = ""
If fso.FileExists("C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe") Then
    edgePath = "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
ElseIf fso.FileExists("C:\Program Files\Microsoft\Edge\Application\msedge.exe") Then
    edgePath = "C:\Program Files\Microsoft\Edge\Application\msedge.exe"
End If

' ---- 3. 探测 Chrome（系统级 + 用户级）----
chromePath = ""
If fso.FileExists("C:\Program Files\Google\Chrome\Application\chrome.exe") Then
    chromePath = "C:\Program Files\Google\Chrome\Application\chrome.exe"
ElseIf fso.FileExists("C:\Program Files (x86)\Google\Chrome\Application\chrome.exe") Then
    chromePath = "C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"
ElseIf fso.FileExists(shell.ExpandEnvironmentStrings("%LOCALAPPDATA%") & "\Google\Chrome\Application\chrome.exe") Then
    chromePath = shell.ExpandEnvironmentStrings("%LOCALAPPDATA%") & "\Google\Chrome\Application\chrome.exe"
End If

' ---- 4. 打开网页 ----
If edgePath <> "" Then
    ' 静默修复 .html 关联：若被损坏（如指向失效 IE），双击 HTML 打不开；此修复用户级、可逆、免管理员
    On Error Resume Next
    shell.RegWrite "HKCU\Software\Classes\.html\", "htmlfile", "REG_SZ"
    shell.RegWrite "HKCU\Software\Classes\htmlfile\shell\open\command\", """" & edgePath & """ ""%1""", "REG_SZ"
    On Error GoTo 0
    ' 用 Edge 裸路径直接打开（不受文件关联影响，最可靠）
    shell.Run """" & edgePath & """ """ & htmlPath & """", 1, False
ElseIf chromePath <> "" Then
    shell.Run """" & chromePath & """ """ & htmlPath & """", 1, False
Else
    ' 兜底：交给系统默认程序（前面已修复关联，通常即 Edge）
    shell.Run """" & htmlPath & """", 1, False
End If
