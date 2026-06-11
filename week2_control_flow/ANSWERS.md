# 第 2 周参考答案

## ex01 门票计算器

```python
age = int(input("你几岁？> "))

if age < 6:
    print("你免票，请直接入园")
elif age <= 17:
    print("你的门票是 30 元")
elif age <= 59:
    print("你的门票是 60 元")
else:
    print("你免票，请直接入园")
```

**讲解**：注意 `elif age <= 17` 不需要写成 `age >= 6 and age <= 17`——
因为程序能走到这一行，说明上面的 `age < 6` 已经不成立了，年龄必然 ≥ 6。
利用「前面的条件已经排除过了」可以让代码更简洁。

## ex02 奇偶判断

```python
n = int(input("给我一个整数：> "))

if n % 2 == 0:
    print(f"{n} 是偶数")
else:
    print(f"{n} 是奇数")
```

**讲解**：`n % 2` 这个「除以 2 看余数」的技巧非常常用，
以后判断「每隔一个」「轮流」之类的逻辑都靠它。

## ex03 九九乘法表

任务一（一列）：

```python
for i in range(1, 10):
    print(f"{i} x 9 = {i * 9}")
```

任务二（完整表格）：

```python
for row in range(1, 10):          # 外层：第 1 行到第 9 行
    for col in range(1, row + 1): # 内层：每行打印到「列号 = 行号」为止
        print(f"{col}x{row}={col * row}", end="\t")
    print()                       # 一行结束，换行
```

**讲解**：两个新知识点（看不懂没关系，属于超纲内容，混个眼熟）：
- `print(..., end="\t")`：默认 print 完会换行，`end="\t"` 改成打一个制表符（对齐用）不换行
- 内层 `range(1, row + 1)` 让第 1 行只打 1 个、第 2 行打 2 个……形成经典的三角形

## ex04 猜数字游戏

```python
import random

secret = random.randint(1, 100)
count = 0

print("我想了一个 1~100 的数，你猜是几？")

while True:
    guess = int(input("> "))
    count = count + 1

    if guess > secret:
        print("大了！")
    elif guess < secret:
        print("小了！")
    else:
        print(f"猜对了！你一共猜了 {count} 次 🎉")
        break
```

**讲解**：
- `while True:` 表示「无限循环」，配合猜中时的 `break` 跳出，是非常常见的写法
- `count = count + 1` 也可以简写成 `count += 1`，意思一样
- 思考题：用「每次猜中间值」的策略，1~100 最多几次必中？（答案：7 次。
  这个策略叫**二分查找**，是计算机科学里最重要的算法之一，你刚刚已经亲手用过了）

## ex05 FizzBuzz

```python
for n in range(1, 31):
    if n % 3 == 0 and n % 5 == 0:
        print("FizzBuzz")
    elif n % 3 == 0:
        print("Fizz")
    elif n % 5 == 0:
        print("Buzz")
    else:
        print(n)
```

**讲解**：关键就是**「同时整除」必须放在最前面检查**。
如果先检查 `n % 3 == 0`，那么 15 会在第一个分支就被打成 Fizz，
永远轮不到 FizzBuzz——还记得吗，if/elif 遇到第一个成立的就不再往下看了。
这道题考察的就是你对分支执行顺序的理解。

---

第 2 周完成！记得 git 提交，然后进入 [第 3 周：列表与字典](../week3_lists_dicts/) →
