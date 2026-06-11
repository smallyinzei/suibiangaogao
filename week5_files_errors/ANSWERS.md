# 第 5 周参考答案

## ex01 写日记

```python
mood = input("今天过得怎么样？> ")

with open("diary.txt", "a", encoding="utf-8") as f:
    f.write(mood + "\n")

print("已记录！")
```

**讲解**：用 `"a"` 而不是 `"w"`——如果用 `"w"`，每次运行都会把之前的日记清空。
这两个模式用混是新手丢数据的头号原因，写文件前先想一秒：要覆盖还是要追加？

## ex02 读日记 + 统计

```python
with open("diary.txt", "r", encoding="utf-8") as f:
    count = 0
    for line in f:
        count += 1
        print(f"{count}. {line.strip()}")

print(f"一共 {count} 条日记")
```

**讲解**：如果不写 `.strip()`，输出会隔一行空一行——
因为文件里每行末尾有 `\n`，print 自己又补一个换行，等于换了两次。
遇到「输出莫名多空行」就想到它。

## ex03 打不死的计算器

```python
while True:
    try:
        a = float(input("被除数：> "))
        b = float(input("除数：> "))
        result = a / b
        print(f"{a} ÷ {b} = {result}")
        break
    except ValueError:
        print("请输入数字，重新来")
    except ZeroDivisionError:
        print("除数不能为 0，重新来")
```

**讲解**：
- 一个 try 接多个 except，谁出错谁的分支处理，程序都不崩
- `break` 放在 try 块的最后——只有前面全部成功执行才会走到它；
  任何一步出错都会直接跳到 except，然后 while 再来一轮

## ex04 JSON 存档与读档

```python
import json

game_save = {
    "player": "勇者小明",
    "level": 12,
    "items": ["木剑", "皮甲", "回血药"],
}

with open("save.json", "w", encoding="utf-8") as f:
    json.dump(game_save, f, ensure_ascii=False, indent=2)

with open("save.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)

items_text = "、".join(loaded["items"])
print(f"{loaded['player']} 当前 {loaded['level']} 级，"
      f"背包里有 {len(loaded['items'])} 件物品：{items_text}")
```

**讲解**：注意读回来的 `loaded` 是一个完整的字典，里面的列表、数字类型全部原样恢复，
该怎么用就怎么用。这就是 JSON 的价值：**数据进文件、出文件，结构不变形**。

## ex05 不丢数据的通讯录

```python
import json

FILENAME = "contacts.json"

def load_contacts():
    """读取联系人列表；文件不存在时返回空列表。"""
    try:
        with open(FILENAME, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_contacts(contacts):
    """把联系人列表写入文件。"""
    with open(FILENAME, "w", encoding="utf-8") as f:
        json.dump(contacts, f, ensure_ascii=False, indent=2)

contacts = load_contacts()

while True:
    print("=== 通讯录 ===")
    print("1. 查看所有联系人")
    print("2. 添加联系人")
    print("3. 退出")
    choice = input("请选择：> ")

    if choice == "1":
        if len(contacts) == 0:
            print("（通讯录是空的）")
        for c in contacts:
            print(f"{c['name']}: {c['phone']}")
    elif choice == "2":
        name = input("姓名：> ")
        phone = input("电话：> ")
        contacts.append({"name": name, "phone": phone})
        save_contacts(contacts)
        print("添加成功")
    elif choice == "3":
        print("再见！")
        break
    else:
        print("无效选项")
```

**讲解**：
- `FILENAME` 用大写字母命名，是「常量」的惯例写法——提醒读代码的人这个值不会变
- 对比第 3 周的版本，只多了三件事：启动时 `load_contacts()`、
  添加后 `save_contacts()`、以及这两个函数本身。**功能升级 = 在原有骨架上加积木**，
  这就是为什么代码结构清晰很重要
- 顺手加了一个小体验优化：通讯录为空时给个提示，而不是什么都不显示

---

第 5 周完成！所有基础知识都齐了。git 提交后，
去 [第 6 周：综合项目](../week6_project/) 完成你的毕业作品 →
