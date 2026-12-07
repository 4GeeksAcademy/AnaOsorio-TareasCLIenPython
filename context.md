# Contexto de implementación

## Estado del proyecto

- Repositorio iniciado; solo existían el README y el control de versiones.
- `todos.py` contiene el modelo en memoria y las operaciones iniciales.
- La persistencia CSV está implementada.
- El bucle CLI todavía no está implementado.

## Arquitectura

- Archivo principal previsto: `todos.py`.
- Datos en memoria: `todos`, una lista de cadenas donde el orden representa la posición visible.
- Persistencia: `todos.csv` en el directorio desde el que se ejecuta la aplicación.
- Posiciones visibles: comienzan en 1 y se recalculan después de eliminar una tarea.

## Funciones implementadas

- `add_one_task(title)`: elimina espacios extremos y rechaza títulos vacíos.
- `print_list()`: muestra tareas numeradas o informa que la lista está vacía.
- `delete_task(number_to_delete)`: valida posición entera y rango antes de eliminar.
- `save_todos()`: escribe el CSV mediante un archivo temporal y reemplazo seguro.
- `load_todos()`: carga una columna por tarea, valida cada fila y reemplaza la memoria solo después de una carga válida.

## Persistencia

- Formato: CSV UTF-8 sin cabecera y una tarea por fila.
- Uso de `csv.reader` y `csv.writer` para conservar comas, comillas y caracteres especiales.
- Archivo inexistente o vacío: se interpreta como una lista vacía.
- CSV malformado: fila con más de una columna o título vacío produce `ValueError` sin sustituir `todos`.
- Escritura: archivo temporal en el mismo directorio, seguido de `os.replace`; los temporales se eliminan si ocurre un error.

## Fases pendientes

- Construir el menú interactivo con añadir, listar, eliminar, guardar, recargar y salir.
- Cargar automáticamente al iniciar.
- Guardar automáticamente después de cambios y mantener una indicación de cambios pendientes si falla.
- Confirmar antes de descartar cambios al recargar o salir.
- Gestionar EOF e interrupciones sin dejar procesos activos.
- Documentar ejecución y uso en el README.

## Reglas de desarrollo

- Usar únicamente la librería estándar de Python.
- No añadir edición directa de tareas ni identificadores permanentes.
- Mantener cambios pequeños y verificar cada fase de forma aislada.
- No iniciar la interfaz al importar `todos.py`: usar `if __name__ == '__main__'`.

## Especificaciones relacionadas

- [specs.md](specs.md)
- [plan.md](plan.md)
