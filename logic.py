from config import LONG_RATIO, MAX_LENGTH, MAX_SUGGESTIONS, MIN_LENGTH, TONES


def count_chars(text):
    return len("".join(text.split()))


def parse_reply(reply):
    if not reply or "改寫：" not in reply:
        return None
    body = reply.split("改寫：", 1)[1]
    rewrite_lines = []
    suggestions = []
    for line in body.splitlines():
        if line.strip().startswith("建議："):
            suggestions.append(line.strip()[len("建議："):].strip())
        elif not suggestions:
            rewrite_lines.append(line)
    rewrite = "\n".join(rewrite_lines).strip()
    if not rewrite:
        return None
    return rewrite, suggestions[:MAX_SUGGESTIONS]


def polish(text, tone, ai):
    """回傳 (訊息, 改寫結果, 建議清單)。"""
    text = (text or "").strip()
    length = count_chars(text)
    if length == 0:
        return "請先貼上自傳內容。", "", []
    if length < MIN_LENGTH:
        return f"內容太短，請至少寫 {MIN_LENGTH} 字。", "", []
    if length > MAX_LENGTH:
        return f"內容太長，請在 {MAX_LENGTH} 字以內。", "", []
    if tone not in TONES:
        return "請選擇語氣。", "", []

    try:
        reply = ai(text, tone)
    except Exception:
        return "AI 暫時無法回應，請稍後再試。", "", []

    parsed = parse_reply(reply)
    if parsed is None:
        return "AI 回覆格式不正確，請再試一次。", "", []

    rewrite, suggestions = parsed
    new_length = count_chars(rewrite)
    message = f"改寫完成，共 {new_length} 字。"
    if new_length > length * LONG_RATIO:
        message += "改寫後比原文長很多，請確認內容。"
    message += "送出前請再自己讀一遍。"
    return message, rewrite, suggestions
