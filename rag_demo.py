import os
from openai import OpenAI
from dotenv import load_dotenv

# 1. 初始化大模型客户端（和刚才一样）
load_dotenv()
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)

# 2. 准备我们的“本地知识库”（这里用一段关于物流的文本做测试）
# 在实际应用中，这可能是你上传的几十个 PDF 文件
document = """
极兔速递是一家全球综合物流服务运营商，成立于2015年。
极兔的转运中心主要负责包裹的分拣、建包和发运。
极兔管培生计划要求新员工在前期6个月内，前往杭州等周边城市进行轮岗。
轮岗的岗位包括一线分拣打包、班组长以及产业线长。
为了确保未来定岗后能胜任管理工作，管培生必须亲身体验一线的辛苦。
"""

# 3. 文本切块（Chunking）—— 模拟 RAG 的第一步
# 我们将长文本按句号切分成小块，存入一个列表
chunks = [chunk.strip() + "。" for chunk in document.split("。") if chunk.strip()]
print(f"📄 知识库已建立，共切分为 {len(chunks)} 个文本块。")


# 4. 检索器（Retrieval）—— 模拟 RAG 的第二步
# 为了让你不卡在向量数据库上，这里用最基础的“关键词匹配”来模拟检索。
# 真实场景中，这里会计算余弦相似度，但逻辑是一样的：找出最相关的块。
def retrieve_context(query, chunks, top_k=2):
    scored_chunks = []
    for chunk in chunks:
        # 简单粗暴的评分标准：问题里有几个字出现在了这个块里
        score = sum(1 for char in query if char in chunk)
        scored_chunks.append((score, chunk))

    # 按得分从高到低排序
    scored_chunks.sort(key=lambda x: x[0], reverse=True)

    # 取前 top_k 个最相关的块
    return [chunk for score, chunk in scored_chunks[:top_k]]


# 5. 生成回答（Generation）—— 模拟 RAG 的第三步
def ask_rag(question):
    print(f"\n👤 用户提问: {question}")

    # 检索相关片段
    context_chunks = retrieve_context(question, chunks)
    context = "\n".join(context_chunks)
    print(f"🔍 检索到的背景资料:\n{context}\n")

    # 拼装提示词（Prompt）
    prompt = f"""
你是一个严谨的文档问答助手。
请仅依据下面的参考资料来回答用户问题。
如果参考资料中没有相关信息，请直接回答“参考资料中未提及”，绝对不要编造。

【参考资料】：
{context}

【用户问题】：
{question}
"""

    # 发送给大模型
    response = client.chat.completions.create(
        model="deepseek-flash",
        messages=[{"role": "user", "content": prompt}]
    )

    print(f"🤖 大模型回答: {response.choices[0].message.content}")


# 6. 开始测试
if __name__ == "__main__":
    # 测试1：文档里有答案的问题
    ask_rag("极兔管培生前期要轮岗多久？")

    # 测试2：文档里没有答案的问题（看它会不会瞎编）
    ask_rag("极兔的创始人是谁？")