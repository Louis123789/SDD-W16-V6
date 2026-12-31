from ai_client import fake_ai
from logic import polish

def test_empty():
    assert polish("", "正式", fake_ai)[0] == "請先貼上自傳內容。"
