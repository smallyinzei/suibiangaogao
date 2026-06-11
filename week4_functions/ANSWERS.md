# 第 4 周参考答案

## ex01 第一个函数

```python
def print_menu():
    print("=== 今日菜单 ===")
    print("红烧肉  38 元")
    print("番茄蛋汤  12 元")

print_menu()
print_menu()
```

## ex02 摄氏度转华氏度

```python
def c_to_f(celsius):
    return celsius * 1.8 + 32

print(c_to_f(0))      # 32.0
print(c_to_f(100))    # 212.0
print(c_to_f(37))     # 98.6
```

**讲解（思考题）**：如果函数里用 `print` 而不是 `return`，
外面的 `print(c_to_f(0))` 会输出两行——先是函数内部打印的 `32.0`，
然后是 `None`（因为函数没交回任何东西）。
看到程序输出莫名其妙的 `None`，八成就是把 return 写成了 print。

## ex03 判断质数

```python
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False     # 找到一个因数，立刻断定不是质数
    return True              # 整个循环都没找到因数，是质数

print(is_prime(2))     # True
print(is_prime(9))     # False
print(is_prime(13))    # True
print(is_prime(1))     # False

# 加分挑战
for num in range(2, 101):
    if is_prime(num):
        print(num, end=" ")
print()
```

**讲解**：注意 `return True` 的缩进位置——它在 for 循环**外面**。
意思是「循环全部跑完都没提前 return False，才能下结论是质数」。
如果把它缩进到循环里面，函数检查完 i=2 就会过早下结论，9 也会被判成质数（9 % 2 != 0）。
**return 一执行函数就结束**，利用这一点可以写出很利落的判断逻辑。

## ex04 BMI 健康助手

```python
def calc_bmi(weight, height):
    return weight / height ** 2

def bmi_level(bmi):
    if bmi < 18.5:
        return "偏瘦"
    elif bmi < 24:
        return "正常"
    else:
        return "偏胖"

weight = float(input("你的体重（kg）：> "))
height = float(input("你的身高（米）：> "))

bmi = calc_bmi(weight, height)
level = bmi_level(bmi)
print(f"你的 BMI 是 {bmi:.1f}，属于{level}范围")
```

**讲解**：`bmi_level` 里第二个分支只写 `bmi < 24` 就够了
（能走到这里说明 ≥ 18.5 已经成立）——和第 2 周门票题是同一个道理。

## ex05 重构烂代码

```python
def final_price(price, discount):
    """打折后若超过 50 元再减 5 元，返回最终价格。"""
    final = price * discount
    if final > 50:
        final = final - 5
    return final

print(f"商品一最终价格：{final_price(99, 0.8):.2f} 元")
print(f"商品二最终价格：{final_price(45, 0.9):.2f} 元")
print(f"商品三最终价格：{final_price(120, 0.75):.2f} 元")
```

**讲解**：
- 16 行重复代码变成 1 个函数 + 3 行调用。三段代码里**变化的东西**
  （价格、折扣）成为了参数，**不变的东西**（计算规则）进了函数体
- 体会一下最大的好处：哪天规则改成「超过 100 才减 5」，只需要改**一个地方**
- 「同样的代码不要出现两次」是编程界的著名原则，叫 **DRY**
  （Don't Repeat Yourself，别重复你自己）

---

第 4 周完成！你已经掌握了编程的四大件：变量、分支、循环、函数。
git 提交后进入 [第 5 周：文件与异常](../week5_files_errors/) →
