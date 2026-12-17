# Corrección de destellos al cambiar efectos y colores

Se corrigió la salida de LUMA: el callback ya no omite el fotograma cuando una petición HTTP mantiene ocupado el mutex del motor. Conserva siempre una copia completa del último fotograma publicado por el bucle principal. Esto impide mostrar temporalmente el color base de los segmentos WLED durante esas operaciones.

Se recompiló e instaló únicamente la aplicación por USB, con verificación de hash. No se reescribió LittleFS. Se conservaron los 150 LED, GPIO23, límite 1000 mA, brillo máximo 5 %, escenas, interfaz, inicio automático y QR.

Prueba ejecutada en la placa: 18 cambios RGB con 30 consultas web simultáneas; todos confirmados y sin reinicios. La configuración exportada antes y después de esa prueba coincidió. Se dejó un recorrido azul temporal para la comprobación visual del usuario; no modifica el inicio automático guardado.

La verificación visual de ausencia de destellos requiere confirmación del usuario. Los valores por API no son una medición de la señal eléctrica.

Confirmación del usuario: al cambiar colores y efectos desde la app, los destellos amarillos ya no aparecen.
