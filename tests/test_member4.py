from logic import polish


def fake_ai(text: str, tone: str) -> str:
    return f"[{tone}] {text}"


def test_polish_with_fake_ai():
    sample_text = "這是一段用來測試自傳改寫功能的文字，長度需要超過最小限制以確保邏輯能正常運作。" * 2
    message, rewrite, suggestions = polish(sample_text, "自信", fake_ai)
    assert isinstance(message, str)
    assert "自信" in rewrite
    assert isinstance(suggestions, list)
