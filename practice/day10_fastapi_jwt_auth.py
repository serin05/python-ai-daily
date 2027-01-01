# 白纸内功 Day 10（2027 新年第一课 · 实习拼图 #2 终极大合体）：FastAPI + 密码加盐 + JWT + Depends 接口守门员！
#
# 【30 秒看懂真实公司后端的登录鉴权闭环】
#   1. POST /register : 用户提交账密 → 用 Day 08 的 PBKDF2 随机盐加密后存入 USERS_DB
#   2. POST /login    : 校验密码通过 → 用 Day 09 的 PyJWT 签发一张 access_token 通行证
#   3. GET  /me       : 任何需要“登录才能访问”的接口，只要在参数里挂上：
#                          current_user: str = Depends(get_current_user)
#                       FastAPI 就会在进入函数之前，自动派“守门员”检查请求头里的
#                       Authorization: Bearer <token> —— 没带/伪造/过期直接拦下报 401！

import hashlib
import hmac
import secrets
from datetime import datetime, timedelta, timezone

import jwt
from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from fastapi.testclient import TestClient
from pydantic import BaseModel

# === 复用你 Day 08 & Day 09 亲手写通的底层加密与 JWT 工具 ===
SECRET_KEY = "new-year-2027-super-secret-jwt-key-at-least-32bytes"
ALGORITHM = "HS256"


def _pbkdf2_hex(password: str, salt: str) -> str:
    return hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), 100_000).hex()


def hash_password(password: str) -> str:
    salt = secrets.token_hex(16)
    return f"{salt}:{_pbkdf2_hex(password, salt)}"


def verify_password(password: str, stored: str) -> bool:
    if ":" not in stored:
        return False
    salt, saved_hash = stored.split(":", 1)
    return hmac.compare_digest(_pbkdf2_hex(password, salt), saved_hash)


def create_access_token(username: str, expire_seconds: int = 300) -> str:
    exp = datetime.now(timezone.utc) + timedelta(seconds=expire_seconds)
    return jwt.encode({"sub": username, "exp": exp}, SECRET_KEY, algorithm=ALGORITHM)


def verify_access_token(token: str):
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except jwt.InvalidTokenError:
        return None


# === FastAPI 应用、请求模型与内置 Bearer 令牌提取器 ===
app = FastAPI(title="Day 10 · FastAPI JWT 鉴权实战")
security = HTTPBearer()         # 自动从请求头 Authorization: Bearer <token> 抠出 token
USERS_DB: dict[str, str] = {}   # 模拟数据库 users 表：{用户名: "随机盐:密文"}


class AuthBody(BaseModel):
    username: str
    password: str


# 【参考示例接口】注册接口（注意看如何用 raise HTTPException 返回标准 400 错误！）
@app.post("/register")
def register(body: AuthBody):
    if body.username in USERS_DB:
        raise HTTPException(status_code=400, detail="用户名已存在")
    USERS_DB[body.username] = hash_password(body.password)
    return {"msg": f"注册成功，欢迎 {body.username}！"}


# === 🌟 TODO 1（约 6 行）：实现登录接口 POST /login ===
# 需求：
#   1) 从 USERS_DB.get(body.username) 取出密文 stored
#   2) 如果 (not stored) 或 (not verify_password(body.password, stored))：
#      抛出 401 异常：raise HTTPException(status_code=401, detail="用户名或密码错误")
#   3) 校验通过！调用 create_access_token(body.username) 生成 token
#   4) 返回字典：{"access_token": token, "token_type": "bearer"}
@app.post("/login")
def login(body: AuthBody):
    # 请在下面写出 TODO 1（写完删掉 pass！）：
    stored = USERS_DB.get(body.username)
    if not stored or not verify_password(body.password, stored):
        raise HTTPException(status_code=401, detail="用户名或密码错误")
    else:
        token = create_access_token(body.username)
        return {"access_token": token, "token_type": "bearer"}


# === 🌟 TODO 2（约 5 行 · 面试王炸考点！）：编写 FastAPI 守门员依赖函数 get_current_user ===
# 原理：当接口参数写 Depends(get_current_user) 时，FastAPI 会自动先运行这个函数：
#   - 参数 creds 由 Depends(security) 自动注入，creds.credentials 就是去掉 "Bearer " 后的纯 JWT 字符串！
# 需求：
#   1) 调用 payload = verify_access_token(creds.credentials)
#   2) 如果 not payload：
#      抛出 401 异常：raise HTTPException(status_code=401, detail="登录已过期或通行证无效")
#   3) 返回通行证里的用户名：return payload["sub"]
def get_current_user(creds: HTTPAuthorizationCredentials = Depends(security)) -> str:
    # 请在下面写出 TODO 2（写完删掉 pass！）：
    payload = verify_access_token(creds.credentials)
    if not payload:
        raise HTTPException(status_code=401, detail="登录一过期或通行证一失效")
    else:
        return payload["sub"]


# === 🌟 TODO 3（只需 1 行！）：给隐私接口 GET /me 挂上守门员 ===
# 需求：
#   - 保持函数签名里的 current_user: str = Depends(get_current_user) 不动
#   - 返回字典：{"username": current_user, "vip_data": f"欢迎回来，{current_user}！这是只有登录用户能看的私密数据"}
@app.get("/me")
def read_me(current_user: str = Depends(get_current_user)):
    # 请在下面写出 TODO 3（写完删掉 pass！）：
    return {"username": current_user, "vip_data": f"欢迎回来 {current_user}!这是只有登录用户能看的私密数据"}



# === 内置 FastAPI TestClient 全自动测试（无需手启 uvicorn，直接右键运行即可模拟真实 HTTP 请求！）===
if __name__ == "__main__":
    client = TestClient(app)

    print("1. 注册新用户 alice:")
    r1 = client.post("/register", json={"username": "alice", "password": "secret123"})
    print("  ", r1.status_code, r1.json())

    print("\n2. 故意用错误密码登录（预期 401）:")
    r2 = client.post("/login", json={"username": "alice", "password": "wrong"})
    print("  ", r2.status_code, r2.json())

    print("\n3. 用正确密码登录拿 JWT 通行证（预期 200）:")
    r3 = client.post("/login", json={"username": "alice", "password": "secret123"})
    print("  ", r3.status_code, r3.json())
    token = r3.json().get("access_token", "")

    print("\n4. 不带 Token 强闯隐私接口 /me（预期被守门员拦下 401/403）:")
    r4 = client.get("/me")
    print("  ", r4.status_code, r4.json())

    print("\n5. 带伪造 Token 强闯 /me（预期 401）:")
    r5 = client.get("/me", headers={"Authorization": "Bearer fake.hacker.token"})
    print("  ", r5.status_code, r5.json())

    print("\n6. 带真实 Bearer Token 访问 /me（预期 200 并认出 alice！）:")
    r6 = client.get("/me", headers={"Authorization": f"Bearer {token}"})
    print("  ", r6.status_code, r6.json())
