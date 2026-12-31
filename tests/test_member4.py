from logic import polish


def fake_ai(text: str, tone: str) -> str:
    return (
        f"改寫：\n"
        f"這是以「{tone}」語氣改寫後的版本：{text[:30]}\n"
        f"建議：\n"
        f"- 補充具體成果數據\n"
        f"- 調整段落銜接"
    )


def test_polish_with_fake_ai():
    sample_text = "這是一段用來測試自傳改寫功能的文字，長度需要超過最小限制以確保邏輯能正常運作。" * 2
    message, rewrite, suggestions = polish(sample_text, "自信", fake_ai)
    assert isinstance(message, str)
    assert "改寫完成" in message
    assert "自信" in rewrite
    assert isinstance(suggestions, list)
