from src.preprocessor import get_preprocessor
def test_preprocessor():
    pipeline = get_preprocessor()
    assert pipeline is not None