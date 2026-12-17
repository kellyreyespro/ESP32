# API LUMA 2.0

Base: `http://4.3.2.1/api/`. JSON UTF-8. El historial no forma parte de esta entrega.

| Método | Ruta | Uso |
|---|---|---|
| GET | status, health | Estado confirmado, frame de 150 colores, RAM, flash, arranque y clientes |
| POST | auth | `{ "pin": "..." }`; devuelve token administrativo de 8 horas |
| GET | config, scenes, startup, user-interface | Recurso `{ revision, value }` |
| PATCH | config | Ajustar mapeo dentro de la instalación protegida; requiere PIN |
| POST | scenes | Guardar colección con IDs; usuario solo modifica sus escenas |
| PUT | startup | Cambiar inicio si la política permite al usuario |
| PUT | user-interface | Guardar botones y permisos; requiere PIN |
| POST | play | `{ sceneId }` o `{ scene }`; reproducción autónoma |
| POST | preview | `{ scene, duration? }`; no guarda la escena |
| POST | stop | Apagar |
| POST | pause | `{ paused: true/false }` |
| POST | brightness | `{ brightness: 1..5 }`; cambio temporal |
| POST | startup-test | Ejecutar la configuración de inicio guardada |
| POST | time | `{ epoch: milisegundos }`; reloj local opcional |
| GET | backup | Exportar recursos; requiere PIN |
| GET | wled-read | Lectura de estado y efectos WLED compatibles |
| POST | wled-state | Efectos WLED mediante filtro de campos; requiere PIN |
| POST | render-test | Evaluación de fotograma sin modificar las luces; requiere PIN |
| WS | /ws | Difusión de `{ luma: estado }` aproximadamente cada segundo |

Cabeceras: `Authorization: Bearer TOKEN`, `X-Luma-Session: identificador`. Las escrituras persistentes envían `{ "revision": actual, "value": nuevo }`; una revisión antigua recibe **409** con el recurso actual. Se validan permisos en el servidor. El cliente hace una combinación de tres versiones y solicita resolver conflictos sobre el mismo elemento. Los comandos antiguos por WebSocket están bloqueados; el canal difunde estado y las mutaciones pasan por la API.

Errores: 400 JSON inválido, 401 falta PIN, 403 política restringida, 404 recurso inexistente, 405 método incorrecto, 409 revisión antigua, 413 tamaño excesivo, 422 contenido inválido, 429 límite de intentos de PIN, 503 ocupado/memoria insuficiente, 507 falta de almacenamiento. El cliente reintenta respuestas 503 transitorias.

El servidor admite un máximo de 24 peticiones en cola y protege memoria disponible. La red no tiene conexión de estación configurada hacia otras redes. El punto de acceso usa 4.3.2.1 y DNS cautivo.
