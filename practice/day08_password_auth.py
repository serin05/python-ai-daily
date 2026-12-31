# 白纸内功 Day 08（AI 实习拼图 #2 前置核心）：密码加盐加密 + 迷你用户认证系统！
#
# 【1 分钟看懂真实后端怎么存用户密码（面试高频必问！）】
#   1. 绝不明文存密码：数据库被拖库时，明文密码会直接泄露用户隐私。
#   2. 单纯做哈希也不够，必须「加随机盐（Salt）」：
#      即使 alice 和 bob 都设了一样的弱密码 "123456"，因为每个人的随机盐不同，
#      算出来的密文也会完全不同（彻底防御“彩虹表”撞库攻击！）。
#   3. 存库格式："随机盐:密文指纹"（例如 "a3f9...:8d2c..."），登录校验时按 ":" 拆出盐重算比对。
#   4. 用 hmac.compare_digest(a, b) 代替 == 比对密文，防止黑客通过耗时长短猜密码（时序攻击）。

import hashlib
import hmac
import secrets


def _pbkdf2_hex(password: str, salt: str) -> str:
    """官方标准 PBKDF2-HMAC-SHA256 慢哈希（重复计算 10 万次，极大拖慢暴力破解速度）"""
    dk = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        100_000,
    )
    return dk.hex()


# === 🌟 TODO 1（2 个超短函数，各 3~5 行）：实现加盐加密 & 登录密码校验 ===
# 1) hash_password(password: str) -> str
#    - 生成 16 字节随机十六进制盐：salt = secrets.token_hex(16)
#    - 调用 _pbkdf2_hex(password, salt) 算出 hashed
#    - 返回拼接字符串：f"{salt}:{hashed}"
def hash_password(password: str) -> str:
    # 请在下面写出 TODO 1-1（写完删掉 pass！）：
    salt = secrets.token_hex(16)
    hashed = _pbkdf2_hex(password, salt)
    return f"{salt}:{hashed}"



# 2) verify_password(password: str, stored: str) -> bool
#    - 安全防呆：如果 ":" not in stored，直接 return False
#    - 按第一个冒号拆开：salt, saved_hash = stored.split(":", 1)
#    - 用同一个 salt 重新算一次指纹：new_hash = _pbkdf2_hex(password, salt)
#    - 返回安全比对结果：hmac.compare_digest(new_hash, saved_hash)
def verify_password(password: str, stored: str) -> bool:
    # 请在下面写出 TODO 1-2（写完删掉 pass！）：
    if ":" not in stored:
        return False
    salt, saved_hash = stored.split(":", 1)
    new_hash = _pbkdf2_hex(password, salt)
    return hmac.compare_digest(new_hash, saved_hash)



# === 🌟 TODO 2（纯白纸手写类！注意防缩进掉出 class 外面 + 每个方法检查 return！）===
# 请独立写出 class AuthManager:（包含 3 个方法，每个只要 2~5 行）：
#   1) __init__(self)：
#      - 初始化空字典 self.users = {}（存放 {用户名: "随机盐:密文"}）
#   2) register(self, username: str, password: str) -> bool：
#      - 如果 username 已经在 self.users 里（重复注册），返回 False
#      - 否则调用 hash_password(password) 存入 self.users[username]，返回 True
#   3) login(self, username: str, password: str) -> bool：
#      - 用 stored = self.users.get(username) 取出该用户的密文
#      - 如果没找到（not stored），返回 False
#      - 否则调用并返回 verify_password(password, stored)

# 请从下面开始手写 class AuthManager（写完右键运行自测！）：
class AuthManager:
    def __init__(self):
        self.users = {}
    def register(self, username: str, password: str) -> bool:
        if username in self.users:
            return False
        else:
            self.users[username] = hash_password(password)
            return True
    def login(self, username: str, password: str) -> bool:
        stored = self.users.get(username)
        if not stored:
            return False
        else:
            return verify_password(password, stored)




if __name__ == "__main__":
    auth = AuthManager()

    # 测试 1：alice 和 bob 设置了【一模一样】的密码 "123456"
    print("alice 首次注册:", auth.register("alice", "123456"))   # 预期 True
    print("bob   首次注册:", auth.register("bob", "123456"))     # 预期 True
    print("alice 重复注册:", auth.register("alice", "999999"))   # 预期 False

    # 亲眼见证「随机盐」的威力：密码相同，但库里存的密文完全不同！
    print("\nalice 存库密文:", auth.users["alice"][:45] + "...")
    print("bob   存库密文:", auth.users["bob"][:45] + "...")
    print("两人密文是否不同:", auth.users["alice"] != auth.users["bob"])  # 预期 True

    # 测试 2：登录校验
    print("\nalice 正确密码登录:", auth.login("alice", "123456"))    # 预期 True
    print("alice 错误密码登录:", auth.login("alice", "654321"))      # 预期 False
    print("不存在的用户登录:  ", auth.login("hacker", "123456"))     # 预期 False
