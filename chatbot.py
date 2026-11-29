
# 安裝一下依賴：pip install -r requirements.txt
import os
import gradio as gr
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()  # 从 .env 读取 API Key
client = OpenAI(
    api_key=os.getenv("ARK_API_KEY"),
    base_url="https://ws-juz0xf86rbvkya8g.cn-beijing.maas.aliyuncs.com/compatible-mode/v1",
)
def predict(message, history):
    # history:[(用户消息1, AI回复1), (用户消息2, AI回复2)]
    messages = [{"role": m["role"], "content": m["content"]} for m in history]
    messages.append({"role": "user", "content": message})
    reply = {"role": "assistant", "content": ""}
    for chunk in client.chat.completions.create(
        model="qwen4-max",
        messages=messages,
        stream=True,          # 打开流式输出
    ):
        if not chunk.choices:
            continue
        reply["content"] += chunk.choices[0].delta.content or ""
        yield reply           # 每收到一段就刷新页面
gr.ChatInterface(predict, title="我的第一个 AI 应用").launch(
    share=True,
    share_server_address="gradio-live.com:7000",
    share_server_protocol="https",
)
