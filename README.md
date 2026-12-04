# RAG 文档问答助手 (Python)

本项目是一个基于 Python 和 DeepSeek API 实现的 RAG（检索增强生成）应用，从零验证大模型 API 调用与防幻觉机制。

## 项目结构
- `first_call.py`：基础测试脚本，验证大模型 API 连通性。
- `rag_demo.py`：核心 RAG 链路代码，实现文档切分、上下文检索与限定生成。

## 核心技术链路
1. **文本切块 (Chunking)**：将长文本按句号切分为小片段。
2. **检索 (Retrieval)**：基于相似度匹配，从本地知识库中找出相关片段。
3. **生成 (Generation)**：将检索到的资料与问题拼装进 Prompt，约束大模型“仅根据资料回答”，未知问题直接拒答防幻觉。

## 技术栈
- Python 3
- OpenAI SDK (兼容 DeepSeek API)
- Prompt Engineering (提示词工程)

## 运行效果
<img width="1692" height="550" alt="first_call result" src="https://github.com/user-attachments/assets/bec1ea7c-3578-43c7-ba80-1c2fbe928e28" />
<img width="1592" height="521" alt="demo result2" src="https://github.com/user-attachments/assets/04abf2f4-6670-4249-be02-6eeef3bed420" />
<img width="967" height="390" alt="demo result1" src="https://github.com/user-attachments/assets/03437927-a86b-43e4-8db7-202e61361cf8" />

