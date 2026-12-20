---
name: cotizar-servicio
description: Da el arancel de referencia de un servicio notarial, cuánto cuesta, y explica qué impuestos y derechos se cobran aparte.
categoria: atencion
version: 1.2
owner: Lic. Patricia Herrera Solís
origen: Notaría 23 (interna)
herramientas: [consultar_arancel]
red: false
aprobada: true
ejemplos:
  - "¿Cuánto cuesta un testamento?"
  - "¿Cuánto cobran por una compraventa?"
  - "Precio de un poder general"
---
# Cotizar un servicio

1. Usa consultar_arancel con el nombre del servicio, exactamente así:
   {"herramienta": "consultar_arancel", "argumentos": {"servicio": "testamento"}}
2. Responde el arancel tal como lo regresó la herramienta, sin hacer cálculos ni cambiar cifras.
   Si es un porcentaje (como la compraventa), escribe la regla completa y aclara que la notaria hace el cálculo.
3. Menciona solo los impuestos o derechos que regresó la herramienta. No inventes otros.
4. Termina con: "Es un arancel de referencia; la cotización final la entrega la notaria."
