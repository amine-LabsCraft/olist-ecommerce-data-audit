@echo off
REM Compile rapport_final.tex en PDF avec pdflatex (deux passes pour le sommaire et les references)
cd /d "%~dp0"
where pdflatex >nul 2>&1
if errorlevel 1 (
    echo [ERREUR] pdflatex non trouve. Installer MiKTeX : https://miktex.org/download
    echo Alternative : ouvrir rapport_final.tex sur https://www.overleaf.com
    pause
    exit /b 1
)
pdflatex -interaction=nonstopmode rapport_final.tex
pdflatex -interaction=nonstopmode rapport_final.tex
echo.
echo [OK] PDF genere : rapport_final.pdf
pause
