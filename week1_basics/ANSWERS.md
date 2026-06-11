# 第 1 周参考答案

⚠️ 先自己做！卡住超过 20 分钟再看。
你的代码和参考答案不一样没关系——能正确运行、自己能看懂，就是好代码。

## ex01 自我介绍

```python
print("大家好，我叫小明")
print("我今年 18 岁")
print("我的目标是 6 周学会 Python 基础")
```

**讲解**：没什么花样，就是熟悉「写代码 → 运行 → 看结果」这个循环。
如果你运行成功了，说明环境没问题，这很重要。

## ex02 变量练习

```python
movie = "流浪地球"
times = 3

print(f"我最喜欢的电影是《{movie}》，我看过 {times} 遍")
print(f"再看一遍就是第 {times + 1} 遍了")
```

**讲解**：第二句的重点是 `{times + 1}`——f-string 的 `{}` 里可以直接写运算，
不需要先创建一个新变量。当然你写 `next_time = times + 1` 再打印也完全正确。

## ex03 和程序聊天

```python
name = input("你叫什么名字？> ")
city = input("你来自哪个城市？> ")
print(f"你好，来自{city}的{name}！很高兴认识你")
```

**讲解**：`input()` 括号里的文字是提示语，会显示给用户看。
注意第三行 `{city}` 和 `{name}` 的顺序——变量叫什么名字不重要，放对位置才重要。

## ex04 年龄计算器

```python
year = input("你哪年出生的？> ")
year = int(year)

age = 2026 - year
print(f"你今年 {age} 岁")
print(f"你会在 {year + 100} 年满 100 岁")
```

**讲解**：如果不写 `int(year)` 直接算 `2026 - year`，会报错：

```
TypeError: unsupported operand type(s) for -: 'int' and 'str'
```

翻译过来就是「整数没法减字符串」。以后看到 `TypeError`，多半是数据类型用混了。
前两行也可以合并成一行：`year = int(input("你哪年出生的？> "))`，从里往外执行。

## ex05 AA 制算账

```python
total = float(input("一共消费了多少元？> "))
people = int(input("一共几个人？> "))

money = total / people
print(f"每人应付 {money} 元")

# 加分挑战：保留两位小数
print(f"每人应付 {money:.2f} 元")
```

**讲解**：
- 金额用 `float()` 因为可能有小数，人数用 `int()` 因为人是整数
- `{money:.2f}` 的意思是「按小数点后 2 位的格式显示」，这是 f-string 的格式化语法，
  记住这一个用法就够了，其他的用到再查

---

5 道全做完了？把代码用 git 提交一下（见 [extras/git_basics.md](../extras/git_basics.md)），
然后进入 [第 2 周：条件与循环](../week2_control_flow/) →
