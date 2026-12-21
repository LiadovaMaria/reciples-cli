import pytest

from src.recipescli.factories.transformers import (
    create_slicer,
    create_marinator,
    create_heater,
    create_pipeline
)

@pytest.fixture
def sample_ingredient():
    return "Курица"

def test_create_slicer(sample_ingredient):
    slicer = create_slicer(2.5)

    result = slicer(sample_ingredient)

    assert result == "Курица нарезан кусочками толщиной 2.5 см"

@pytest.mark.parametrize("thickness, expected", [
    (1, "1 см"),
    (2.5, "2.5 см"),
    (5, "5 см")
])
def test_slicer_different_thickness(thickness, expected, sample_ingredient):
    slicer = create_slicer(thickness)

    result = slicer(sample_ingredient)

    assert expected in result

def test_create_marinator(sample_ingredient):
    marinator = create_marinator("соевый")

    result = marinator(sample_ingredient)

    assert result == "Курица замаринован в соусе соевый"

def test_create_heater(sample_ingredient):
    heater = create_heater(180)

    result = heater(sample_ingredient)

    assert result == "Курица нагрет до 180 градусов"

def test_create_pipeline(sample_ingredient):
    pipeline = create_pipeline([
        create_slicer(2.5),
        create_marinator("соевый"),
        create_heater(180)
    ])

    result = pipeline(sample_ingredient)

    assert "Курица" in result
    assert "2.5 см" in result
    assert "соевый" in result
    assert "180 градусов" in result

def test_create_empty_pipeline(sample_ingredient):
    pipeline = create_pipeline([])

    result = pipeline(sample_ingredient)

    assert result == "Курица"

def test_pipeline_order():
    pipeline = create_pipeline([
        create_slicer(3),
        create_heater(200)
    ])

    result = pipeline("Картофель")

    assert result == (
        "Картофель нарезан кусочками толщиной 3 см "
        "нагрет до 200 градусов"
    )