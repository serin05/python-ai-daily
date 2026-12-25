# 白纸内功 Day 03：不区分大小写笔记检索 & 引擎 Token 汇总器（15 分钟轻装白纸练手！）
#
# 【今日重点巩固】
#   - 写完每个函数记得检查：有 return 吗？return 在 for 循环外面吗？
#   - 升级 Day 02 的字典计数 -> 字典累加（统计总和）
#
# 【题目需求】请独立完成 2 个超短函数 + 调用打印：
#   1. 定义函数 search_notes(notes, keyword)：
#      - 建空列表 matched = []
#      - 把 keyword 去首尾空格并转小写：kw = keyword.strip().lower()
#      - 如果 kw == ""，直接返回 []
#      - 遍历 notes 里的每条笔记 note：
#          如果 kw 在 note["title"].lower() 中，或者（or）在 note["content"].lower() 中，
#          就把这条笔记的标题 note["title"] 追加进 matched
#      - 循环结束后返回 matched！
#
#   2. 定义函数 sum_tokens_by_engine(records)：
#      - records 是由 (引擎名, token数) 组成的列表
#      - 建空字典 totals = {}
#      - 遍历 records（提示：可以直接用 for engine, tokens in records: 解包！）
#      - 累加每个引擎消耗的总 token 数（可用 totals[engine] = totals.get(engine, 0) + tokens 或 if/else）
#      - 循环结束后返回 totals！
#
#   3. 调用并打印验证：
#      - search_notes(notes, "python")  -> 预期：['FastAPI笔记', 'SQLite入门']
#      - search_notes(notes, "大模型")   -> 预期：['RAG原理', '本地部署']
#      - sum_tokens_by_engine(records)  -> 预期：{'local': 300, 'cloud': 500}

notes = [
    {"title": "FastAPI笔记", "content": "FastAPI 适合写高性能 Python 后端接口"},
    {"title": "RAG原理", "content": "RAG 通过检索知识库减少大模型胡说八道"},
    {"title": "SQLite入门", "content": "SQLite 是 Python 内置轻量数据库"},
    {"title": "本地部署", "content": "Ollama 可以在本地 GPU 上免费跑大模型"},
]

records = [
    ("local", 120),
    ("cloud", 300),
    ("local", 180),
    ("cloud", 200),
]

# 请从下面开始纯白纸手写（写完先自己在 PyCharm 右键运行试试看！）：
def search_notes(notes, keyword):
    matched = []
    kw = keyword.strip().lower()
    if kw == "":return matched
    for note in notes:
        if kw in note["title"].lower() or kw in note["content"].lower():
            matched.append(note["title"])
    return matched

def sum_tokens_by_engine(records):
    totals = {}
    for engine,tokens in records:
        totals[engine] = totals.get(engine, 0) +tokens
    return totals

res1 = search_notes(notes, "python")
res2 = search_notes(notes, "大模型")
res3 = sum_tokens_by_engine(records)

print("搜 python：", res1)
print("搜 大模型：", res2)
print("引擎汇总：", res3)



