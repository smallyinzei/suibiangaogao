# 第 3 周参考答案

## ex01 购物清单

```python
shopping = ["牛奶", "鸡蛋", "面包"]
print(shopping)

shopping.append("咖啡")
print(shopping)

shopping.remove("鸡蛋")
print(shopping)

print(f"一共要买 {len(shopping)} 样东西")

for item in shopping:
    print(f"- {item}")
```

## ex02 考试成绩统计

```python
scores = [78, 92, 65, 88, 54, 90, 73, 85, 61, 95]

print(f"最高分：{max(scores)}")
print(f"最低分：{min(scores)}")

average = sum(scores) / len(scores)
print(f"平均分：{average:.1f}")

passed = 0
for s in scores:
    if s >= 60:
        passed += 1
print(f"及格人数：{passed} 人")

# 挑战：手写找最大值
highest = scores[0]          # 先假设第一个最大
for s in scores:
    if s > highest:          # 遇到更大的就替换
        highest = s
print(f"手写找到的最高分：{highest}")
```

**讲解**：「计数变量 + 循环 + if」（统计及格人数）和「打擂台找最大值」
都是最基础的算法套路，以后会反复出现，值得把思路记牢。

## ex03 我的个人档案

```python
me = {
    "name": "小明",
    "age": 18,
    "city": "上海",
    "hobby": "打游戏",
}

for key, value in me.items():
    print(f"{key}: {value}")

print(me.get("salary", "保密"))

me["dream"] = "做出自己的游戏"
print(me)
```

## ex04 投票计票器

```python
votes = ["小明", "小红", "小明", "小刚", "小红", "小明", "小红", "小明"]

count = {}
for name in votes:
    if name in count:
        count[name] += 1
    else:
        count[name] = 1

for name, num in count.items():
    print(f"{name}: {num} 票")
```

**讲解**：这就是「用字典计数」的标准写法。逐步在脑子里走一遍：
- 第 1 票「小明」：不在字典里 → `{"小明": 1}`
- 第 2 票「小红」：不在 → `{"小明": 1, "小红": 1}`
- 第 3 票「小明」：在！加 1 → `{"小明": 2, "小红": 1}`
- ……

能在脑中「单步执行」代码，是编程能力质变的标志。

## ex05 通讯录小程序

```python
contacts = [
    {"name": "小明", "phone": "13800000001"},
    {"name": "小红", "phone": "13800000002"},
]

while True:
    print("=== 通讯录 ===")
    print("1. 查看所有联系人")
    print("2. 添加联系人")
    print("3. 退出")
    choice = input("请选择：> ")

    if choice == "1":
        for c in contacts:
            print(f"{c['name']}: {c['phone']}")
    elif choice == "2":
        name = input("姓名：> ")
        phone = input("电话：> ")
        contacts.append({"name": name, "phone": phone})
        print("添加成功")
    elif choice == "3":
        print("再见！")
        break
    else:
        print("无效选项")
```

**讲解**：
- 注意 `choice == "1"` 比较的是**字符串**——因为 input() 返回字符串，这里没必要转 int
- 「while True + 菜单 + if/elif 分支」是所有命令行小程序的骨架，
  第 6 周的记账本项目就是这个结构的加强版
- 思考题：现在退出程序后数据就丢了，怎么让程序「记住」联系人？这正是第 5 周要学的文件读写

---

第 3 周完成！git 提交后进入 [第 4 周：函数](../week4_functions/) →
