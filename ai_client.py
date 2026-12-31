import os

from config import MAX_SUGGESTIONS, MODEL_NAME


def build_prompt(text, tone):
    return (
        f"請用{tone}的語氣，把下面的自傳改寫得更通順。\n"
        "不要捏造原文沒有的經歷。\n"
        "回覆格式：先寫「改寫：」再接改寫後的全文（可以分段），"
        f"全文寫完後給 {MAX_SUGGESTIONS} 條建議，每一行以「建議：」開頭。\n"
        "不要使用 Markdown，也不要加其他說明。\n\n"
        f"原文：\n{text}"
    )


def ask_ai(text, tone):
    from dotenv import load_dotenv
    from groq import Groq

    load_dotenv()
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": build_prompt(text, tone)}],
    )
    return response.choices[0].message.content


def fake_ai(text, tone):
    return "改寫：" + text + "\n建議：補充具體經驗。\n建議：說明學習目標。\n建議：精簡重複的句子。"
