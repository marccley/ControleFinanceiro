@echo off
setlocal

echo Atualizando versao via Git Tags...
for /f "delims=" %%i in ('python -m setuptools_scm') do set VERSAO=%%i

if "%VERSAO%"=="" (
    echo Erro: Nao foi possivel obter a versao.
    exit /b 1
)

echo ==========================================
echo Versao detectada: %VERSAO%
echo ==========================================
echo.
echo Escolha o alvo da compilacao:
echo [1] Desktop (Windows EXE)
echo [2] Sair
set /p OPCAO="Digite o numero e pressione Enter: "

if "%OPCAO%"=="1" goto BUILD_DESKTOP
if "%OPCAO%"=="2" goto FIM
echo Opcao invalida.
exit /b 1

:BUILD_DESKTOP
echo.
echo Compilando Desktop: ControleFinanceiro-%VERSAO%.exe...
call pyinstaller --noconfirm --onefile --windowed ^
    --name "ControleFinanceiro-%VERSAO%" ^
    --icon "assets/icone.ico" ^
    --add-data "assets;assets" ^
    --add-data "src/.env;src" ^
    main.py

:FIM
echo.
echo ==========================================
echo Processo finalizado!
echo ==========================================
pause
