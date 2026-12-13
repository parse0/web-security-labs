dvwa-low-brute_force writeup
## 1. 基本信息

| 项目             | 内容                                     |
| -------------- | -------------------------------------- |
| 靶场             | DVWA (Damn Vulnerable Web Application) |
| 模块             | Brute Force（暴力破解）                      |
| Security Level | Low                                    |
| 靶机环境           | CentOS 7 + Apache + PHP 5.4 + MariaDB  |
| 测试工具           | Burp Suite、Firefox                     |
| 测试日期           | 2026-12-06                             |

## 2. 目标
通过登录框爆破出 admin 的正确密码，进入受保护页面。

## 3. 环境准备
- 靶机 IP：`192.168.73.135`
- DVWA 访问地址：`http://192.168.73.135/DVWA`
- DVWA Security 设为 `Low`
- 浏览器代理指向 Burp：`127.0.0.1:8080`
- URL：`http://192.168.73.135/DVWA/vulnerabilities/brute/`
- 工具：浏览器、Burp Suite、Python3 + requests（安装第三方库）
- 字典：`passwords.txt`（4 个常见弱口令）
- 登录状态：已登录 DVWA，security level=low

## 4. 观察与信息收集
- 登录表单字段：`username`、`password`、`Login`
- 请求方法：GET
- 请求带 Cookie：`PHPSESSID="f05oqu0b5hbhsnba5r94mvlqd5"`、`security=low`
- 失败页面提示：`Username and/or password incorrect.`
- 成功页面包含：`Welcome to the password protected area admin`
- 无验证码、无失败次数限制，无 CSRF token、无速率限制提示

## 5. 假设与验证
- 假设 1：失败提示固定，可用关键字判断成功/失败。  
    验证：手动输错一次，确认提示一致。
- 假设 2：无锁定和验证码，可连续尝试。  
    验证：连续输错 5 次，仍可继续。
- 假设 3：成功页面有独有关键字。  
	验证：手动输对密码 `admin/password`，确认关键字只在成功页出现。


## 6. 复现步骤
### 6.1手工探测
1. 浏览器访问 DVWA → 点左侧 **Brute Force**
2. 随便输 `admin` / `123`，点 Login，
3. 观察到两点：
	1. 请求为 **GET**​ 方式，参数明文出现在 URL 中：`/DVWA/vulnerabilities/brute/?username=admin&password=123&Login=Login#`
	2. 失败时页面固定返回 `Username and/or password incorrect.`
4. 连续多次输入 `admin` / `123`，点 Login，还是同样的错误回显，且没有提示登录次数限制，仍可继续。
5. 输正确账号 `admin` / `password`，返回 **Welcome to the password protected area admin**
> 结论：GET 请求、参数明文、错误回显固定，具备自动化爆破条件。

### 6.2 Burp Suite实现
#### 6.2.1 Burp 抓包
开启 Intercept，再次提交登录请求，抓到如下数据包：
```http
GET /DVWA/vulnerabilities/brute/?username=admin&password=123&Login=Login HTTP/1.1
Host: 192.168.73.135
Cookie: Cookie: security=low; PHPSESSID=f05oqu0b5hbhsnba5r94mvlqd5
```
右键 → **Send to Intruder**。

#### 6.2.2 配置 Intruder
**Positions 标签**
- 点击 Clear § 清除默认标记
- 仅选中密码值，点击 Add §：
    ```
    password=§123§
    ```
- Attack type 选择 **Sniper Attack** 

**Payloads 标签**
- Payload type：Simple list
- 填入字典：
    ```
    123456
    password
    admin
    qwerty
    ```
- 或者也可以选择 Runtime file 添加自己准备好的密码文件，进行上传

**Settings → Grep - Match**
- 勾选 Flag responses matching these expressions
- 添加匹配字符串：`Welcome to the password protected area`

#### 6.2.3 执行攻击
点击 Start attack，观察结果：

| Payload  | Length | Welcome 匹配 标签上 |
| -------- | ------ | -------------- |
| 抓包的123   | 4825   |                |
| 123456   | 4824   |                |
| password | 4868   | 1              |
| admin    | 4824   |                |
| qwerty   | 4825   |                |

`password` 一行 长度明显不同 且命中匹配串，判定为正确密码。

#### 6.2.4 验证
回到登录页输入 `admin` / `password`，成功进入受保护区域，页面返回：

```
Welcome to the password protected area admin
```

### 6.3 脚本复现
1. 浏览器登录 DVWA，设 security=low；
2. F12 抓请求，记录 URL、 表单参数、Cookie；
3. 手动输对一次，记录成功关键字；
4. 写 solve.py 复现
5. 关键代码：
```python
resp = requests.post(TARGET_URL, data=data, cookies=COOKIES)  
  
# 从响应里提取<pre> 标签内容  
soup = BeautifulSoup(resp.text,"html.parser")  
pre = soup.find("pre")
```
6. 运行脚本，想执行什么命令就传什么


## 7. 漏洞原理
- 对用户的输入完全信任，没有进行过滤和转义


## 8. 危害说明
- 容易被植入恶意程序

## 9. 修复建议
1. 初期可以黑名单过滤，但是黑名单总也列不全
2. 正确的应该是“白名单+转义”双保险


## 10. 复盘与坑
- 坑 1：把元字符整个知识体系复习了一遍，了解的更加深刻每个字符的含义
- 坑 2：打暴力破解是get请求，这次自己查资料写的POST请求脚本，语法上略有小瑕疵，继续努力
- 学到：学到了BeautifulSoup库，拿网站源码，很有帮助，以及python基础语法的 字符串，元祖，字典相互转换，把之前的知识串联起来