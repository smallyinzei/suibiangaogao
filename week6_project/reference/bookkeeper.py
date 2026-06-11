"""
记账本 - 完整参考实现（v4）

⚠️ 这是最后的救命稻草。卡住超过 20 分钟再来看，
   看懂之后合上它，回到自己的文件重写一遍。

运行方法：python bookkeeper.py
"""

import json
from datetime import date

FILENAME = "expenses.json"
CATEGORIES = ["餐饮", "交通", "购物", "其他"]


def load_expenses():
    """从文件读取账单列表；文件不存在时返回空列表。"""
    try:
        with open(FILENAME, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def save_expenses(expenses):
    """把账单列表保存到文件。"""
    with open(FILENAME, "w", encoding="utf-8") as f:
        json.dump(expenses, f, ensure_ascii=False, indent=2)


def ask_money():
    """反复询问直到用户输入合法的金额，返回 float。"""
    while True:
        try:
            money = float(input("花了多少钱？> "))
            if money <= 0:
                print("金额要大于 0 哦")
                continue
            return money
        except ValueError:
            print("请输入数字，比如 35.5")


def ask_category():
    """询问分类，输入不认识的分类就归入「其他」。"""
    hint = "/".join(CATEGORIES)
    category = input(f"分类（{hint}）：> ")
    if category not in CATEGORIES:
        print("没有这个分类，已归入「其他」")
        category = "其他"
    return category


def add_expense(expenses):
    """询问用户金额、用途、分类，添加一条记录。"""
    money = ask_money()
    thing = input("买了什么？> ")
    category = ask_category()

    expenses.append({
        "date": str(date.today()),
        "money": money,
        "thing": thing,
        "category": category,
    })
    print(f"✅ 已记录：{category} - {thing} {money} 元")


def show_expenses(expenses):
    """逐条打印所有记录。"""
    if len(expenses) == 0:
        print("还没有任何记录，先去记一笔吧")
        return

    for e in expenses:
        print(f"{e['date']}  {e['category']} - {e['thing']}  {e['money']} 元")


def show_stats(expenses):
    """打印总支出、笔数、分类统计。"""
    if len(expenses) == 0:
        print("还没有任何记录，统计不出东西哦")
        return

    total = 0
    by_category = {}
    for e in expenses:
        total += e["money"]
        category = e["category"]
        if category in by_category:
            by_category[category] += e["money"]
        else:
            by_category[category] = e["money"]

    print(f"总支出：{total:.2f} 元")
    print(f"共 {len(expenses)} 笔")
    print("--- 分类统计 ---")
    for category, money in by_category.items():
        print(f"{category}: {money:.2f} 元")


def main():
    expenses = load_expenses()

    while True:
        print("====== 我的记账本 ======")
        print("1. 记一笔支出")
        print("2. 查看所有支出")
        print("3. 查看统计")
        print("4. 退出")
        choice = input("请选择：> ")

        if choice == "1":
            add_expense(expenses)
            save_expenses(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_stats(expenses)
        elif choice == "4":
            print("再见，记得明天也记账哦！")
            break
        else:
            print("无效选项，请输入 1~4")


main()
