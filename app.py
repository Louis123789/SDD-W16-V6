import gradio as gr

from ai_client import ask_ai
from config import TONES
from logic import polish


def on_click(text, tone):
    message, rewrite, suggestions = polish(text, tone, ask_ai)
    return message, rewrite, "\n".join(suggestions)


with gr.Blocks(title="AI 自傳修飾小幫手") as demo:
    gr.Markdown("# AI 自傳修飾小幫手")
    gr.Markdown("使用說明：貼上 50–800 字的自傳，選擇語氣後按「開始改寫」。")
    text = gr.Textbox(label="原文", lines=8)
    tone = gr.Dropdown(choices=TONES, value=TONES[0], label="語氣")
    button = gr.Button("開始改寫")
    message = gr.Textbox(label="訊息")
    rewrite = gr.Textbox(label="改寫結果", lines=8)
    suggestions = gr.Textbox(label="建議", lines=4)
    button.click(on_click, [text, tone], [message, rewrite, suggestions])


if __name__ == "__main__":
    demo.launch()
