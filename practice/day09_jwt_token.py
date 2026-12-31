# 白纸内功 Day 09（2026 跨年收官篇 · AI 实习拼图 #2 核心）：JWT 登录令牌（签发 / 过期校验 / 防篡改实战）！
#
# 【30 秒看懂 JWT（JSON Web Token）的三段式结构】
#   一串真实 JWT 长这样（用两个小数点 "." 隔开 3 段）：
#       Header（算法头） . Payload（用户信息+过期时间） . Signature（服务端密钥盖章）
#
#   ⚠️ 面试必考两大铁律：
#     1. Payload 只是 Base64 编码（不是加密！），任何人都能解码看内容
#        → 所以绝不能把密码、API Key 塞进 JWT！只放 username、role、过期时间 exp！
#     2. 第三段 Signature 是后端用 SECRET_KEY 盖的防伪火漆印：
#        如果黑客偷偷把 Payload 里的 "user" 改成 "admin"，签名瞬间对不上，立刻被拦下！

import base64
import json
from datetime import datetime, timedelta, timezone

import jwt

# 真实项目里 SECRET_KEY 必须放在 .env 环境变量里，绝不写死在公开代码里！
SECRET_KEY = "local-practice-super-secret-key-change-in-prod-32bytes"
ALGORITHM = "HS256"


# === 🌟 TODO 1（只需 4 行！）：签发一张带过期时间的 JWT 登录通行证 ===
# 提示：
#   1) 计算过期时刻（UTC 时间）：
#      exp = datetime.now(timezone.utc) + timedelta(seconds=expire_seconds)
#   2) 组装载荷字典 payload：
#      payload = {"sub": username, "role": role, "exp": exp}
#      （"sub" 是 JWT 标准字段 subject，代表“通行证属于谁”；"exp" 是标准过期时间！）
#   3) 用 jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM) 生成并返回字符串
def create_access_token(username: str, role: str = "user", expire_seconds: int = 60) -> str:
    # 请在下面写出 TODO 1（写完删掉 pass！）：
    exp = datetime.now(timezone.utc) + timedelta(seconds=expire_seconds)
    payload = {"sub": username, "role": role, "exp": exp}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)



# === 🌟 TODO 2（只需 8 行！）：校验 JWT 通行证（识别「已过期」和「被篡改/伪造」）===
# 提示：用 try / except 包住解码逻辑：
#   - try 块里：
#       return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
#       （注意：decode 的参数名是复数 algorithms=[ALGORITHM] 列表！）
#   - except jwt.ExpiredSignatureError:
#       print("  ⛔ 拦截成功：通行证已过期，请重新登录！")
#       return None
#   - except jwt.InvalidTokenError:
#       print("  ⛔ 拦截成功：通行证无效或被黑客篡改！")
#       return None
def verify_access_token(token: str):
    # 请在下面写出 TODO 2（写完删掉 pass！）：
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except jwt.ExpiredSignatureError:
        print(" -拦截成功: 通行证已过期,请重新登录!")
        return None
    except jwt.InvalidTokenError:
        print("⛔ 拦截成功：通行证无效或被黑客篡改")
        return None


def _simulate_hacker_tamper(token: str) -> str:
    """模拟黑客：把中间段 Payload 解码，偷偷把 role 改成 admin 再拼回去（但没服务器密钥！）"""
    header_b64, payload_b64, sig_b64 = token.split(".")
    # Base64 补齐等号后解码成字典
    padded = payload_b64 + "=" * (-len(payload_b64) % 4)
    data = json.loads(base64.urlsafe_b64decode(padded))
    data["role"] = "admin"  # 😈 黑客试图提权成管理员！
    fake_payload_b64 = base64.urlsafe_b64encode(
        json.dumps(data).encode("utf-8")
    ).decode("utf-8").rstrip("=")
    return f"{header_b64}.{fake_payload_b64}.{sig_b64}"


if __name__ == "__main__":
    print("=== 1. 正常登录：给 alice 签发 60 秒有效的 JWT 通行证 ===")
    token = create_access_token("alice", role="pro", expire_seconds=60)
    print("生成的 JWT（3段用点隔开）:\n ", token)
    print("正常校验结果:", verify_access_token(token))

    print("\n=== 2. 黑客攻防实验 ①：偷改 Payload 把 role 改成 admin ===")
    tampered = _simulate_hacker_tamper(token)
    print("篡改后的校验结果:", verify_access_token(tampered))  # 预期被拦截并返回 None

    print("\n=== 3. 黑客攻防实验 ②：用假密钥伪造通行证 ===")
    fake_token = jwt.encode({"sub": "hacker", "role": "admin"}, "wrong-key-123456789012345678901234", algorithm="HS256")
    print("伪造 Token 校验结果:", verify_access_token(fake_token))  # 预期被拦截并返回 None

    print("\n=== 4. 过期拦截实验 ③：签发一张 1 秒前已过期的通行证 ===")
    expired_token = create_access_token("alice", role="pro", expire_seconds=-1)
    print("过期 Token 校验结果:", verify_access_token(expired_token))  # 预期触发 ExpiredSignatureError 并返回 None
