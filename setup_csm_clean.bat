@echo off
echo 🎵 CSM (Sesame) - Setup Automatico Pulito
echo Seguendo documentazione ufficiale: https://github.com/SesameAILabs/csm
echo ========================================================================
echo.

cd /d "%~dp0"

REM Verifica Python 3.10
echo 1️⃣  Verifica Python 3.10...
python --version | findstr "Python 3.10" >nul
if %errorlevel% neq 0 (
    echo ❌ Python 3.10 richiesto! Versione attuale:
    python --version
    echo.
    echo 💡 Scarica Python 3.10 da: https://www.python.org/downloads/
    pause
    exit /b 1
)
echo ✅ Python 3.10 OK

REM Verifica Git
echo.
echo 2️⃣  Verifica Git...
git --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Git non trovato! 
    echo 💡 Installa Git da: https://git-scm.com/download/win
    pause
    exit /b 1
)
echo ✅ Git OK

REM Clone repository CSM ufficiale
echo.
echo 3️⃣  Clone repository CSM ufficiale...
if exist "csm" (
    echo ⚠️  Cartella csm già esistente, la rimuovo...
    rmdir /s /q csm
)

git clone https://github.com/SesameAILabs/csm.git
if %errorlevel% neq 0 (
    echo ❌ Errore clone repository
    pause
    exit /b 1
)
echo ✅ Repository CSM clonato

REM Entra nella cartella csm
cd csm

REM Crea ambiente virtuale (ESATTO come documentazione)
echo.
echo 4️⃣  Creazione ambiente virtuale...
python -m venv .venv
if %errorlevel% neq 0 (
    echo ❌ Errore creazione ambiente virtuale
    pause
    exit /b 1
)
echo ✅ Ambiente virtuale creato

REM Attiva ambiente virtuale
echo.
echo 5️⃣  Attivazione ambiente virtuale...
call .venv\Scripts\activate.bat

REM Aggiorna pip
echo.
echo 6️⃣  Aggiornamento pip...
python -m pip install --upgrade pip
if %errorlevel% neq 0 (
    echo ❌ Errore aggiornamento pip
    pause
    exit /b 1
)
echo ✅ pip aggiornato

REM Installa dipendenze CSM (ESATTO come documentazione)
echo.
echo 7️⃣  Installazione dipendenze CSM...
echo    (Questo può richiedere diversi minuti...)
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ❌ Errore installazione dipendenze CSM
    echo 💡 Controlla connessione internet e requirements.txt
    pause
    exit /b 1
)
echo ✅ Dipendenze CSM installate

REM Fix Windows: triton-windows (IMPORTANTE!)
echo.
echo 8️⃣  Fix Windows: triton-windows...
pip install triton-windows
if %errorlevel% neq 0 (
    echo ⚠️  Warning: triton-windows non installato (potrebbe causare errori)
) else (
    echo ✅ triton-windows installato
)

REM Installa huggingface-hub se non presente
echo.
echo 9️⃣  Verifica huggingface-hub...
pip show huggingface-hub >nul 2>&1
if %errorlevel% neq 0 (
    pip install huggingface-hub
    echo ✅ huggingface-hub installato
) else (
    echo ✅ huggingface-hub già presente
)

REM Variabile ambiente per Mimi (IMPORTANTE!)
echo.
echo 🔟 Setup variabile ambiente NO_TORCH_COMPILE...
set NO_TORCH_COMPILE=1
echo ✅ NO_TORCH_COMPILE=1 impostata

REM Copia test file
echo.
echo 1️⃣1️⃣ Copia test file...
copy "..\test_csm_basic.py" "test_csm_basic.py" >nul 2>&1
if exist "test_csm_basic.py" (
    echo ✅ test_csm_basic.py copiato
) else (
    echo ⚠️  test_csm_basic.py non trovato, crealo manualmente
)

echo.
echo ========================================================================
echo ✅ SETUP CSM COMPLETATO!
echo ========================================================================
echo.
echo 🎯 PROSSIMI PASSI MANUALI:
echo.
echo 1️⃣  LOGIN HUGGING FACE:
echo    huggingface-cli login
echo    (Usa token da: https://huggingface.co/settings/tokens)
echo.
echo 2️⃣  RICHIEDI ACCESSO MODELLI:
echo    • https://huggingface.co/meta-llama/Llama-3.2-1B
echo    • https://huggingface.co/sesame/csm-1b
echo    (Clicca "Request access" su entrambi)
echo.
echo 3️⃣  TEST CSM:
echo    set NO_TORCH_COMPILE=1
echo    python test_csm_basic.py
echo.
echo 📁 CARTELLE CREATE:
echo    .\csm\.venv\     - Ambiente virtuale
echo    .\csm\           - Repository CSM
echo.
echo 🔧 SE HAI PROBLEMI:
echo    Leggi README_CSM_CLEAN.md per troubleshooting
echo.
echo 💡 IMPORTANTE:
echo    - Sempre attiva ambiente: .venv\Scripts\activate
echo    - Sempre imposta: set NO_TORCH_COMPILE=1
echo    - Sempre esegui da cartella csm\
echo.
pause