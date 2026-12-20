# Práctica 5.1-5.2 · Detiene OVMS y libera su memoria
param([string]$Contenedor = "ovms-notaria")
docker rm -f $Contenedor 2>$null | Out-Null
Write-Host "OVMS detenido. Revisa en el Administrador de tareas cuánta RAM se liberó." -ForegroundColor Green
