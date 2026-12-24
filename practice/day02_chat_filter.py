# 白纸内功 Day 02：AI 聊天记录清洗 & 角色分组统计器（纯白纸独立手写，不给代码骨架！）
#
# 【题目需求】
# 下面是一组从前端发来的“脏”聊天记录 raw_messages（有的 role 大写了，有的前后带空格，还有空白废消息）：
#
# 请你在下面独立完成 3 件事：
#   1. 定义函数 clean_messages(raw_messages)：
#      - 创建一个空列表 cleaned = []
#      - 遍历 raw_messages 里的每条消息字典 msg：
#          a) 取出 role，去掉首尾空格并全部转成小写：msg["role"].strip().lower()
#          b) 取出 content，去掉首尾空格：msg["content"].strip()
#          c) 如果清洗后的 content == ""（空消息），用 continue 跳过！（注意缩进！）
#          d) 否则，把 {"role": role, "content": content} 追加进 cleaned
#      - 返回 cleaned
#
#   2. 定义函数 count_by_role(messages)：
#      - 创建一个空字典 counts = {}
#      - 遍历 messages 里的每条消息 msg，统计每个 role 出现了几次
#        （小提示：可以用 counts[role] = counts.get(role, 0) + 1，也可以用 if role in counts: ... else: ...）
#      - 返回 counts
#
#   3. 串联调用并打印：
#      - 先清洗：valid_msgs = clean_messages(raw_messages)
#      - 再统计：role_counts = count_by_role(valid_msgs)
#      - 打印有效消息条数 + 角色统计字典
#      （预期正确结果：有效消息 4 条，角色统计 {'user': 2, 'assistant': 1, 'system': 1}）

raw_messages = [
    {"role": "USER", "content": "  你好，什么是 FastAPI？  "},
    {"role": "assistant", "content": "FastAPI 是高性能 Python Web 框架。"},
    {"role": "user", "content": "   "},
    {"role": "USER", "content": "  怎么连本地 Ollama？"},
    {"role": "assistant", "content": ""},
    {"role": "system", "content": "你是一个简洁的 AI 助手。"},
]

# 请从下面开始纯白纸手写（写完先在 PyCharm 右键运行，有红字先自己读一读试着修！）：
def clean_messages(messages):
    cleaned = []
    for msg in messages:
        role = msg["role"].strip().lower()
        content = msg["content"].strip().lower()
        if content == "":
            continue
        else:
            cleaned.append({"role": role, "content": content})
    return cleaned


def count_by_role(messages):
    counts = {}
    for msg in messages:
        role = msg["role"].strip()
        if role in counts:
            counts[role] += 1
        else:
            counts[role] = 1
    return counts

valid_msgs = clean_messages(raw_messages)
role_counts = count_by_role(valid_msgs)
print(f"有效信息{len(valid_msgs)}条, 角色统计{role_counts}")




