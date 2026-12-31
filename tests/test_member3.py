from ai_client import fake_ai
from logic import polish


def test_member3_humble_tone():
    text = "我" * 100
    message, rewrite, suggestions = polish(text, "謙虛", fake_ai)
    assert text in rewrite
    assert len(suggestions) == 3