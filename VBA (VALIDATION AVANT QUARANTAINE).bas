Sub ValidateBlock(ip As String)

    Dim rep As Integer

    rep = MsgBox("Bloquer temporairement " & ip & " ?", vbYesNo + vbCritical)

    If rep = vbYes Then
        Call SendEventToSOC("BLOCK IP:" & ip)
    End If

End Sub
