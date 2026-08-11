import gradio as gr
from llm_client import ask_deepseek

def chat(message, history):
    history_deepseek = [{"role": "system", 'content': "You are a helpful assistant"}]
    for msg in history:
        if msg["role"] == "user":
            history_deepseek.append({"role": "user", "content": f"{msg['content'][0]['text']}"})
        elif msg["role"] == "assistant":
            history_deepseek.append({"role": "assistant", "content": f"{msg['content'][0]['text']}"})
    history_deepseek.append({"role": "user", "content": f"{message}"})
    return ask_deepseek(history_deepseek)


demo = gr.ChatInterface(fn=chat)
demo.launch()