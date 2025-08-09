Write-Host "[0] Resetting Users..." -ForegroundColor Yellow
(Invoke-WebRequest -Uri "http://127.0.0.1:5000/reset" -Method POST).Content

Write-Host "[1] Creating User..." -ForegroundColor Yellow
$response = Invoke-WebRequest -Uri "http://127.0.0.1:5000/users" `
-Method POST `
-Body '{"name":"Test User","email":"testuser@example.com"}' `
-ContentType "application/json"
$response.Content

Write-Host "[2] Listing Users..." -ForegroundColor Yellow
$response = Invoke-WebRequest -Uri "http://127.0.0.1:5000/users" -Method GET
$response.Content

$users = $response.Content | ConvertFrom-Json
$userId = $users[0].id
Write-Host "First user ID: $userId"

Write-Host "[3] Getting User by ID..." -ForegroundColor Yellow
$response = Invoke-WebRequest -Uri "http://127.0.0.1:5000/users/$userId" -Method GET
$response.Content

Write-Host "[4] Updating User..." -ForegroundColor Yellow
$response = Invoke-WebRequest -Uri "http://127.0.0.1:5000/users/$userId" `
-Method PUT `
-Body '{"name":"Updated Test User"}' `
-ContentType "application/json"
$response.Content

Write-Host "[5] Deleting User..." -ForegroundColor Yellow
Invoke-WebRequest -Uri "http://127.0.0.1:5000/users/$userId" -Method DELETE
Write-Host "User deleted." -ForegroundColor Green

Write-Host "[6] Final List of Users..." -ForegroundColor Yellow
$response = Invoke-WebRequest -Uri "http://127.0.0.1:5000/users" -Method GET
$response.Content

Write-Host "=== Test Completed ===" -ForegroundColor Cyan
