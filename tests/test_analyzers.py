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
def test_analyzer_str_long_text():
    analyzer = RecipeAnalyzer("А" * 60)

    assert str(analyzer) == "А" * 50 + "..."

def test_analyzer_str_list():
    analyzer = RecipeAnalyzer(["Курица", "Картофель", "Лук", "Морковь"])

    assert str(analyzer) == "['Курица', 'Картофель', 'Лук']"