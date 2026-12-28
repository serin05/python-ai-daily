# 白纸内功 Day 06：面向对象 + 安全 JSON 持久化笔记库（15 分钟纯白纸！）
#
# 【今日重点：把 3 个核心内功焊在一起！】
#   1. 复习昨天刚学的面向对象：class / __init__ / self / 方法互调（这次拼对 title 哦！）
#   2. 巩固文件读写：with open(..., encoding="utf-8") as f: + json.load / json.dump
#   3. 巩固防崩溃异常处理：try / except (FileNotFoundError, json.JSONDecodeError)
#
# 【题目需求】请纯白纸独立写出一个 NoteStore 类（4 个超短方法）：
#   顶部记得先：import json
#
#   1. __init__(self, filepath)：
#      - 保存文件路径：self.filepath = filepath
#      - 立刻调用自己的 load() 方法把旧笔记读进内存：self.notes = self.load()
#
#   2. load(self)：
#      - 在 try 里：用 with open(self.filepath, "r", encoding="utf-8") as f: 返回 json.load(f)
#      - 在 except (FileNotFoundError, json.JSONDecodeError): 里返回空列表 []
#
#   3. save(self)：
#      - 用 with open(self.filepath, "w", encoding="utf-8") as f:
#        把 self.notes 写入文件：json.dump(self.notes, f, ensure_ascii=False, indent=2)
#
#   4. add_note(self, title, content)：
#      - 往 self.notes 里追加 {"title": title, "content": content}
#      - 立刻调用 self.save() 永久落盘！
#
# 【底部调用测试（模拟“写入 -> 重启程序 -> 依然有记忆”！）】
#   - store1 = NoteStore("test_notes.json")
#   - store1.add_note("FastAPI", "高性能 Python 后端框架")
#   - store1.add_note("Agentic RAG", "大模型自主调用本地工具与向量库")
#   - store2 = NoteStore("test_notes.json")   # 造一个全新对象模拟程序重启！
#   - print(f"重启后读取到 {len(store2.notes)} 条笔记：", store2.notes)
#   （预期输出：重启后读取到 2 条笔记，且再跑一次会叠加变成 4 条，证明硬盘真存住了！）

# 请从下面开始纯白纸手写（写完先在 PyCharm 右键运行试试看！）：
import json

class NoteStore:
    def __init__(self, filepath):
        self.filepath = filepath
        self.notes = self.load()

    def load(self):
        try:
            with open(self.filepath,"r",  encoding="utf-8") as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def save(self):
        with open(self.filepath,"w", encoding="utf-8") as f:
            json.dump(self.notes,f, ensure_ascii=False, indent=2)

    def add_note(self, title,content):
        self.notes.append({"title":title,"content":content})
        self.save()
store1 = NoteStore("test_notes.json")
store1.add_note("FastAPI", "高性能 Python 后端框架")
store1.add_note("Agentic RAG", "大模型自主调用本地工具与向量库")
store2 = NoteStore("test_notes.json")
print(f"重启后读取到 {len(store2.notes)} 条笔记：", store2.notes)

