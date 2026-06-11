# 第 5 周：文件读写与异常处理

本周目标：解决两个真实问题——
1. 程序一关数据就丢 → 学**文件读写**，让数据存到硬盘上
2. 用户一乱输入程序就崩 → 学**异常处理**，让程序优雅地应对意外

## 1. 写文件

```python
with open("diary.txt", "w", encoding="utf-8") as f:
    f.write("今天学会了写文件\n")
    f.write("Python 真有意思\n")
```

逐个解释：
- `open(文件名, 模式)` 打开文件。模式 `"w"` = write，写入（**会清空原有内容**）
- `encoding="utf-8"`：编码方式。**写中文必加**，否则 Windows 上容易乱码
- `with ... as f:`：把打开的文件交给变量 `f`，缩进块结束后自动关闭文件。
  固定句式，照着写就行
- `\n` 是换行符，`write` 不会自动换行，要自己加

模式 `"a"` = append，在文件末尾追加而不清空：

```python
with open("diary.txt", "a", encoding="utf-8") as f:
    f.write("这一行是后来补的\n")
```

## 2. 读文件

```python
# 一次性读出全部内容（字符串）
with open("diary.txt", "r", encoding="utf-8") as f:
    content = f.read()
print(content)

# 逐行处理（更常用）
with open("diary.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())    # strip() 去掉行尾的换行符和多余空格
```

读不存在的文件会报错 `FileNotFoundError`——怎么办？往下看。

## 3. 异常处理：try / except

到目前为止，程序一遇到错误就当场崩溃。比如：

```python
age = int(input("你几岁？> "))    # 用户输入"abc" → 程序崩溃！
```

`try/except` 的意思是「试着执行，出了错我来兜底」：

```python
try:
    age = int(input("你几岁？> "))
    print(f"明年你 {age + 1} 岁")
except ValueError:
    print("请输入数字，不要输入别的东西哦")
```

- `try:` 里放可能出错的代码
- `except 错误类型:` 里放出错时的应对——程序不崩，继续往下走
- `ValueError` 就是「值不对」的错误（"abc" 没法变成整数）

常见异常类型（都是老朋友了）：

| 异常 | 什么时候出现 |
|------|--------------|
| `ValueError` | `int("abc")`——类型转换的值不对 |
| `FileNotFoundError` | 读取不存在的文件 |
| `ZeroDivisionError` | 除以零 |
| `KeyError` / `IndexError` | 字典键不存在 / 列表序号越界（第 3 周见过） |

经典组合——「输错就重新来」：

```python
while True:
    try:
        age = int(input("你几岁？> "))
        break                      # 转换成功，跳出循环
    except ValueError:
        print("这不是数字，再试一次")
```

⚠️ 别滥用：只把真正可能出意外的一两行放进 try，不要把整个程序包进去——
那样出了 bug 你都不知道。

## 4. 用 JSON 保存复杂数据

`write` 只能写字符串，那列表、字典怎么存？用 JSON——
一种用文本表示数据的通用格式，长得几乎和 Python 的字典/列表一模一样：

```python
import json

contacts = [
    {"name": "小明", "phone": "13800000001"},
    {"name": "小红", "phone": "13800000002"},
]

# 存：列表/字典 → 文件
with open("contacts.json", "w", encoding="utf-8") as f:
    json.dump(contacts, f, ensure_ascii=False, indent=2)

# 取：文件 → 列表/字典
with open("contacts.json", "r", encoding="utf-8") as f:
    contacts = json.load(f)

print(contacts[0]["name"])    # 小明 —— 数据完整复活！
```

- `json.dump(数据, f)`：把数据写进文件（`ensure_ascii=False` 让中文正常显示，
  `indent=2` 让文件有缩进、好看）
- `json.load(f)`：从文件读回数据，类型原样恢复
- 记忆口诀：**dump 是倒出去（存），load 是装进来（读）**

JSON 是整个互联网交换数据的通用语言，网站、App、AI 接口都在用它，学一次终身受益。

---

## 本周练习

`ex01.py` ~ `ex05.py`。ex05 把通讯录升级成「关了也不丢数据」的版本，
直接为下周的项目铺路。做完看 [ANSWERS.md](ANSWERS.md)。

## 本周自检清单

- [ ] 我知道 "w" 和 "a" 模式的区别（哪个会清空文件？）
- [ ] 我能用 try/except 处理用户的乱输入
- [ ] 我知道 json.dump 和 json.load 哪个是存、哪个是读
- [ ] 我的 ex05 程序重启后还能看到上次的数据
