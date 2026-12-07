# Especificación: CLI de tareas

## Objetivo

Ofrecer a coordinadores operativos de logística una herramienta local de terminal para registrar tareas pendientes, consultarlas y eliminar las completadas. Las tareas deben conservarse entre ejecuciones.

## Alcance y restricciones

- Usar únicamente la librería estándar de Python.
- Mantener las tareas en una lista ordenada de títulos en memoria.
- No incluir edición directa: para cambiar una tarea se elimina y se crea otra.
- No se requieren identificadores permanentes ni uso concurrente por varios usuarios.

## Funciones

- `add_one_task(title)`: añadir varias tareas durante una misma ejecución; eliminar espacios en los extremos y rechazar títulos vacíos.
- `print_list()`: mostrar las tareas en orden, numeradas desde 1, o informar de que la lista está vacía.
- `delete_task(number_to_delete)`: eliminar la tarea en la posición indicada; rechazar posiciones no enteras o fuera de rango. Las posiciones se recalculan al listar.
- `save_todos()`: guardar las tareas actuales en `todos.csv` usando UTF-8 y el módulo `csv`, con una columna por tarea y sin cabecera. Los títulos con comas, comillas o caracteres especiales deben conservarse.
- `load_todos()`: reconstruir la lista desde el CSV. Un archivo inexistente o vacío representa una lista vacía. Si el CSV está malformado o tiene filas con un número incorrecto de columnas, informar del error sin sustituir la lista actual.

## Interfaz y persistencia

- Al iniciar, cargar `todos.csv` desde el directorio de trabajo actual.
- Ofrecer opciones para añadir, listar, eliminar, guardar, recargar y salir. La entrada no numérica para eliminar debe mostrar un error claro.
- Guardar automáticamente después de añadir o eliminar, además de permitir el guardado explícito.
- Guardar mediante un archivo temporal en el mismo directorio y reemplazar el CSV solo tras una escritura correcta. Informar de los errores y conservar los cambios en memoria.
- Si falla el guardado, permitir reintentar y confirmar antes de descartar cambios pendientes al recargar o salir. Ante EOF o una interrupción, intentar guardar los cambios pendientes e informar si falla.

## Criterios de aceptación

- Las tareas aparecen en orden y con posiciones consecutivas después de cada eliminación.
- Las entradas vacías y las posiciones inválidas no modifican la lista.
- Los títulos guardados y cargados coinciden, incluidos caracteres especiales.
- Una segunda ejecución recupera las tareas guardadas en la primera.
- Los errores de lectura o escritura no se presentan como operaciones exitosas ni destruyen silenciosamente datos existentes.