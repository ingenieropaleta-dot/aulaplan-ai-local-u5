```
=== Revisión de red · Escriba · 2026-12-19 18:56 ===

ENTRANTE · ¿quién puede llegar al agente o al modelo?
  Nada escucha en los puertos 8000 ni 8501 ahora mismo.
  (Inicia OVMS con scripts\iniciar_ovms.ps1 para revisarlo encendido.)
  Puertos publicados por Docker para ovms-notaria: el contenedor ovms-notaria no está corriendo

SALIENTE · ¿a dónde puede llegar el agente?
  Regla por defecto: NEGAR · destinos permitidos: ninguno
  consultar_tipo_cambio    -> api.frankfurter.dev    no registrada (el agente no la conoce) · destino bloqueado

PRUEBA · una herramienta intenta salir a internet
  [BLOQUEADA] Conexión bloqueada por la política: api.frankfurter.dev no está en destinos_red_permitidos.
  [BLOQUEADA] Conexión bloqueada: ejemplo-sin-cifrar.com no usa HTTPS.
  Cada intento quedó en evidencias\auditoria.jsonl (python auditoria.py para verlos)

Resultado: sin riesgos de exposición entrante
```
