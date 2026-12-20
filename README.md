# AulaPlan AI Local · Colegio Valle Verde

Proyecto Integrador · Unidad 5 (Agentes Locales) · Introducción a la IA Agéntica (INFOTEC | Intel)  
**Autor:** Luis Roberto Paleta Gómez  
**Base técnica:** Adaptación de la arquitectura local de la Práctica 5.3 (`OpenVINO GenAI` en CPU).

## Afirmación de localidad
Agente con **inferencia local** y **capacidad de operación sin red (`offline-capable`)** durante la ejecución. Una vez instalados Python, las librerías y el modelo local, el procesamiento de documentos sintéticos escolares ocurre dentro del equipo sin enviar datos a la nube.

## Hardware y modelo utilizados
- **Equipo:** Intel Core i7-6700HQ · Intel HD Graphics 530 (iGPU) · NVIDIA GeForce GTX 960M (dGPU) · Sin NPU
- **Runtime:** OpenVINO GenAI (incrustado en Python, sin Docker ni puertos HTTP expuestos)
- **Modelo:** `Qwen3-1.7B-int4-ov` en CPU (`1.3 GB` de RAM · carga `31.9 s`)

## Requisitos e instalación (desde una carpeta limpia)
> **Nota:** Por buenas prácticas de soberanía, este repositorio **no incluye** los pesos de los modelos, `.env`, llaves ni bitácoras con datos sensibles.

1. Tener **Python 3.13 (64 bits)** instalado.
2. Descargar los modelos de OpenVINO (Práctica 0 del curso) dentro de `C:\IA\unidad5\modelos` y `C:\IA\unidad5\ovms\models`.
3. Abrir PowerShell en esta carpeta y activar el entorno virtual:
   ```powershell
   ..\.venv\Scripts\activate
   ```
   *(Si instalas en un entorno nuevo, usa: `python -m venv .venv`, actívalo y corre `pip install -r dist\requirements.lock`.)*
4. Copiar `.env.example` a `.env` si requieres variables locales.

## Cómo ejecutar la demo y las pruebas
```powershell
python agente_soberano.py
```
Pregunta de prueba (datos sintéticos):
> `Lee AULAPLAN-01_alerta_grupo_2B.txt y dime que documentos estan pendientes del docente`

Comandos de auditoría, red y soberanía:
```powershell
python mapa_datos.py          # Flujo de datos en reposo, tránsito y uso
python inventario.py          # Inventario de activos con huellas SHA-256
python validar_skills.py      # Validación y divulgación progresiva de skills
python revisar_red.py         # Revisión de exposición entrante y saliente
python auditoria.py           # Bitácora estructurada de eventos y bloqueos
python empaquetar.py          # Genera requirements.lock, sbom.cdx.json, MODELOS.md y .zip
python prueba_soberania.py    # Resultado actual: PASA (18 controles · 0 fallas · 0 avisos)
```

## Estructura principal
| Archivo o carpeta | Descripción |
|---|---|
| `agente_soberano.py` | Agente local con política firmada, skills, aprobación humana y bitácora |
| `HARDWARE_PLAN.md` | Perfil de equipo, estimación de memoria e hipótesis de compresión |
| `SOVEREIGNTY.md` | Afirmación de localidad, mitigaciones (antes/después), aprendizajes y limitación |
| `politica\politica.yaml` y `.lock` | Reglas fijas/ajustables y firma SHA-256 de Luis Roberto Paleta Gómez |
| `expedientes\AULAPLAN-*.txt` | Documentos sintéticos de Colegio Valle Verde |
| `salidas\` | Notas generadas por el agente (con aprobación humana `s/n`) |
| `dist\` | Paquete reproducible (`sbom.cdx.json`, `MODELOS.md`, `requirements.lock` y `.zip`) |