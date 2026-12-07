from src.recipescli.analyzers.analyzer import RecipeAnalyzer
from src.recipescli.factories.transformers import (
    create_slicer,
    create_marinator
)

def test_analyzer_call():
    analyzer = RecipeAnalyzer("Курица")

    slicer = create_slicer(2.5)

    analyzer(slicer)

    assert "2.5 см" in analyzer._data
    assert analyzer.history() == ["slicer"]

def test_analyzer_len():
    analyzer = RecipeAnalyzer(["Курица", "Картофель", "Лук"])

    assert len(analyzer) == 3

def test_analyzer_str():
    analyzer = RecipeAnalyzer("Курица")

    assert str(analyzer) == "Курица"

def test_analyzer_history():
    analyzer = RecipeAnalyzer("Курица")

    analyzer(create_slicer(2.5))
    analyzer(create_marinator("соевый"))

    assert analyzer.history() == ["slicer", "marinator"]