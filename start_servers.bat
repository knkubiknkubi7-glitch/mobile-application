@echo off
echo ============================================================
echo  Starting Autonomous Research Agent
echo ============================================================
echo.

echo [1/2] Starting Backend Server (FastAPI)...
start "Backend Server" cmd /k "python web_server.py"
timeout /t 3 /nobreak > nul

echo [2/2] Starting Frontend (React)...
cd frontend
start "Frontend Server" cmd /k "npm start"

echo.
echo ============================================================
echo  Servers are starting!
echo ============================================================
echo.
echo  Backend:  http://localhost:8080
echo  Frontend: http://localhost:3000 (will open automatically)
echo.
echo  Press Ctrl+C in each terminal window to stop servers
echo ============================================================
