import argparse
import logging
import sys
from pathlib import Path

from src.recipescli.factories.transformers import (
    create_slicer,
    create_marinator,
    create_heater,
    create_pipeline,
)

from src.recipescli.decorators.tools import (
    log_calls,
    count_calls,
    retry,
)

from src.recipescli.analyzers.analyzer import RecipeAnalyzer
from src.recipescli.pipeline.processor import RecipeProcessor

# Настройка логирования
logging.basicConfig(
    filename="data/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8",
)


def read_data(filename):
    path = Path(filename)

    if not path.exists():
        raise FileNotFoundError("Входной файл не найден")

    with open(path, "r", encoding="utf-8") as file:
        data = [line.strip() for line in file if line.strip()]

    if not data:
        print("Предупреждение: входной файл пустой")
        logging.warning("Входной файл пустой")

    return data


def write_data(filename, data):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for item in data:
                file.write(str(item) + "\n")
    except PermissionError:
        raise


def create_operations(args):
    operations = []

    if args.thickness is not None:
        operations.append(create_slicer(args.thickness))
    if args.sauce is not None:
        operations.append(create_marinator(args.sauce))
    if args.temperature is not None:
        operations.append(create_heater(args.temperature))

    return operations


def main():
    parser = argparse.ArgumentParser(
        description="Программа для обработки рецептов"
    )

    parser.add_argument(
        "--input",
        default="data/input.txt",
        help="Путь к входному файлу",
    )
    parser.add_argument(
        "--output",
        default="data/output.txt",
        help="Путь к выходному файлу",
    )
    parser.add_argument(
        "--mode",
        choices=["process", "analyze", "stats"],
        default="process",
        help="Режим работы программы",
    )
    parser.add_argument(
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

    args = parser.parse_args()

    try:
        data = read_data(args.input)
        if not data:
            return

        if args.filter:
            data = [item for item in data if args.filter.lower() in item.lower()]
        if args.exclude:
            data = [item for item in data if args.exclude.lower() not in item.lower()]

        if not data:
            print("После фильтрации данные отсутствуют")
            return

        operations = create_operations(args)

        if args.mode == "process":
            processor = RecipeProcessor(operations)
            results = []
            for ingredient in data:
                if args.verbose:
                    print(f"\nОбработка: {ingredient}")
                results.append(processor.process(ingredient))
            write_data(args.output, results)
            print(f"Результаты сохранены в {args.output}")

        elif args.mode == "analyze":
            analyzer = RecipeAnalyzer(data)
            print("Анализатор:", analyzer)
            print("Количество элементов:", len(analyzer))
            for operation in operations:
                analyzer(operation)
            print("После преобразований:", analyzer)
            print("История:", analyzer.history())
            write_data(args.output, [analyzer._data])

        elif args.mode == "stats":
            print("Количество ингредиентов:", len(data))
            processor = RecipeProcessor(operations)
            print("Количество преобразователей:", len(processor))
            print("Преобразователи:")
            for operation in processor:
                print(operation.__name__)

        logging.info("Программа успешно завершила работу")

    except FileNotFoundError:
        print("Ошибка: входной файл не найден")
        logging.error("Входной файл не найден")
        sys.exit(1)
    except PermissionError:
        print("Ошибка: нет прав на запись в файл")
        logging.error("Нет прав на запись")
        sys.exit(2)
    except (ValueError, TypeError):
        print("Ошибка: неверный формат данных")
        logging.error("Неверный формат данных")
        sys.exit(3)
    except Exception as error:
        print(f"Непредвиденная ошибка: {error}")
        logging.exception("Непредвиденная ошибка")
        sys.exit(3)


if __name__ == "__main__":
    main()
