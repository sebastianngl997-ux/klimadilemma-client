@echo off
title Kommando ^& Kontrolle
cd /d "%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0start\server.ps1"
if errorlevel 1 pause
