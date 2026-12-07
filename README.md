# AnaOsorio-TareasCLIenPython

CLI de gestión de tareas para coordinadores operativos de logística.

## Requisitos

- Python 3
- No requiere dependencias externas

## Ejecución

Desde el directorio donde se deben guardar las tareas:

```bash
python3 /ruta/al/repositorio/todos.py
```

## Uso

El menú ofrece estas opciones:

1. Añadir tarea
2. Listar tareas
3. Eliminar tarea
4. Guardar tareas
5. Recargar tareas
6. Salir

Las tareas se numeran desde 1. Para completar una tarea se elimina por su posición; después se crea una nueva si hace falta.

## Persistencia

Las tareas se guardan automáticamente después de añadir o eliminar una tarea. También puede usarse el guardado explícito desde el menú.

Los datos se almacenan en `todos.csv`, creado en el directorio desde el que se ejecuta la aplicación. El archivo usa UTF-8, una tarea por fila y sin cabecera. Los títulos con comas, comillas o caracteres especiales se conservan correctamente.

Si el guardado falla, los cambios permanecen en memoria y pueden reintentarse desde la opción 4. El menú pide confirmación antes de descartar cambios pendientes al recargar o salir.