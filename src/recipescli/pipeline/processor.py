import logging

logger = logging.getLogger("recipescli")


class RecipeProcessor:
    def __init__(self, operations):
        self.operations = operations

    def process(self, data):
        result = data
        for operation in self.operations:
            result = operation(result)
            logger.debug(f"Операция: {operation.__name__}")
            logger.debug(f"Промежуточный результат: {result}")
        return result

    def __len__(self):
        return len(self.operations)

    def __iter__(self):
        return iter(self.operations)
