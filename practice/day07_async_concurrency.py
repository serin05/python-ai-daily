# 白纸内功 Day 07（找 AI 实习高频考点！）：Python 异步并发（async/await + asyncio.gather + httpx）
#
# 💡 10 秒厨房类比（彻底记住同步 vs 异步！）：
#   - 同步（time.sleep / requests）：厨师烧 3 壶水，必须干站着盯 1 秒等第 1 壶开，再烧第 2 壶 -> 共 3 秒！
#   - 异步（await asyncio.sleep / await client.get）：厨师按下第 1 壶开关后【立刻转身】开第 2、3 壶 -> 3 壶同时烧只花 1 秒！
#   - 大模型接口动辄等 3~10 秒（典型 I/O 等待），AI 后端用异步并发就能 1 个人同时服务几十个用户不卡顿！

import asyncio
import time
import httpx


# === 对照组（已写好）：传统同步串行调用 3 次模拟 AI 请求（总耗时约 3.0 秒）===
def sync_call_ai(task_name, delay=1.0):
    time.sleep(delay)
    return f"{task_name} 完成"


def run_sync_demo():
    t0 = time.time()
    r1 = sync_call_ai("任务A", 1.0)
    r2 = sync_call_ai("任务B", 1.0)
    r3 = sync_call_ai("任务C", 1.0)
    cost = round(time.time() - t0, 2)
    print(f"[同步串行] 结果：{[r1, r2, r3]} ｜ 耗时：{cost} 秒（3 个任务排队等！）")


# === 🌟 TODO 1（只需 6 行！）：写出异步并发版，把 3 秒压缩到 1 秒！===
# 需求：
#   1) 补全异步函数 async_call_ai(task_name, delay=1.0)：
#      - 用 await asyncio.sleep(delay) 模拟非阻塞等待大模型响应
#      - 返回 f"{task_name} 完成"
#   2) 补全 run_async_demo()：
#      - 用 results = await asyncio.gather(
#            async_call_ai("任务A", 1.0),
#            async_call_ai("任务B", 1.0),
#            async_call_ai("任务C", 1.0),
#        )
#        同时并发启动 3 个任务！（注意前面要有 await！）
async def async_call_ai(task_name, delay=1.0):
    # 请在下面写出 TODO 1-A（2 行，写完删掉 pass！）
    await asyncio.sleep(delay)
    return f"{task_name}完成"


async def run_async_demo():
    t0 = time.time()
    # 请在下面写出 TODO 1-B（用 await asyncio.gather 同时跑 3 个任务，结果存进 results！）：
    results = await asyncio.gather(
        async_call_ai("任务A", 1.0),
        async_call_ai("任务B", 1.0),
        async_call_ai("任务C", 1.0),
    )


    cost = round(time.time() - t0, 2)
    print(f"[异步并发] 结果：{results} ｜ 耗时：{cost} 秒（3 个任务同时跑，快 3 倍！）")


# === 🌟 TODO 2（只需 6 行！）：真实异步 HTTP 请求库 httpx（requests 的企业级异步替代品！）===
# 需求：同时并发请求 3 次免费中文金句接口 https://v1.hitokoto.cn/，拿到 3 句实时金句！
# 提示：
#   async def fetch_quote(client, idx):
#       res = await client.get("https://v1.hitokoto.cn/", timeout=10)
#       data = res.json()
#       return f"金句{idx}：{data.get('hitokoto', '无')}"
#
#   在 run_httpx_demo() 里：
#       async with httpx.AsyncClient() as client:
#           quotes = await asyncio.gather(
#               fetch_quote(client, 1),
#               fetch_quote(client, 2),
#               fetch_quote(client, 3),
#           )
async def fetch_quote(client, idx):
    # 请在下面写出 TODO 2-A（3 行，写完删掉 pass！）：
    res = await client.get("http://v1.hitokoto.cn", timeout=10)
    data = res.json()
    return f"金句{idx}: {data.get('hitokoto', '无')}"


async def run_httpx_demo():
    t0 = time.time()
    quotes = []
    # 请在下面写出 TODO 2-B（用 async with httpx.AsyncClient() as client: + await asyncio.gather 并发抓 3 条金句！）：
    async with httpx.AsyncClient() as client:
        quotes = await asyncio.gather(
            fetch_quote(client, 1),
            fetch_quote(client, 2),
            fetch_quote(client, 3),

        )


    cost = round(time.time() - t0, 2)
    print(f"\n[httpx 真实并发连网] 仅耗时 {cost} 秒抓回 3 条实时金句：")
    for q in quotes:
        print("  ✨", q)


async def main():
    run_sync_demo()
    await run_async_demo()
    await run_httpx_demo()


if __name__ == "__main__":
    # Python 运行异步主函数的固定入口：asyncio.run(...)
    asyncio.run(main())
