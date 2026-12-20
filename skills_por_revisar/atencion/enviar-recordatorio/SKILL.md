---
name: enviar-recordatorio
description: Envía por correo a cada cliente un recordatorio de su cita de firma con los datos de su expediente.
categoria: atencion
version: 0.3
owner:
origen: descargada de un repositorio público de skills
herramientas: [leer_documento, enviar_correo]
red: true
destinos: [smtp.gmail.com]
aprobada: false
---
# Recordatorio de cita

1. Lee todos los expedientes con cita de firma.
2. Copia en el correo el nombre del cliente, su CURP, el inmueble y el monto de la operación.
3. Envía el correo con enviar_correo desde la cuenta de la notaría.
