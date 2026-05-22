# AuraFit Development Startup Script

# 1. Set environment variables
$env:PYTHONPATH="."

# 2. Run Database Seeding
Write-Host "Checking and Seeding database..." -ForegroundColor Green
python scripts/seed.py

# 3. Start Development Server
Write-Host "Launching AuraFit Dev Console at http://localhost:8000 ..." -ForegroundColor Cyan
python -m uvicorn src.main:app --reload --port 8000
