from src.recipescli.pipeline.processor import RecipeProcessor
from src.recipescli.factories.transformers import (
    create_slicer,
    create_marinator,
    create_heater
)

def test_process():
    operations = [
        create_slicer(2.5),
        create_marinator("соевый"),
        create_heater(180)
    ]

    processor = RecipeProcessor(operations)

    result = processor.process("Курица")

    assert "Курица" in result
    assert "2.5 см" in result
    assert "соевый" in result
    assert "180 градусов" in result

def test_len():
    operations = [
        create_slicer(2.5),
        create_marinator("соевый")
    ]

    processor = RecipeProcessor(operations)

    assert len(processor) == 2

def test_iter():
    operations = [
        create_slicer(2.5),
        create_heater(180)
    ]

    processor = RecipeProcessor(operations)

    result = list(processor)

    assert result == operations
    assert len(result) == 2
def test_process_without_operations():
    processor = RecipeProcessor([])

    result = processor.process("Курица")

    assert result == "Курица"
    assert len(processor) == 0

def test_process_operation_order():
    operations = [
        create_slicer(3),
        create_heater(200)
    ]

    processor = RecipeProcessor(operations)

    result = processor.process("Картофель")

    expected = (
        "Картофель нарезан кусочками толщиной 3 см "
        "нагрет до 200 градусов"
    )

    assert result == expected