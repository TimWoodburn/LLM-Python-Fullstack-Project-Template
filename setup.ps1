# 100% Host-Isolated Setup Script (PowerShell)

Write-Host "Initializing Appliance-Grade Setup..." -ForegroundColor Cyan
docker compose --profile toolkit run --rm setup
Write-Host "Setup Complete. Run 'docker compose --profile dev up -d' to start." -ForegroundColor Green
