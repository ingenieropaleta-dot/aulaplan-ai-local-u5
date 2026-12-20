# SOVEREIGNTY - AulaPlan AI Local (Colegio Valle Verde)

## Afirmación de localidad
Agente con **inferencia local** y **capacidad de operación sin red (offline-capable)** durante la ejecución. Una vez instalados Python, librerías y el modelo, las consultas sobre datos sintéticos escolares no salen del equipo.

## Resultado de la prueba de soberanía (2026-12-19)
- Decisión: **PASA** (18 controles · 0 fallas · 0 avisos)
- Prueba con red bloqueada: 36.4 s · 0 intentos de salida
- Exposición entrante: sin puertos escuchando en 8000 ni 8501 (0 riesgos)
- Política firmada: válida (`politica.yaml` + `politica.lock`); `gobernanza` con dueño asignado
- Paquete reproducible: `dist\escriba_soberano_v1.0.0.zip` (36 archivos, 64 librerías en `requirements.lock`, `sbom.cdx.json` y `MODELOS.md`)

## Mitigación implementada (antes y después)
- Antes: `registro_modelo.jsonl` guardaba texto plano y OpenVINO tenía telemetría activa.
- Después: `registrar_conversacion: false`, `telemetria: desactivada` (`OPENVINO_TELEMETRY_OPTOUT=1`), `destinos_red_permitidos: []` y aprobación humana para `guardar_nota`.

## Aprendizajes y limitación
1. Correr un modelo en local no garantiza soberanía por sí solo: logs, herramientas y telemetría también deben controlarse.
2. Las herramientas deterministas compensan los errores que un modelo pequeño cuantizado (INT4) puede cometer al leer documentos.
3. Limitación: la inferencia en CPU es lenta (~35 s) y el equipo no cuenta con TEE (Intel TDX/SGX) para cifrar datos en uso.
