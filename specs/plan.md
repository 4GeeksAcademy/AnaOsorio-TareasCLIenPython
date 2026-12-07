# Plan de implementación

Implementar y verificar una fase cada vez, sin dependencias externas.

## 1. Operaciones en memoria: completada

- Crear `todos.py` con una lista ordenada de títulos.
- Implementar `add_one_task`, `print_list` y `delete_task` con validaciones.
- Comprobar múltiples altas, títulos vacíos, lista vacía, eliminación, renumeración y posiciones inválidas.

## 2. Persistencia CSV: pendiente

- Implementar `save_todos` con `csv`, UTF-8 y `newline=''`; escribir primero en un archivo temporal del mismo directorio y reemplazar el destino al terminar.
- Implementar `load_todos` sin reemplazar la lista activa hasta haber validado todo el archivo. Tratar un archivo inexistente o vacío como lista vacía.
- Verificar en un directorio temporal la conservación del orden y de títulos con comas, comillas, tildes y saltos de línea.
- Comprobar CSV malformado y errores de lectura o escritura; verificar que no se pierden la lista activa ni el archivo anterior.

## 3. Interfaz CLI: pendiente

- Cargar al iniciar y presentar un menú con añadir, listar, eliminar, guardar, recargar y salir.
- Guardar automáticamente después de cada cambio y gestionar entradas inválidas y errores sin terminar inesperadamente.
- Controlar cambios pendientes cuando falle el guardado; permitir reintentos y confirmar antes de descartarlos. Gestionar EOF e interrupciones sin bucles infinitos.
- Proteger el punto de entrada con `if __name__ == '__main__'` para que importar el módulo no inicie la interfaz.
- Verificar dos sesiones consecutivas, la recarga y el guardado explícitos, las entradas inválidas y los fallos de escritura.

## 4. Documentación: pendiente

- Actualizar el README con los requisitos de Python, el comando de ejecución, las opciones del menú, la ubicación del CSV y el tratamiento de errores.