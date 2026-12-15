import cProfile
import pstats
import timeit

from src.recipescli.factories.transformers import (
    create_slicer,
    create_marinator,
    create_heater,
)
from src.recipescli.pipeline.processor import RecipeProcessor
from src.recipescli.analyzers.analyzer import RecipeAnalyzer

ingredients = ["Курица", "Картофель", "Морковь", "Лук"] * 100

operations = [
    create_slicer(2.5),
    create_marinator("соевый"),
    create_heater(180),
]


def process_mode():
    processor = RecipeProcessor(operations)
    for ingredient in ingredients:
        processor.process(ingredient)


def analyze_mode():
    analyzer = RecipeAnalyzer(ingredients)
    for operation in operations:
        analyzer(operation)


def stats_mode():
    processor = RecipeProcessor(operations)
    len(processor)
    list(processor)


if __name__ == "__main__":
    print("=== TIMEIT ===")

    print("Process:", timeit.timeit(process_mode, number=100))
    print("Analyze:", timeit.timeit(analyze_mode, number=100))
    print("Stats:", timeit.timeit(stats_mode, number=100))

    print("\n=== CPROFILE ===")
    profiler = cProfile.Profile()
    profiler.enable()
    process_mode()
    analyze_mode()
    stats_mode()
    profiler.disable()
    stats = pstats.Stats(profiler)
    stats.sort_stats("cumulative")
    stats.print_stats(5)
