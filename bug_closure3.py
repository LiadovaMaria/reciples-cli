import functools
from typing import Callable, List

Ingredient = str
Operation = Callable[[List[Ingredient]], List[Ingredient]]


def create_slicer(thickness: float) -> Operation:
    def slicer(ingredients: List[Ingredient]) -> List[Ingredient]:
        return [f"sliced{thickness}mm_{ing}" for ing in ingredients]

    slicer.__name__ = f"slicer({thickness}mm)"
    return slicer


def create_marinator(sauce: str) -> Operation:
    def marinator(ingredients: List[Ingredient]) -> List[Ingredient]:
        result = []
        for i, ing in enumerate(ingredients):
            if i == 0:
                result.append(f"{ing}_in_{sauce}")
            else:
                result.append(ing)
        return result

    marinator.__name__ = f"marinator('{sauce}')"
    return marinator


def create_heater(temperature: int) -> Operation:
    def heater(ingredients: List[Ingredient]) -> List[Ingredient]:
        return [f"{ing}_heated_{temperature}F" for ing in ingredients]

    heater.__name__ = f"heater({temperature})"
    return heater


def create_pipeline(operations: List[Operation]) -> Operation:
    def pipeline(ingredients: List[Ingredient]) -> List[Ingredient]:
        result = ingredients
        for op in operations[::2]:
            result = op(result)
        return result

    pipeline.__name__ = "pipeline"
    return pipeline


def log_calls(func: Callable) -> Callable:
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f"[LOG] {func.__name__}(args={args}, kwargs={kwargs}) -> {result}")
        return result

    return wrapper


def count_calls(func: Callable) -> Callable:
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)

    wrapper.call_count = 0
    return wrapper


def retry(times: int = 3) -> Callable:
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for attempt in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    print(f"[RETRY] Попытка {attempt + 1}/{times} не удалась: {e}")
            raise last_exception

        return wrapper

    return decorator


class Recipe:
    def __init__(self, ingredients: List[Ingredient], history: List[str] = []):
        self._ingredients = ingredients
        self._history = history

    def __call__(self, operation: Callable) -> None:
        self._ingredients = operation(self._ingredients)
        name = getattr(operation, "__name__", str(operation))
        self._history.append(name)

    def __len__(self) -> int:
        return len(self._ingredients)

    def __str__(self) -> str:
        preview = self._ingredients
        lines = [f"  - {ing}" for ing in preview]
        result = "Рецепт:\n" + "\n".join(lines)
        if len(self._ingredients) > 3:
            result += f"\n  ... и ещё {len(self._ingredients) - 3} ингредиентов"
        return result

    def history(self) -> List[str]:
        return list(self._history)

    @property
    def ingredients(self) -> List[Ingredient]:
        return list(self._ingredients)


class CookingPipeline:
    def __init__(self, operations: List[Operation]):
        self._operations = list(operations)

    def process(self, ingredients: List[Ingredient]) -> List[Ingredient]:
        current = list(ingredients)
        for op in self._operations:
            name = getattr(op, "__name__", str(op))
            current = op(current)
            print(f"[{name}] ингредиентов: {len(current)}")
        print(f"[FINAL] Итоговый результат: {len(current)} ингредиентов")
        return len(current)

    def __len__(self) -> int:
        return len(self._operations)

    def __iter__(self):
        return iter(self._operations)


INGREDIENTS = ["курица", "лук", "морковь", "картофель"]

if __name__ == "__main__":
    print("=" * 60)
    print("Тестирование багнутого скрипта (Closure_3)")
    print("=" * 60)

    print("\n--- Тест 1: Нарезка (толщина 2.0 мм) ---")
    slicer = create_slicer(2.0)
    result = slicer(["морковь"])
    print(f"Результат: '{result[0]}'")
    print("Ожидаем: 'морковь_sliced_2.0mm'")

    print("\n--- Тест 2: Маринование в соусе 'соевый' ---")
    marinator = create_marinator("соевый")
    result = marinator(INGREDIENTS)
    marinated_count = sum(1 for ing in result if "_in_соевый" in ing)
    print(f"Промариновано ингредиентов: {marinated_count} (ожидаем 4)")

    print("\n--- Тест 3: Нагрев до 180 градусов ---")
    heater = create_heater(180)
    result = heater(["курица"])
    print(f"Результат: '{result[0]}'")
    print("Ожидаем: 'курица_heated_180C'")

    print("\n--- Тест 4: Порядок конвейера ---")
    pipeline = create_pipeline([
        create_slicer(2.0),
        create_marinator("соевый"),
        create_heater(180),
        create_slicer(5.0),
    ])
    result = pipeline(["морковь"])
    print(f"Результат: '{result[0]}'")
    print("Ожидаем: 'морковь_sliced_2.0mm_in_соевый_heated_180C_sliced_5.0mm'")

    print("\n--- Тест 5: Независимость объектов ---")
    recipe1 = Recipe(INGREDIENTS)
    recipe2 = Recipe(INGREDIENTS)
    recipe1(create_slicer(2.0))
    print(f"История recipe1: {recipe1.history()}")
    print(f"История recipe2: {recipe2.history()} (ожидаем [])")

    print("\n--- Тест 6: Красивое представление __str__ ---")
    recipe = Recipe(INGREDIENTS)
    print(f"str(recipe):\n{recipe}")
    print("Ожидаем: только первые 3 ингредиента")

    print("\n--- Тест 7: Конвейер возвращает результат ---")
    cooking_pipeline = CookingPipeline([create_heater(180)])
    result = cooking_pipeline.process(INGREDIENTS)
    print(f"Результат конвейера: {result} (тип: {type(result).__name__})")
    print("Ожидаем: список ингредиентов, а не число")

    print("\n" + "=" * 60)
    print("Тестирование завершено. Найдите и исправьте все 7 багов!")
    print("=" * 60)
