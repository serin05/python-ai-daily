# 白纸内功 Day 04：词频统计 & Top-K 排行榜（15 分钟轻装白纸练手！）
#
# 【今日重点】
#   1. 巩固 Day 03 刚学会的字典累加神器：counts[w] = counts.get(w, 0) + 1（用 = 不是 +=！）
#   2. 巩固函数调用 & 打印万能公式：res = 函数名(参数) -> print(res)
#   3. 新解锁 1 个大招：用 sorted(..., key=lambda item: item[1], reverse=True)[:k] 排 Top-K！
#
# 【题目需求】请纯白纸独立完成 2 个超短函数 + 调用打印：
#   1. 定义函数 count_words(text)：
#      - 把 text 全部转小写并按空格拆成单词列表：words = text.lower().split()
#      - 建空字典 counts = {}，遍历 words 统计每个词出现几次
#      - 循环结束后返回 counts
#
#   2. 定义函数 get_top_k(counts, k=3)：
#      - 把 counts.items() 按“出现次数”从大到小排序：
#          ranked = sorted(counts.items(), key=lambda item: item[1], reverse=True)
#        （理解：每条 item 是 ("python", 3)，item[0] 是单词，item[1] 是次数！）
#      - 用切片返回前 k 名：return ranked[:k]
#
#   3. 调用并打印验证：
#      - 先统计：word_counts = count_words(sample_text)
#      - 再取前三：top3 = get_top_k(word_counts, 3)
#      - 打印全部词频和 Top 3 排行
#      （预期正确结果：
#          全部词频：{'fastapi': 2, 'python': 3, 'rag': 2, 'ollama': 1, 'react': 1}
#          Top 3：[('python', 3), ('fastapi', 2), ('rag', 2)] ）

sample_text = "FastAPI Python RAG python fastapi ollama Python rag React"

# 请从下面开始纯白纸手写（写完先自己在 PyCharm 右键运行试试看！）
def count_words(text):
    words = text.lower().split()
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts

def get_top_k(counts, k=3):
    ranked = sorted(counts.items(), key=lambda item: item[1], reverse=True)
    return ranked[:k]

word_counts = count_words(sample_text)
top3 = get_top_k(word_counts, 3)
print(f"全部频词: {word_counts}, top3: {top3}")



