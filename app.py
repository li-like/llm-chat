import gradio as gr
from llm_client import ask_deepseek

def chat(message, history,system_prompt,model):
    history_deepseek = [{"role": "system", 'content': system_prompt}]
    for msg in history:
        if msg["role"] == "user":
            history_deepseek.append({"role": "user", "content": f"{msg['content'][0]['text']}"})
        elif msg["role"] == "assistant":
            history_deepseek.append({"role": "assistant", "content": f"{msg['content'][0]['text']}"})
    history_deepseek.append({"role": "user", "content": f"{message}"})
    res =  ask_deepseek(history_deepseek,model)
    for piece in res:
        if piece:
            yield piece
        else:
            continue


demo = gr.ChatInterface(fn=chat,    
        additional_inputs=[
        gr.Textbox("你是一个科技公司的顶级程序员，架构师，有着丰富教授实习生和学员的经验.", label="System Prompt"),
        gr.Dropdown(['deepseek-v4-flash','deepseek-v4-pro'],value='deepseek-v4-flash',label='model')
    ],)
demo.launch()