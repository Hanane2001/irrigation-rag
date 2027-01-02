from app.modules.rag.cleaning import clean_text

def test_clean_text_empty():
    assert clean_text("") == ""
    assert clean_text(None) == ""

def test_clean_text_removes_extra_spaces():
    result = clean_text("Irrigation   water    management")
    assert result == "Irrigation water management"

def test_clean_text_normalizes_line_endings():
    result = clean_text("Irrigation\r\nwater\rmanagement")
    assert result == "Irrigation\nwater\nmanagement"

def test_clean_text_removes_hyphenation():
    result = clean_text("irri-\ngation")
    assert result == "irrigation"

def test_clean_text_reduces_multiple_newlines():
    result = clean_text("Irrigation\n\n\n\nWater")
    assert result == "Irrigation\n\nWater"

def test_clean_text_strips_whitespace():
    result = clean_text("   Irrigation management   ")
    assert result == "Irrigation management"