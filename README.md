# Web Security Labs

OWASP 靶场学习记录：writeup + 可复用脚本 + 防御笔记。
仅用于授权靶场，详见 [DISCLAIMER.md](DISCLAIMER.md)。

## 已完成模块

| 模块          | 靶场      | 难度  | Writeup                                | 脚本                   |
| ----------- | ------- | --- | -------------------------------------- | -------------------- |
| Brute Force | DVWA    | Low | [链接](brute-force/dvwa-low/README.md)   | [solve.py](solve.py) |
| Brute Force | Pikachu | -   | 进行中[链接](brute-force/pikachu/README.md) |                      |

## 目录结构
- `brute-force/`：暴力破解模块，含 checklist 和各靶场 writeup
- `common/`：复用代码和字典
- `docs/`：环境搭建记录

## 如何运行

```bash
pip install requests
python brute-force/dvwa-low/solve.py --target ... --cookie ... --success-keyword ...