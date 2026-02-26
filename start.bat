@echo off
echo ===============================
echo INICIANDO FINTECH SERVER
echo ===============================

call venv\Scripts\activate

echo Iniciando API...
start cmd /k uvicorn main:app --reload

timeout /t 3

echo Iniciando BOT Telegram...
start cmd /k python run_bot.py

timeout /t 2

echo Iniciando NGROK...
start cmd /k ngrok http 8000

echo ===============================
echo SISTEMA ONLINE 🚀
echo ===============================
pause