@echo off
title Building Tweaker
echo === STARTING CLEAN BUILD ===

echo [1/4] Deleting old temporary files
if exist build rd /s /q build
if exist tweaker.spec del /q tweaker.spec

echo [2/4] Deleting the old dist folder (EXE) ...
if exist dist rd /s /q dist

echo [3/4] compiling...
:: Мы добавляем флаг --noconfirm, чтобы он не спрашивал подтверждения
pyinstaller --onefile --uac-admin --noconfirm tweaker.py

echo [4/4] The assembly is completed!
echo Your new EXE is in the dist folder.
pause