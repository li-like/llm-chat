import os
from openai import OpenAI,AuthenticationError,APITimeoutError
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(api_key=os.environ.get("deepseek_api_key"), base_url="https://api.deepseek.com")

def ask_deepseek(message,model):
    try:
        response = client.chat.completions.create(
            model=model,
            messages = message,
            max_tokens=1024,
            temperature=0.7,
            stream=True
        )
        collect = ''
        for chuck in response:
            piece = chuck.choices[0].delta.content
            if piece:
                collect += piece
                yield collect
            else:
                continue
                    
    except AuthenticationError:
        print("key 错了，去 .env 检查")
        yield "⚠️ 服务配置错误，请联系管理员"
        return 
    except APITimeoutError:
        yield "⚠️ 服务超时了，请稍后再试"
        return
    except Exception as e:
        print("未知错误:", e)
        yield "⚠️ 服务暂时不可用"
        return