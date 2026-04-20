Write-Host "============================================================" -ForegroundColor Cyan
Write-Host " Starting Autonomous Research Agent" -ForegroundColor Green
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "[1/2] Starting Backend Server (Port 8080)..." -ForegroundColor Yellow
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PWD'; python web_server.py"
Start-Sleep -Seconds 3

Write-Host "[2/2] Starting Frontend Server (Port 3000)..." -ForegroundColor Yellow
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PWD\frontend'; npm start"

Write-Host ""
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host " Servers Starting!" -ForegroundColor Green
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "  Backend:  http://localhost:8080" -ForegroundColor White
Write-Host "  Frontend: http://localhost:3000 (will open automatically)" -ForegroundColor White
Write-Host ""
Write-Host "  The React app will open in your browser in a few seconds..." -ForegroundColor Cyan
Write-Host ""
Write-Host "  Press Ctrl+C in each window to stop the servers" -ForegroundColor Yellow
Write-Host "============================================================" -ForegroundColor Cyan
