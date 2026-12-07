# Tareas de implementación

## Fase 1: operaciones en memoria

- [x] Crear la lista `todos` en memoria.
- [x] Implementar `add_one_task(title)`.
- [x] Validar que el título no quede vacío después de recortar espacios.
- [x] Implementar `print_list()` con posiciones iniciadas en 1.
- [x] Mostrar un mensaje claro cuando la lista esté vacía.
- [x] Implementar `delete_task(number_to_delete)`.
- [x] Validar que la posición sea un entero y esté dentro del rango.
- [x] Verificar que las posiciones se recalculen después de eliminar una tarea.

## Fase 2: persistencia CSV

- [x] Definir `todos.csv` como ruta relativa al directorio de trabajo.
- [x] Implementar `save_todos()` con el módulo `csv` y codificación UTF-8.
- [x] Escribir una tarea por fila y sin cabecera.
- [x] Guardar primero en un archivo temporal y reemplazar el destino solo al finalizar.
- [x] Eliminar cualquier archivo temporal si falla la escritura.
- [x] Implementar `load_todos()`.
- [x] Tratar un archivo inexistente como una lista vacía.
- [x] Tratar un archivo vacío como una lista vacía.
- [x] Validar que cada fila tenga una sola columna.
- [x] Rechazar títulos vacíos dentro del CSV.
- [x] Conservar la lista en memoria si la carga falla.
- [x] Verificar comas, comillas, tildes y saltos de línea.

## Fase 3: interfaz CLI

- [x] Cargar las tareas al iniciar la aplicación.
- [x] Crear el menú con opciones para añadir, listar, eliminar, guardar, recargar y salir.
- [x] Permitir añadir varias tareas durante una misma ejecución.
- [x] Convertir entradas no numéricas de eliminación en un mensaje de error.
- [x] Mostrar errores sin terminar el programa ante una entrada inválida.
- [x] Guardar automáticamente después de añadir una tarea.
- [x] Guardar automáticamente después de eliminar una tarea.
- [x] Mantener un indicador de cambios pendientes si falla el guardado.
- [x] Permitir reintentar el guardado pendiente.
- [x] Confirmar antes de descartar cambios al recargar.
- [x] Confirmar antes de descartar cambios al salir.
- [x] Gestionar EOF e interrupciones intentando guardar cambios pendientes.
- [x] Proteger el inicio de la aplicación con `if __name__ == '__main__'`.

## Fase 4: documentación y verificación

- [x] Actualizar el README con los requisitos de Python.
- [x] Documentar el comando para ejecutar la aplicación.
- [x] Documentar las opciones disponibles en el menú.
- [x] Documentar la ubicación y el formato de `todos.csv`.
- [ ] Documentar el comportamiento ante errores y cambios pendientes.
- [ ] Verificar una ejecución completa en dos sesiones consecutivas.
- [ ] Verificar el flujo añadir, listar, eliminar, guardar y cargar.
