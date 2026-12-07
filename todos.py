import csv
import os
import tempfile
from pathlib import Path

todos: list[str] = []
TODO_FILE = Path("todos.csv")


def add_one_task(title: str) -> None:
    title = title.strip()
    if not title:
        raise ValueError("El título de la tarea no puede estar vacío.")
    todos.append(title)


def print_list() -> None:
    if not todos:
        print("No hay tareas pendientes.")
        return

    for number, title in enumerate(todos, start=1):
        print(f"{number}. {title}")


def delete_task(number_to_delete: int) -> None:
    if not isinstance(number_to_delete, int) or isinstance(number_to_delete, bool):
        raise ValueError("La posición debe ser un número entero.")
    if not 1 <= number_to_delete <= len(todos):
        raise ValueError("La posición no corresponde a una tarea.")
    del todos[number_to_delete - 1]


def save_todos() -> None:
    TODO_FILE.parent.mkdir(parents=True, exist_ok=True)
    temporary_path: str | None = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            newline="",
            dir=TODO_FILE.parent,
            prefix=f".{TODO_FILE.name}.",
            delete=False,
        ) as temporary_file:
            temporary_path = temporary_file.name
            writer = csv.writer(temporary_file)
            writer.writerows([title] for title in todos)

        os.replace(temporary_path, TODO_FILE)
    except Exception:
        if temporary_path is not None:
            try:
                os.unlink(temporary_path)
            except FileNotFoundError:
                pass
        raise


def load_todos() -> None:
    if not TODO_FILE.exists():
        todos.clear()
        return

    loaded_tasks: list[str] = []

    with TODO_FILE.open("r", encoding="utf-8", newline="") as todo_file:
        reader = csv.reader(todo_file)
        for row_number, row in enumerate(reader, start=1):
            if len(row) != 1:
                raise ValueError(
                    f"Fila {row_number} inválida: se esperaba una sola columna."
                )
            title = row[0]
            if not title.strip():
                raise ValueError(f"Fila {row_number} inválida: título vacío.")
            loaded_tasks.append(title)

    todos[:] = loaded_tasks


def run_cli() -> None:
    dirty = False

    try:
        load_todos()
    except Exception as error:
        print(f"No se pudieron cargar las tareas: {error}")

    while True:
        try:
            print("\nGestor de tareas")
            print("1. Añadir tarea")
            print("2. Listar tareas")
            print("3. Eliminar tarea")
            print("4. Guardar tareas")
            print("5. Recargar tareas")
            print("6. Salir")

            choice = input("Selecciona una opción: ").strip()

            if choice == "1":
                while True:
                    title = input("Título de la tarea: ")
                    try:
                        add_one_task(title)
                    except ValueError as error:
                        print(error)
                    else:
                        dirty = True
                        try:
                            save_todos()
                        except Exception as error:
                            print(f"No se pudieron guardar las tareas: {error}")
                        else:
                            dirty = False
                            print("Tarea añadida y guardada.")

                    more = input("¿Añadir otra tarea? (s/n): ").strip().lower()
                    if more != "s":
                        break

            elif choice == "2":
                print_list()

            elif choice == "3":
                print_list()
                if todos:
                    number_text = input("Posición a eliminar: ").strip()
                    try:
                        number_to_delete = int(number_text)
                        delete_task(number_to_delete)
                    except (TypeError, ValueError) as error:
                        print(error)
                    else:
                        dirty = True
                        try:
                            save_todos()
                        except Exception as save_error:
                            print(f"No se pudieron guardar las tareas: {save_error}")
                        else:
                            dirty = False
                            print("Tarea eliminada y cambios guardados.")

            elif choice == "4":
                try:
                    save_todos()
                except Exception as error:
                    print(f"No se pudieron guardar las tareas: {error}")
                else:
                    dirty = False
                    print("Tareas guardadas.")

            elif choice == "5":
                if dirty:
                    confirm = input("Hay cambios sin guardar. ¿Descartar y recargar? (s/n): ").strip().lower()
                    if confirm != "s":
                        continue
                try:
                    load_todos()
                except Exception as error:
                    print(f"No se pudieron cargar las tareas: {error}")
                else:
                    dirty = False
                    print("Tareas recargadas.")

            elif choice == "6":
                if dirty:
                    confirm = input("Hay cambios sin guardar. ¿Salir sin guardar? (s/n): ").strip().lower()
                    if confirm != "s":
                        continue
                print("Hasta luego.")
                return

            else:
                print("Opción no válida.")

        except (EOFError, KeyboardInterrupt):
            print("\nInterrupción detectada.")
            if dirty:
                try:
                    save_todos()
                except Exception as error:
                    print(f"No se pudieron guardar los cambios pendientes: {error}")
                else:
                    print("Cambios pendientes guardados.")
            print("Hasta luego.")
            return


if __name__ == "__main__":
    run_cli()