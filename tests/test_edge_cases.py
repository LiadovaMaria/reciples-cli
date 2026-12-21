import pytest

from src.recipescli.factories.transformers import (
    create_slicer,
    create_pipeline
)
from src.recipescli.analyzers.analyzer import RecipeAnalyzer
from src.recipescli.pipeline.processor import RecipeProcessor

def test_empty_ingredient():
    slicer = create_slicer(2.5)

    result = slicer("")

    assert result == " нарезан кусочками толщиной 2.5 см"

def test_empty_pipeline():
    pipeline = create_pipeline([])

    assert pipeline("") == ""

def test_analyzer_empty_list():
    analyzer = RecipeAnalyzer([])

    assert len(analyzer) == 0
    assert str(analyzer) == "[]"

def test_processor_empty_operations():
    processor = RecipeProcessor([])

    assert processor.process("") == ""
    assert len(processor) == 0