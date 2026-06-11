# 第 2 周：条件判断与循环

本周目标：让程序学会「做选择」和「重复干活」。
这是编程最核心的两个概念——学完本周，你写的就是真正有逻辑的程序了。

## 1. if：让程序做选择

```python
age = int(input("你几岁？> "))

if age >= 18:
    print("你是成年人")
else:
    print("你还未成年")
```

要点：
- `if 条件:` 末尾的冒号不能少
- 条件成立时执行的代码要**缩进 4 个空格**（编辑器里按一下 Tab）
- **缩进就是 Python 的语法**，它决定哪些代码属于 if——这是新手报错重灾区

多个分支用 `elif`（else if 的缩写）：

```python
score = int(input("你考了多少分？> "))

if score >= 90:
    print("优秀！")
elif score >= 60:
    print("及格")
else:
    print("要加油了")
```

程序从上往下检查，**遇到第一个成立的条件就执行并结束**，后面的不再看。

## 2. 比较运算符

| 写法 | 意思 | 注意 |
|------|------|------|
| `==` | 等于 | **两个等号**！一个 `=` 是赋值 |
| `!=` | 不等于 | |
| `>` `<` | 大于 / 小于 | |
| `>=` `<=` | 大于等于 / 小于等于 | |

组合多个条件：

```python
if age >= 18 and age < 60:    # and：两个都成立才成立
    print("成年且未退休")

if day == "周六" or day == "周日":   # or：任意一个成立就成立
    print("周末！")

if not is_raining:            # not：取反
    print("没下雨，出门玩")
```

## 3. for 循环：重复固定次数

```python
for i in range(5):
    print(f"这是第 {i} 次")
```

输出：

```
这是第 0 次
这是第 1 次
这是第 2 次
这是第 3 次
这是第 4 次
```

要点：
- `range(5)` 产生 0、1、2、3、4 —— **从 0 开始，不包含 5**，一共 5 个数
- `range(1, 6)` 产生 1、2、3、4、5 —— 指定起点和终点（同样不含终点）
- 缩进的代码就是被重复执行的部分，术语叫**循环体**

经典应用——累加：

```python
total = 0
for i in range(1, 101):
    total = total + i
print(f"1 加到 100 等于 {total}")   # 5050
```

## 4. while 循环：重复到条件不成立为止

for 用于「知道循环几次」，while 用于「不知道几次，满足条件就一直来」：

```python
password = ""
while password != "1234":
    password = input("请输入密码：> ")
print("密码正确，欢迎！")
```

⚠️ 小心**死循环**：如果条件永远成立，程序就停不下来了。
真遇到了别慌，在终端按 `Ctrl + C` 强制停止。

## 5. break 和 continue

```python
# break：立刻跳出整个循环
for i in range(10):
    if i == 3:
        break
    print(i)        # 只打印 0 1 2

# continue：跳过本次，直接进入下一轮
for i in range(5):
    if i == 2:
        continue
    print(i)        # 打印 0 1 3 4（跳过了 2）
```

## 6. 随机数（本周游戏练习要用）

```python
import random                    # 引入随机数工具包，写在文件最上面

secret = random.randint(1, 100)  # 产生 1~100 之间的随机整数（含 1 和 100）
print(secret)
```

`import` 的意思是「借用别人写好的工具包」，以后会经常见到。

---

## 本周练习

`ex01.py` ~ `ex05.py`，难度递增，ex04 是经典的猜数字游戏。
做完看 [ANSWERS.md](ANSWERS.md)。

## 本周自检清单

- [ ] 我知道 `=` 和 `==` 的区别
- [ ] 我能解释 `range(5)` 产生哪几个数
- [ ] 我知道什么时候用 for、什么时候用 while
- [ ] 我的猜数字游戏能玩，而且能猜中
