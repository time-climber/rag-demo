import os
from openai import OpenAI
from dotenv import load_dotenv

# 从 .env 文件加载密钥
load_dotenv()

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"   # 关键：把请求指向 DeepSeek
)

response = client.chat.completions.create(
    model="deepseek-flash",
    messages=[
        {"role": "system", "content": "你是一个简洁的助手。"},
        {"role": "user", "content": "用一句话解释什么是RAG"}
    ],
    stream=False
)

print(response.choices[0].message.content)