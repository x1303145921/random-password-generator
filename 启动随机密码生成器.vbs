' ============================================================
' 随机密码生成器 · 启动器（无黑窗口、免配置）
' 1. 静默修复 .html 关联 → Edge（HKCU，仅当前用户，无需管理员，可逆）
' 2. 用 Edge 打开网页版 src\index.html（已验证最可靠的打开方式）
' 3. 找不到 Edge 时兜底交给系统默认程序
' ============================================================
Option Explicit

Dim fso, shell, baseDir, htmlPath, edgePath, chromePath
Set fso = CreateObject("Scripting.FileSystemObject")
Set shell = CreateObject("WScript.Shell")

' 定位网页文件：src\index.html（与启动器同目录）
baseDir = fso.GetParentFolderName(WScript.ScriptFullName)
htmlPath = baseDir & "\src\index.html"

If Not fso.FileExists(htmlPath) Then
    MsgBox "找不到网页文件：" & vbCrLf & htmlPath & vbCrLf & vbCrLf & "请确认启动器与网页文件在同一文件夹。", 16, "随机密码生成器"
    WScript.Quit 1
End If

' 探测 Edge / Chrome
edgePath = "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
If Not fso.FileExists(edgePath) Then edgePath = "C:\Program Files\Microsoft\Edge\Application\msedge.exe"
chromePath = "C:\Program Files\Google\Chrome\Application\chrome.exe"
If Not fso.FileExists(chromePath) Then chromePath = "C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"

If fso.FileExists(edgePath) Then
    ' 修复 .html 关联（HKCU 用户级，覆盖损坏的 IE 关联；已修复则幂等跳过）
    On Error Resume Next
    shell.RegWrite "HKCU\Software\Classes\.html\", "htmlfile", "REG_SZ"
    shell.RegWrite "HKCU\Software\Classes\htmlfile\shell\open\command\", """" & edgePath & """ ""%1""", "REG_SZ"
    On Error GoTo 0
    ' 用 Edge 打开（裸路径最可靠）
    shell.Run """" & edgePath & """ """ & htmlPath & """", 1, False
ElseIf fso.FileExists(chromePath) Then
    shell.Run """" & chromePath & """ """ & htmlPath & """", 1, False
Else
    ' 兜底：走系统默认程序（若关联已修复则能打开）
    shell.Run """" & htmlPath & """", 1, False
End If
