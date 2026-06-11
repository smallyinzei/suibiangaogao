"""
记账本项目 - 程序骨架

把下面的 TODO 一个一个填上。建议顺序：
1. 先填 add_expense 和 show_expenses，跑通 v1（数据暂存内存）
2. 再填 load_expenses 和 save_expenses，完成 v2（数据存文件）
3. 然后填 show_stats，完成 v3
4. 最后加异常处理和日期，完成 v4

每完成一个版本就运行测试 + git 提交！

运行方法：python starter.py
"""

import json

FILENAME = "expenses.json"


def load_expenses():
    """从文件读取账单列表；文件不存在时返回空列表。"""
    # TODO（v2）：参考第 5 周 ex05 的 load_contacts
    return []


def save_expenses(expenses):
    """把账单列表保存到文件。"""
    # TODO（v2）：参考第 5 周 ex05 的 save_contacts
    pass


def add_expense(expenses):
    """询问用户金额、用途、分类，添加一条记录。"""
    # TODO（v1）：
    # 1. input 询问金额（float）、用途、分类
    # 2. 组成字典 {"money": ..., "thing": ..., "category": ...}
    # 3. append 到 expenses
    # 4. 打印确认信息
    # TODO（v4）：金额输入非数字时用 try/except 处理，不要崩溃
    pass


def show_expenses(expenses):
    """逐条打印所有记录。"""
    # TODO（v1）：遍历打印，格式自己设计，比如：
    #   餐饮 - 午饭 35.5 元
    # TODO（v4）：列表为空时打印「还没有任何记录」
    pass


def show_stats(expenses):
    """打印总支出、笔数、分类统计。"""
    # TODO（v3）：
    # 1. 总支出：遍历累加每条的 money
    # 2. 分类统计：用字典，键是分类，值是该分类的金额累加
    pass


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
