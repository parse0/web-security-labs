模块总览：学了什么，怎么判断
# Brute Force

## 这个模块学什么
- 识别可爆破点
- 判断成功/失败响应
- 工具与脚本实现
- 防御方案

## 已覆盖靶场
| 靶场      | 难度  | 关键点     | 链接                                         |
| ------- | --- | ------- | ------------------------------------------ |
| DVWA    | Low | 无验证码无限速 | [dvwa-low](brute-force/dvwa-low/README.md) |
| Pikachu | -   | ...     | ...                                        |

## 通用 checklist
见 [checklist.md](checklist.md)

## 脚本复用
`common/http_client.py` 提供请求封装，各关卡 `solve.py` 只改配置。