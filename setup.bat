@echo off
REM Binance Futures Trading Bot - Windows Setup Script

echo ================================================
echo   Binance Futures Trading Bot - Setup
echo ================================================
echo.

REM Check Python installation
echo 1. Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo    X Python not found. Please install Python 3.8 or higher.
    pause
    exit /b 1
)
for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo    √ Python found: %PYTHON_VERSION%

REM Create virtual environment
echo.
echo 2. Creating virtual environment...
if exist venv (
    echo    ! Virtual environment already exists. Skipping...
) else (
    python -m venv venv
    echo    √ Virtual environment created
)

REM Activate virtual environment
echo.
echo 3. Activating virtual environment...
call venv\Scripts\activate.bat
echo    √ Virtual environment activated

REM Install dependencies
echo.
echo 4. Installing dependencies...
pip install -q --upgrade pip
pip install -q -r requirements.txt
echo    √ Dependencies installed

REM Create .env file
echo.
echo 5. Checking environment configuration...
if exist .env (
    echo    ! .env file already exists. Skipping...
) else (
    copy .env.example .env >nul
    echo    √ Created .env file from template
    echo.
    echo    !!! IMPORTANT: Edit .env file and add your API credentials!
)

REM Create logs directory
echo.
echo 6. Setting up logs directory...
if not exist logs mkdir logs
echo    √ Logs directory ready

echo.
echo ================================================
echo   Setup Complete! √
echo ================================================
echo.
echo Next steps:
echo.
echo 1. Edit .env file with your Binance Testnet API credentials
echo    Get keys from: https://testnet.binancefuture.com/
echo.
echo 2. Activate the virtual environment:
echo    venv\Scripts\activate
echo.
echo 3. Set environment variables (in same terminal):
echo    set BINANCE_API_KEY=your_key
echo    set BINANCE_API_SECRET=your_secret
echo.
echo 4. Test the connection:
echo    python cli.py test
echo.
echo 5. Place your first order:
echo    python cli.py order -s BTCUSDT -sd BUY -t MARKET -q 0.001
echo.
echo For more information, see README.md
echo.
pause
