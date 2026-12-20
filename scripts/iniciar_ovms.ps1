# Práctica 5.1-5.2 · Sirve los modelos con OpenVINO Model Server en localhost:8000
# Uso (desde la carpeta de la práctica): powershell -ExecutionPolicy Bypass -File scripts\iniciar_ovms.ps1
param(
    [string]$Contenedor = "ovms-notaria",
    [string]$Imagen = "openvino/model_server:2026.5.0"
)
$Practica = Split-Path -Parent $PSScriptRoot
$Repo = Join-Path (Split-Path -Parent $Practica) "ovms\models"
if (-not (Test-Path (Join-Path $Repo "config.json"))) {
    Write-Host "No encuentro $Repo\config.json. Corre primero el kit de preparación (PREPARAR_TODO.bat)." -ForegroundColor Red
    exit 1
}
docker info --format "ok" 2>$null | Out-Null
if ($LASTEXITCODE -ne 0) { Write-Host "Docker no responde: abre Docker Desktop y espera 'Engine running'." -ForegroundColor Red; exit 1 }

docker rm -f $Contenedor 2>$null | Out-Null
Write-Host "`n== Iniciando OVMS ($Contenedor) ==" -ForegroundColor Cyan
$inicio = Get-Date
docker run -d --rm --name $Contenedor -p "127.0.0.1:8000:8000" -v "${Repo}:/workspace:ro" `
    $Imagen --rest_port 8000 --config_path /workspace/config.json | Out-Null
if ($LASTEXITCODE -ne 0) { Write-Host "Docker no pudo iniciar el contenedor (¿puerto 8000 ocupado?)." -ForegroundColor Red; exit 1 }

Write-Host "Cargando los modelos en memoria..."
for ($s = 0; $s -lt 300; $s += 3) {
    Start-Sleep -Seconds 3
    try {
        $r = Invoke-WebRequest -UseBasicParsing -TimeoutSec 3 "http://localhost:8000/v1/config"
        if (([regex]::Matches($r.Content, "AVAILABLE")).Count -ge 2) {
            $seg = [int]((Get-Date) - $inicio).TotalSeconds
            Write-Host "`nOVMS listo en http://localhost:8000/v3 · tardó $seg s en cargar los modelos." -ForegroundColor Green
            Write-Host "Solo escucha en 127.0.0.1: ninguna otra computadora de la red puede usarlo."
            docker stats --no-stream --format "Memoria del contenedor: {{.MemUsage}}" $Contenedor
            exit 0
        }
    } catch { }
    Write-Host -NoNewline "."
}
Write-Host "`nLos modelos no terminaron de cargar. Últimas líneas del registro:" -ForegroundColor Yellow
docker logs --tail 30 $Contenedor
