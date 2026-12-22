# 白纸内功 Day 01：AI 推理日志速度统计器（纯白纸独立手写，不给代码骨架！）
#
# 【题目需求】
# 下面是一组模拟的大模型推理日志 logs（列表套字典）：
#   - engine：引擎名称（"local" 或 "cloud"）
#   - tokens：生成的词数
#   - seconds：耗时（秒）；如果为 0 表示那次请求失败了！

#
# 请你在下面独立完成 3 件事：
#   1. 定义函数 calc_speed(tokens, seconds)：
#      - 如果 seconds <= 0，返回 0.0（防止除以 0 崩溃！）
#      - 否则返回 round(tokens / seconds, 1)
#
#   2. 定义函数 summarize_logs(logs)：
#      - 遍历 logs 里的每条日志
#      - 遇到失败请求（seconds <= 0）直接跳过（continue）
#      - 统计：
#          a) 有效请求总次数 valid_count
#          b) 本地引擎（"local"）有效请求次数 local_count
#          c) 所有有效请求中，最快的生成速度 max_speed（调用你写的 calc_speed 来算！）
#      - 返回一个字典：{"valid_count": ..., "local_count": ..., "max_speed": ...}
#
#   3. 调用 summarize_logs(logs) 拿到结果，打印出三项统计数据！
#      （预期正确结果：有效请求 3 次，本地有效 2 次，最高速度 160.0 tokens/s）
logs = [
    {"engine": "local", "tokens": 140, "seconds": 2.0},
    {"engine": "cloud", "tokens": 320, "seconds": 2.0},
    {"engine": "local", "tokens": 210, "seconds": 3.0},
    {"engine": "local", "tokens": 0, "seconds": 0.0},
]
def calc_speed(tokens, seconds):
    if seconds <= 0:
        return 0.0
    else:
        return round(tokens/ seconds, 1)

def summarize_logs(logs):
    valid_count = 0
    local_count = 0
    max_speed = 0.0
    for log in logs:
        if log["seconds"] <= 0:
            continue
        valid_count += 1
        if log["engine"] == "local":
            local_count += 1
        speed = calc_speed(log["tokens"], log["seconds"])
        if speed > max_speed:
            max_speed = speed

    result = {
        "valid_count": valid_count,
        "local_count": local_count,
        "max_speed": max_speed,
    }
    return result
stats = summarize_logs(logs)
print(f"有效请求: {stats['valid_count']}次, 本地有效: {stats['local_count']}次, 最高速度: {stats['max_speed']}")









# 请从下面开始纯白纸手写（写完先自己在 PyCharm 右键运行，报错先试着自己读红字修一修！）：

