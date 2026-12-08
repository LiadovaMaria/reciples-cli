from src.recipescli.factories.transformers import (
    create_slicer,
    create_marinator,
    create_heater,
    create_pipeline
)

def test_create_slicer():
    slicer = create_slicer(2.5)

    result = slicer("Курица")

    assert result == "Курица нарезан кусочками толщиной 2.5 см"

def test_create_marinator():
    marinator = create_marinator("соевый")

    result = marinator("Курица")

    assert result == "Курица замаринован в соусе соевый"

def test_create_heater():
    heater = create_heater(180)

    result = heater("Картофель")

    assert result == "Картофель нагрет до 180 градусов"

def test_create_pipeline():
    slicer = create_slicer(2.5)
    marinator = create_marinator("соевый")
    heater = create_heater(180)

    pipeline = create_pipeline([
        slicer,
        marinator,
        heater
    ])

    result = pipeline("Курица")

    assert "Курица" in result
    assert "2.5 см" in result
    assert "соевый" in result
    assert "180 градусов" in result
def test_create_empty_pipeline():
    pipeline = create_pipeline([])

    result = pipeline("Курица")

    assert result == "Курица"

def test_pipeline_order():
    slicer = create_slicer(3)
    heater = create_heater(200)

    pipeline = create_pipeline([slicer, heater])

    result = pipeline("Картофель")

    assert result == "Картофель нарезан кусочками толщиной 3 см нагрет до 200 градусов"