"""
练习 4-5：重构烂代码（本周最有意思的一题）

下面是一段能正常运行、但写得很烂的代码——同样的逻辑复制粘贴了三遍。
你的任务：定义一个函数，把重复逻辑装进去，让主程序变成简洁的三次调用。
要求重构后运行结果和原来完全一样。

重构 = 不改变程序的功能，只改善代码的结构。这是程序员的日常工作之一。

提示：先观察三段代码哪些部分完全一样、哪些部分在变化——
变化的部分就是参数（这题有两个会变的东西）。

运行方法：python ex05.py
"""

# ====== 烂代码开始（重构它！） ======

price1 = 99
discount1 = 0.8
final1 = price1 * discount1
if final1 > 50:
    final1 = final1 - 5
print(f"商品一最终价格：{final1:.2f} 元")

price2 = 45
discount2 = 0.9
final2 = price2 * discount2
if final2 > 50:
    final2 = final2 - 5
print(f"商品二最终价格：{final2:.2f} 元")

price3 = 120
discount3 = 0.75
final3 = price3 * discount3
if final3 > 50:
    final3 = final3 - 5
print(f"商品三最终价格：{final3:.2f} 元")

# ====== 在下面写你的重构版本 ======
