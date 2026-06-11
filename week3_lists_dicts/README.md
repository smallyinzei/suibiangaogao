# 第 3 周：列表与字典

本周目标：学会管理「一堆数据」。
前两周变量一次只能存一个值，但真实程序要处理的是一群学生、一串商品、一本通讯录——
这就需要列表（list）和字典（dict），Python 里最常用的两种数据容器。

## 1. 列表（list）：有顺序的一排盒子

```python
fruits = ["苹果", "香蕉", "橙子"]
print(fruits)         # ['苹果', '香蕉', '橙子']
print(len(fruits))    # 3   len() 算个数
```

### 用序号取出元素（序号从 0 开始！）

```python
print(fruits[0])      # 苹果   ← 第一个是 0 号
print(fruits[1])      # 香蕉
print(fruits[2])      # 橙子
print(fruits[-1])     # 橙子   ← -1 表示最后一个，很好用
```

⚠️ 序号从 0 开始是几乎所有编程语言的约定。取 `fruits[3]` 会报错
`IndexError: list index out of range`（序号越界）——见到这个报错就知道是序号超了。

### 增删改

```python
fruits.append("西瓜")     # 在末尾添加
fruits.remove("香蕉")     # 删除指定元素
fruits[0] = "青苹果"      # 修改 0 号元素
print(fruits)             # ['青苹果', '橙子', '西瓜']
```

### 用 for 遍历列表

```python
for fruit in fruits:
    print(f"我爱吃{fruit}")
```

每轮循环，`fruit` 会依次变成列表里的每个元素。这是 for 循环最常见的用法。

### 检查元素是否存在

```python
if "西瓜" in fruits:
    print("有西瓜！")
```

### 切片：取出一段

```python
nums = [10, 20, 30, 40, 50]
print(nums[1:3])    # [20, 30]   从 1 号取到 3 号之前（不含 3 号）
print(nums[:2])     # [10, 20]   从头取到 2 号之前
print(nums[2:])     # [30, 40, 50]  从 2 号取到尾
```

### 常用工具

```python
nums = [3, 1, 4, 1, 5]
print(max(nums))    # 5    最大值
print(min(nums))    # 1    最小值
print(sum(nums))    # 14   求和
nums.sort()         # 排序（直接改变原列表）
print(nums)         # [1, 1, 3, 4, 5]
```

## 2. 字典（dict）：按名字查的盒子

列表按序号取数据，字典按**名字（键）**取数据，就像查真正的字典：

```python
student = {
    "name": "小明",
    "age": 18,
    "city": "上海",
}

print(student["name"])    # 小明   用键取值
student["age"] = 19       # 修改
student["hobby"] = "篮球"  # 添加新键值对（直接赋值就行）
```

术语：`"name"` 叫**键**（key），`"小明"` 叫**值**（value），一对叫**键值对**。

### 安全地取值

取不存在的键会报错 `KeyError`。不确定键在不在，用 `.get()`：

```python
print(student.get("phone"))          # None（表示「没有」，不报错）
print(student.get("phone", "未填写"))  # 未填写（取不到时的默认值）
```

### 遍历字典

```python
for key, value in student.items():
    print(f"{key}: {value}")
```

### 检查键是否存在

```python
if "name" in student:
    print("有 name 这个键")
```

## 3. 列表和字典可以互相嵌套

真实数据往往是「字典组成的列表」，比如一个班的学生：

```python
students = [
    {"name": "小明", "score": 92},
    {"name": "小红", "score": 85},
    {"name": "小刚", "score": 78},
]

for s in students:
    print(f"{s['name']} 考了 {s['score']} 分")
```

⚠️ 注意 f-string 外层用了双引号，里面的键就要用单引号 `s['name']`，避免引号打架。

## 4. 元组和集合（混个眼熟就行）

```python
point = (3, 5)            # 元组 tuple：和列表类似但不可修改，用小括号
tags = {"红", "蓝", "红"}  # 集合 set：自动去重、无顺序，用大括号
print(tags)               # {'红', '蓝'}
```

现阶段记住一句话：**需要存一堆数据先想列表，需要「按名字查」想字典**，
元组和集合以后用到再深入。

---

## 本周练习

`ex01.py` ~ `ex05.py`。本周的题更接近真实编程了，做完看 [ANSWERS.md](ANSWERS.md)。

## 本周自检清单

- [ ] 我知道列表序号从几开始，`[-1]` 是什么意思
- [ ] 我能用 for 遍历一个列表和一个字典
- [ ] 我知道 `IndexError` 和 `KeyError` 分别说明什么问题
- [ ] 我能看懂「字典组成的列表」这种嵌套结构
