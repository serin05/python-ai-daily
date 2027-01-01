# 🌱 python-ai-daily — Python 内功 & 算法每日精进记录

记录从零基础向全栈 AI 工程师进阶过程中的每日纯白纸手写练习、工程排障与算法刷题。

## 📂 目录规划

```text
python-ai-daily/
├── practice/      # 纯 Python 白纸独立编程内功题（专治细节手滑与独立建模）
├── algorithms/    # LeetCode Hot 100 高频算法刷题（后续开启）
└── notes/         # 轻量踩坑复盘与核心速记
```

## 📅 打卡记录

| 日期 | 题目 / 内容 | 核心练习点 | 文件 |
| --- | --- | --- | --- |
| 2026-12-22 | Day 01 · AI 推理日志速度统计器 | 函数返回值、防除0、字典遍历、极值统计 | `practice/day01_log_stats.py` |
| 2026-12-24 | Day 02 · AI 聊天记录清洗与角色分组统计 | 字符串清洗、空值过滤、字典分组计数、函数串联 | `practice/day02_chat_filter.py` |
| 2026-12-25 | Day 03 · 笔记关键词检索与引擎 Token 汇总 | 不区分大小写检索、`or` 条件、元组解包、字典 `.get()` 累加 | `practice/day03_search_and_sum.py` |
| 2026-12-26 | Day 04 · 词频统计与 Top-K 排行榜 | `.split()`、`.get()` 频次统计、`items()` + `lambda` 排序切片 | `practice/day04_top_k_ranker.py` |
| 2026-12-27 | Day 05 · 面向对象入门 `ChatSession` 类 | `class`、`__init__`、`self`、类与对象隔离、方法互调 | `practice/day05_chat_class.py` |
| 2026-12-28 | Day 06 · 面向对象 + 安全 JSON 持久化库 | `class` 方法封装、`with open`、`json.load/dump`、双异常兜底 | `practice/day06_json_store.py` |
| 2026-12-29 | Day 07 · Python 异步并发与 `httpx` 实战 | `async/await`、`asyncio.gather` 3倍提速、`httpx.AsyncClient` | `practice/day07_async_concurrency.py` |
| 2026-12-30 | Day 08 · 密码加盐哈希与迷你用户认证类 | PBKDF2-SHA256、随机盐 `secrets`、`hmac.compare_digest`、`AuthManager` 类 | `practice/day08_password_auth.py` |
| 2026-12-31 | Day 09 · JWT 登录令牌签发与黑客攻防实验 | `PyJWT`、`HS256`、`exp` 过期控制、防篡改与双异常拦截 | `practice/day09_jwt_token.py` |
| 2027-01-01 | Day 10 · FastAPI + JWT + `Depends` 接口鉴权闭环 | `HTTPBearer`、`Depends` 守门员、`HTTPException 401`、`TestClient` 6 项全测 | `practice/day10_fastapi_jwt_auth.py` |
