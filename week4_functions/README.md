# 第 4 周：函数

本周目标：学会把代码打包成可复用的「积木」。
函数是从「会写代码」到「会组织代码」的分水岭——程序一变大，没有函数寸步难行。

## 1. 为什么需要函数

假如程序里 5 个地方都要计算打折价，没有函数你就要把同样的代码抄 5 遍；
哪天折扣规则变了，要改 5 个地方，漏改一个就是 bug。

函数的思想：**把一段代码打包起名，要用的时候喊名字。**

## 2. 定义和调用

```python
def say_hello():          # def 定义函数，函数名规则和变量一样
    print("你好！")
    print("欢迎来学 Python")

say_hello()               # 调用：函数名 + 括号
say_hello()               # 想用几次用几次
```

要点：
- `def` 那行末尾有冒号，函数体要缩进（和 if、for 一样的规矩）
- **只定义不调用，函数体一行都不会执行**——新手常见困惑「我代码怎么没反应」，多半是忘了调用

## 3. 参数：给函数喂数据

```python
def say_hello(name):              # name 是参数，相当于函数内部的变量
    print(f"你好，{name}！")

say_hello("小明")                  # 你好，小明！
say_hello("小红")                  # 你好，小红！
```

多个参数用逗号隔开：

```python
def introduce(name, age):
    print(f"我叫{name}，今年{age}岁")

introduce("小明", 18)              # 按位置对号入座
introduce(age=18, name="小明")     # 也可以指名道姓，顺序就无所谓了
```

## 4. return：让函数交回结果

`print` 只是把结果**显示**在屏幕上；`return` 是把结果**交还**给调用者，可以存进变量继续用：

```python
def add(a, b):
    return a + b

result = add(3, 5)        # result 接住了返回值 8
print(result)             # 8
print(add(10, 20) * 2)    # 60   返回值可以直接参与运算
```

⚠️ **print 和 return 的区别是本周最重要的概念**：
- `print`：给人看的，函数交不出任何东西（默认交回 `None`）
- `return`：交给程序后续使用的，执行到 return 函数立刻结束

```python
def add_wrong(a, b):
    print(a + b)          # 只是显示了一下

x = add_wrong(3, 5)       # 屏幕上打出 8，但是……
print(x)                  # None ← 函数没有 return，什么都没交回来
```

## 5. 默认参数

```python
def greet(name, greeting="你好"):
    print(f"{greeting}，{name}！")

greet("小明")               # 你好，小明！   不传就用默认值
greet("小明", "早上好")      # 早上好，小明！  传了就用传的
```

## 6. 变量的作用域（先有个概念）

函数内部创建的变量是「局部变量」，外面看不到：

```python
def test():
    x = 10        # x 只活在函数内部

test()
print(x)          # 报错！NameError: name 'x' is not defined
```

记住原则：**函数要什么数据，从参数拿；要交出什么结果，用 return 给。**
不要依赖函数内外「共享」变量，这是无数 bug 的来源。

## 7. 给函数写说明（docstring）

```python
def bmi(weight, height):
    """计算 BMI 指数。weight 单位 kg，height 单位米。"""
    return weight / height ** 2
```

函数体第一行的三引号字符串是函数的说明书，你已经在每道练习题开头见过它了。

---

## 本周练习

`ex01.py` ~ `ex05.py`。ex05 是重构练习——把烂代码改造成好代码，特别有意思。
做完看 [ANSWERS.md](ANSWERS.md)。

## 本周自检清单

- [ ] 我能说清 print 和 return 的区别
- [ ] 我知道为什么「定义了函数却没反应」
- [ ] 我能写一个带参数、带返回值的函数并调用它
- [ ] 我理解为什么重复代码应该提取成函数
