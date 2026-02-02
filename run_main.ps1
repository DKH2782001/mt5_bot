# PowerShell helper to run the bot and tail logs
Start-Process -NoNewWindow -FilePath "python" -ArgumentList "main.py" -WorkingDirectory (Get-Location)
Write-Host "Bot started. Use Get-Content -Wait bot_log.txt to tail logs"
