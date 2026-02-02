@echo off
REM Run the TradingView -> MT5 bot and log output
python main.py 1> bot_log.txt 2>&1


pausenecho Bot started. Logs -> bot_log.txt