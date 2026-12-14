import argparse
import logging
import sys
from pathlib import Path

from src.recipescli.factories.transformers import (
    create_slicer,
    create_marinator,
    create_heater,
)

from src.recipescli.analyzers.analyzer import RecipeAnalyzer
from src.recipescli.pipeline.processor import RecipeProcessor


# Настройка логирования
def setup_logging():
    log_path = Path("data")
    log_path.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        filename=log_path / "app.log",
        filemode="a",
        level=logging.INFO,
        format="[%(asctime)s] [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        encoding="utf-8",
        force=True,
    )


def read_data(filename):
    path = Path(filename)

    if not path.exists():
        raise FileNotFoundError("Входной файл не найден")

    if path.is_dir():
        raise IsADirectoryError("Вместо файла указана папка")

    with path.open("r", encoding="utf-8") as file:
        data = [line.strip() for line in file if line.strip()]

    return data


def write_data(filename, data):
    path = Path(filename)

    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8") as file:
        for item in data:
            file.write(str(item) + "\n")


def create_operations(args):
    operations = []

    if args.thickness is not None:
        operations.append(create_slicer(args.thickness))

    if args.sauce is not None:
        operations.append(create_marinator(args.sauce))

    if args.temperature is not None:
        operations.append(create_heater(args.temperature))

    return operations


def create_parser():
    parser = argparse.ArgumentParser(
        description="Программа для обработки рецептов",
        epilog=(
            "Примеры запуска:\n"
            "python main.py -i data/input.txt\n"
            "python main.py -i data/input.txt -m analyze\n"
            "python main.py -i data/input.txt -m stats\n"
            "python main.py -i data/input.txt -v --filter курица"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    parser.add_argument(
        "-i",
        "--input",
        required=True,
        help="Путь к входному файлу",
    )

    parser.add_argument(
        "-o",
        "--output",
        default="data/output.txt",
        help="Путь к выходному файлу",
    )

    parser.add_argument(
        "-m",
        "--mode",
        choices=["process", "analyze", "stats"],
        default="process",
        help="Режим работы программы",
    )

    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="Подробный вывод",
    )

    parser.add_argument(
        "--thickness",
        type=float,
        default=2.5,
        help="Толщина нарезки",
    )

    parser.add_argument(
        "--sauce",
        default="соевый",
        help="Название соуса",
    )

    parser.add_argument(
        "--temperature",
        type=int,
        default=180,
        help="Температура нагрева",
    )

    parser.add_argument(
        "--filter",
        default=None,
        help="Оставить ингредиенты, содержащие указанное слово",
    )

    parser.add_argument(
        "--exclude",
        default=None,
        help="Исключить ингредиенты, содержащие указанное слово",
    )

    return parser


def main():
    parser = create_parser()
    args = parser.parse_args()

    setup_logging()

    try:
        logging.info("Запуск программы")
        logging.info("Аргументы командной строки: %s", args)

        # Чтение данных
        data = read_data(args.input)

        logging.info("Загружено элементов: %s", len(data))

        if not data:
            print("Предупреждение: входной файл пустой")
            logging.warning("Входной файл пустой")
            logging.info("Работа программы завершена")
            return 0

        # Фильтрация данных
        if args.filter:
            data = [
                item for item in data
                if args.filter.lower() in item.lower()
            ]
            logging.info("Применен фильтр: %s", args.filter)

        if args.exclude:
            data = [
                item for item in data
                if args.exclude.lower() not in item.lower()
            ]
            logging.info("Применено исключение: %s", args.exclude)

        if not args.filter and not args.exclude:
            print("Предупреждение: фильтры не заданы")
            logging.warning("Фильтры не заданы")

        logging.info("После фильтрации осталось элементов: %s", len(data))

        if not data:
            print("После фильтрации данные отсутствуют")
            logging.warning("После фильтрации данные отсутствуют")
            return 0

        # Создание операций
        operations = create_operations(args)

        logging.info("Создано операций: %s", len(operations))

        # Режим обработки
        if args.mode == "process":
            processor = RecipeProcessor(operations)
            results = []

            for ingredient in data:
                if args.verbose:
                    print(f"\nОбработка: {ingredient}")

                result = ingredient

                for operation in operations:
                    result = operation(result)

                    if args.verbose:
                        print(f"Операция: {operation.__name__}")
                        print(f"Промежуточный результат: {result}")

                results.append(result)

            write_data(args.output, results)

            print(f"Результаты сохранены в {args.output}")
            logging.info("Результаты сохранены в файл: %s", args.output)

        # Режим анализа
        elif args.mode == "analyze":
            analyzer = RecipeAnalyzer(data)

            print("Анализатор:", analyzer)
            print("Количество элементов:", len(analyzer))

            for operation in operations:
                analyzer(operation)

            print("После преобразований:", analyzer)
            print("История:", analyzer.history())

            write_data(args.output, [analyzer._data])

            logging.info("Выполнен анализ данных")
            logging.info("Результаты анализа сохранены: %s", args.output)

        # Режим статистики
        elif args.mode == "stats":
            print("Количество ингредиентов:", len(data))

            processor = RecipeProcessor(operations)

            print("Количество преобразователей:", len(processor))
            print("Преобразователи:")

            for operation in processor:
                print(operation.__name__)

            logging.info("Выведена статистика")

        logging.info("Программа успешно завершила работу")
        return 0

    except (FileNotFoundError, IsADirectoryError) as error:
        print(f"Ошибка: {error}")
        logging.error("Ошибка входного файла: %s", error)
        return 1

    except PermissionError:
        print("Ошибка: нет прав на чтение или запись файла")
        logging.error("Нет прав на чтение или запись файла")
        return 2

    except (ValueError, TypeError, UnicodeDecodeError) as error:
        print(f"Ошибка: неверный формат данных: {error}")
        logging.error("Ошибка формата данных: %s", error)
        return 3

    except Exception as error:
        print(f"Непредвиденная ошибка: {error}")
        logging.exception("Непредвиденная ошибка")
        return 3


if __name__ == "__main__":
    sys.exit(main())
