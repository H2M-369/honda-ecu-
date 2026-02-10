@echo off
echo Running HondaECU from source...
echo Please wait for the application to start.
echo If you see a "Debug" popup when clicking Read, it means the code is updated.
set PATH=%~dp0;%PATH%
python src/__main__.py
pause
