---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Hazme el diagrama de arquitectura de una tienda en línea ficticia en AWS. Los clientes entran desde el navegador y desde una app móvil. El sitio se sirve con CloudFront desde S3, y las peticiones van a API Gateway y de ahí a una función Lambda de pedidos, que guarda en DynamoDB y cobra en una pasarela de pagos externa. Cuando el pago se aprueba, publica un evento en una cola SQS; otra Lambda lee la cola y manda el correo de confirmación con un servicio de correo externo. No tengo preferencias de formato, usa los valores por defecto. Guarda los archivos en la carpeta actual.
