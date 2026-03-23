Write-Host "BetMind AI backend kurulumu basliyor..."

cd H:\betmind-ai

if (Test-Path .venv) {
    Remove-Item -Recurse -Force .venv
}

python -m venv .venv

$pythonPath="H:\betmind-ai\.venv\Scripts\python.exe"

& $pythonPath -m ensurepip --upgrade
& $pythonPath -m pip install --upgrade pip

& $pythonPath -m pip install fastapi uvicorn sqlalchemy pydantic-settings passlib python-jose email-validator python-multipart

Write-Host "Kurulum tamamlandi."