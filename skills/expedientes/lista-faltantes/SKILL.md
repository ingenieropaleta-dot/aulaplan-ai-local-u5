---
name: lista-faltantes
description: Revisa un expediente y lista los documentos o trámites que faltan, están pendientes o incompletos antes de la firma.
categoria: expedientes
version: 1.2
owner: Lic. Daniel Mora
origen: Notaría 23 (interna)
herramientas: [revisar_pendientes, guardar_nota]
red: false
aprobada: true
recursos: [plantilla.md]
ejemplos:
  - "¿Qué le falta al expediente EXP-2026-031?"
  - "¿Qué documentos están pendientes?"
  - "Lista de faltantes del testamento"
---
# Lista de faltantes de un expediente

1. Usa revisar_pendientes con el número del expediente, exactamente así:
   {"herramienta": "revisar_pendientes", "argumentos": {"nombre": "EXP-2026-031"}}
   Esa herramienta ya revisa el expediente renglón por renglón: no lo leas tú.
2. Responde con la lista tal como la regresó la herramienta, un faltante por renglón.
   No agregues ni quites documentos.
3. Si te piden guardarla y todavía no tienes la lista, primero usa revisar_pendientes.
   Después usa guardar_nota con esa lista real y el formato de plantilla.md.
   El nombre del archivo es el número del expediente más _faltantes, por ejemplo EXP-2026-031_faltantes.txt.
4. Termina con: "Borrador para revisión del abogado responsable."
