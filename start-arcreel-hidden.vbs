Option Explicit

Dim fso, sh, baseDir, rc
Set fso = CreateObject("Scripting.FileSystemObject")
Set sh = CreateObject("WScript.Shell")

baseDir = fso.GetParentFolderName(WScript.ScriptFullName)
sh.CurrentDirectory = baseDir

' If ArcReel is already healthy, do nothing.
rc = sh.Run("cmd /c curl -sf -o NUL --max-time 2 http://127.0.0.1:1241/health", 0, True)
If rc = 0 Then
    WScript.Quit 0
End If

' Launch the normal start script in a hidden window (0 = hidden, False = do not wait).
sh.Run "cmd /c """ & baseDir & "\start-arcreel.cmd""", 0, False
