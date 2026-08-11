import os
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(api_key=os.environ.get("deepseek_api_key"), base_url="https://api.deepseek.com")

def ask_deepseek(message):
    try:
        response = client.chat.completions.create(
            model="deepseek-v4-flash",
            messages = message,
            max_tokens=1024,
            temperature=0.7,
            stream=False
        )
        return response.choices[0].message.content
    except OpenAI.AuthenticationError:
        print("key 错了，去 .env 检查")
        return "⚠️ 服务配置错误，请联系管理员"
    except OpenAI.APITimeoutError:
        return "⚠️ 服务超时了，请稍后再试"
    except Exception as e:
        print("未知错误:", e)
        return "⚠️ 服务暂时不可用"