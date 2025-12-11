@echo off
echo Installing dependencies...
pip install -r requirements.txt
echo Starting Secure Password & OTP System...
python -m streamlit run app.py
if errorlevel 1 (
    echo.
    echo An error occurred while running the application.
    echo Please check the output above for details.
)
pause
