# 🤖 llm-chat · LLM 问答聊天网站

> 基于 **Gradio + DeepSeek API** 的轻量级 AI 聊天机器人，支持多轮对话与系统提示词（人设）定制，核心代码约 20 行。

![Python](https://img.shields.io/badge/Python-3.11-3776AB)
![Gradio](https://img.shields.io/badge/Gradio-6.20-0EA5E9)
![DeepSeek](https://img.shields.io/badge/DeepSeek-API-4D6BFE)
![License](https://img.shields.io/badge/License-MIT-yellow)

## ✨ 功能特性

- 💬 **多轮对话**：手动堆叠历史消息，让模型「记得」上下文
- 🎭 **人设可调**：界面内置 System Prompt 输入框，随时切换角色（客服 / 翻译 / 导师…）
- 🛡️ **错误兜底**：API key 错误 / 超时 / 网络异常均有友好提示，页面不崩溃
- ⚡ **轻量启动**：5 分钟从零跑通

## 🔁 架构与数据流

```mermaid
graph LR
    A[用户输入] --> B[Gradio ChatInterface]
    B --> C[chat 函数<br/>翻译历史 → messages]
    C --> D[OpenAI 客户端<br/>兼容 DeepSeek]
    D --> E[DeepSeek API]
    E --> D
    D --> F[模型回答]
    F --> B
    B --> G[网页渲染]
```

## 🧰 技术栈

| 组件 | 版本 | 作用 |
|---|---|---|
| Python | 3.11 | 开发语言 |
| Gradio | 6.20 | Web 界面 |
| openai | 2.49 | API 客户端（兼容 DeepSeek） |
| python-dotenv | 1.2.2 | 环境变量管理 |

## 🚀 快速开始

```bash
# 1. 创建虚拟环境
conda create -n llmchat python=3.11

# 2. 激活环境
conda activate llmchat

# 3. 安装依赖
pip install -r requirements.txt

# 4. 配置 API key：新建 .env，写入
#    deepseek_api_key=sk-你的key

# 5. 启动
python app.py
```

浏览器打开 Gradio 输出的本地地址即可开始聊天。

## 📁 项目结构

```
llm-chat/
├── app.py           # Gradio 界面 + 历史消息翻译（UI 层）
├── llm_client.py    # DeepSeek API 调用 + 错误处理（模型层）
├── requirements.txt # 依赖清单
├── .env             # API key（不提交到 git）
└── .gitignore       # 忽略敏感文件与缓存
```

## 📌 项目状态

第 1 周：多轮对话 + 人设可调已上线 ✅
后续计划：流式输出 → 对话持久化 → 部署上线

## 📄 License

MIT