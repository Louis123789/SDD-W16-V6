from ai_client import fake_ai
from logic import polish


def test_success_message():
    message, rewrite, suggestions = polish("我" * 60, "熱情", fake_ai)
    assert message.startswith("改寫完成")
    assert message.endswith("送出前請再自己讀一遍。")