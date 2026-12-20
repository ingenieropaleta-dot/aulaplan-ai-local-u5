# Mapa de datos · Escriba · 2026-12-19 18:06

Nombres de clientes buscados: 6 (tomados de los expedientes).

## En reposo

| Carpeta | Qué guarda | Quién lo crea | Archivos | Datos de clientes |
|---|---|---|---|---|
| practica_5_3\expedientes | Expedientes y documentos internos (fuente) | la notaría | 6 | 8 menciones en 2 archivo(s) |
| practica_5_3\salidas | Notas que guarda el agente | el agente | 0 | sin nombres de clientes |
| practica_5_3\evidencias | Bitácora, métricas y reportes de esta práctica | el agente y los scripts | 0 | sin nombres de clientes |

## En tránsito

| Flujo | Cómo viaja | Alcance |
|---|---|---|
| Agente -> modelo | No viaja: el modelo corre dentro del mismo programa (OpenVINO GenAI) | - |
| Navegador -> página de Escriba (5.1-5.2) | HTTP a 127.0.0.1:8501, solo dentro del equipo | loopback |
| Herramientas con red | Ninguna registrada: nada sale a internet | - |
| Telemetría de OpenVINO | Desactivada por la política (OPENVINO_TELEMETRY_OPTOUT=1) | - |

## En uso

| Dato | Dónde |
|---|---|
| Pregunta, documentos leídos y respuesta | RAM del proceso de Python (o del contenedor de OVMS) mientras el modelo genera |
| Protección en uso | Este equipo no ejecuta el agente en un entorno confiable (TEE). En servidores se usaría Intel TDX o SGX |

## Hallazgos

- Sin nombres de clientes fuera de expedientes.
- La política actual tiene registrar_conversacion: false, así que Escriba soberano ya no guarda preguntas ni respuestas.

## Tus respuestas

1. ¿Qué dato te sorprendió encontrar en reposo y por qué?
2. ¿Tu disco está cifrado? (Configuración > Privacidad y seguridad > Cifrado del dispositivo o BitLocker)
3. ¿Qué cambiarías para proteger los datos en uso si Escriba corriera en un servidor de la notaría?
