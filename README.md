## 项目简介
- 本项目使用gradio在python环境中搭建简单的AI聊天机器人，使用deepseek作为服务器，兼容openai格式。
- 帮助初学者可以简单的学习API调用以及系统级Prompt测试
## 功能特性
1. 使用deepseek国产原生AI作为服务器端，节省大量Token损耗，防止环境问题导致的失败
2. 使用Gradio快速搭建聊天机器人，仅仅20行代码即可实现
3. 支持多轮对话，系统级Prompt注入
## 技术栈
Python · Gradio · DeepSeek API

## 快速开始
- conda create -n llmchat python==3.11 创建虚拟环境
- pip install requirements.txt 下载安装环境包
- 新建.env文件 将APIkey存放在文件中
- conda activate llmchat
- python app.py