# 白纸内功 Day 05：解锁面向对象（class 与 self）—— 手写迷你 ChatSession 会话类！
#
# 【1 分钟看懂 Python 的 class（以后看任何框架源码都不怕！）】
#   - class 就像“手机模具”，用它能造出很多台互相独立的手机（对象）：s1 = ChatSession("学习")
#   - __init__(self, ...)：出厂初始化方法，造新对象时自动运行，把属性挂在自己身上（self.xxx = ...）
#   - self：永远代表“当前这个对象自己”（s1 调方法时 self 就是 s1，s2 调方法时 self 就是 s2！）
#   - 你之前天天用的 str.strip()、dict.items()，本质都是 Python 官方在 str / dict 类里写好的方法！
#
# 【题目需求】请独立写出一个 ChatSession 类，包含 4 个超短方法（每个只要 1~3 行！）：
#   1. __init__(self, title)：
#      - 保存标题：self.title = title
#      - 创建空消息列表：self.messages = []
#
#   2. add_message(self, role, content)：
#      - 把 {"role": role, "content": content} 追加进 self.messages
#
#   3. count(self)：
#      - 返回当前会话的消息总条数：len(self.messages)
#
#   4. summary(self)：
#      - 返回格式化字符串：f"会话[{self.title}] 共 {self.count()} 条消息"
#
# 【调用测试（写完 class 后在最下面写这几行跑起来！）】
#   - 造两个独立会话对象：
#       s1 = ChatSession("FastAPI学习")
#       s2 = ChatSession("期末复习")
#   - 给 s1 加 2 条消息（user 和 assistant），给 s2 加 1 条消息（user）
#   - 打印 s1.summary() 和 s2.summary()
#   - 预期输出：
#       会话[FastAPI学习] 共 2 条消息
#       会话[期末复习] 共 1 条消息

# 请从下面开始手写（写完先在 PyCharm 右键运行，有报错先自己看一眼红字！）：
class ChatSession:

    def __init__(self, tittle):
        self.tittle = tittle
        self.messages = []

    def add_message(self, role, content):
        self.messages.append({
            "role": role,
            "content": content
        })

    def count(self):
        return len(self.messages)

    def summary(self):
        return f"会话{self.tittle}共{self.count()}条消息"

s1 = ChatSession("FastAPI学习")
s2 = ChatSession("期末复习")

s1.add_message("user", "什么是 FastAPI？")
s1.add_message("assistant", "高性能 Python Web 框架！")
s2.add_message("user", "期末重点有哪些？")

print(s1.summary())
print(s2.summary())



