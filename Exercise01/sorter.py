import argparse
import shutil
from pathlib import Path


DEFAULT_DEST_DIR = 'dist'

def recursive_file_copy_and_sort(source_dir: Path, dest_dir: Path):
    """
    Рекурсивно обходить вихідну директорію, копіює файли
    до директорії призначення та сортує їх за розширенням.

    Args:
        source_dir (Path): Шлях до вихідної директорії.
        dest_dir (Path): Шлях до директорії призначення.
    """
    
    # Створення директорії призначення, якщо вона не існує
    try:
        dest_dir.mkdir(parents=True, exist_ok=True)
    except OSError as e:
        print(f"Помилка створення директорії призначення '{dest_dir}': {e}")
        return

    # Рекурсивне читання директорії
    try:
        for item in source_dir.iterdir():
            if item.is_dir():
                recursive_file_copy_and_sort(item, dest_dir)
            
            elif item.is_file():
                ext = item.suffix[1:].lower() if item.suffix else 'no_extension'
                
                # Визначення та створення піддиректорії для сортування
                ext_dir = dest_dir / ext
                try:
                    ext_dir.mkdir(parents=True, exist_ok=True)
                except OSError as e:
                    print(f"Помилка створення піддиректорії '{ext_dir}': {e}")
                    continue

                # Копіювання файлу
                try:
                    destination_file = ext_dir / item.name
                    shutil.copy2(item, destination_file)
                    print(f"Успішно скопійовано: {item.name} -> {ext_dir}")
                except shutil.SameFileError:
                    print(f"Файл '{item.name}' вже існує у {ext_dir}. Пропускаємо копіювання.")
                except Exception as e:
                    print(f"Помилка копіювання файлу '{item.name}': {e}")

    except PermissionError:
        print(f"Помилка: Недостатньо прав доступу до директорії: {source_dir}")
    except FileNotFoundError:
        print(f"Помилка: Вихідна директорія не знайдена: {source_dir}")
    except Exception as e:
        print(f"Невідома помилка під час обробки {source_dir}: {e}")


def main():
  
    #Парсинг аргументів
    parser = argparse.ArgumentParser(
        description="Рекурсивне копіювання та сортування файлів за розширенням."
    )
    parser.add_argument(
        "source_dir", 
        type=str, 
        help="Шлях до вихідної директорії."
    )
    parser.add_argument(
        "dest_dir", 
        type=str, 
        default=DEFAULT_DEST_DIR,
        nargs="?",
        help=f"Шлях до директорії призначення (за замовчуванням: {DEFAULT_DEST_DIR})."
    )

    args = parser.parse_args()

    # Перетворення рядків на об'єкти Path для зручності роботи з шляхами
    source_path = Path(args.source_dir)
    dest_path = Path(args.dest_dir)

    print(f"--- Запуск сортування ---")
    print(f"Вихідна директорія: {source_path.resolve()}")
    print(f"Директорія призначення: {dest_path.resolve()}")
    print("------------------------")

    recursive_file_copy_and_sort(source_path, dest_path)

    print("\n--- Сортування завершено! ---")
    print(f"Перевірте результати у директорії: {dest_path.resolve()}")


if __name__ == "__main__":
    main()