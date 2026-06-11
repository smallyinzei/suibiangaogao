"""
练习 4-3：判断质数

质数：只能被 1 和自己整除的、大于 1 的整数。如 2、3、5、7、11……

任务：
1. 定义函数 is_prime(n)，如果 n 是质数返回 True，否则返回 False
   思路：
   - n 小于 2 → 直接返回 False
   - 用 for 循环检查 2 到 n-1 之间有没有能整除 n 的数（提示：range(2, n)）
   - 有 → 返回 False；循环结束都没有 → 返回 True
2. 用下面的代码测试（直接抄到你的代码后面）：

    print(is_prime(2))     # True
    print(is_prime(9))     # False（9 = 3 x 3）
    print(is_prime(13))    # True
    print(is_prime(1))     # False

3. 加分挑战：用 is_prime() 打印 100 以内的所有质数（一行一个或一行打完都行）

运行方法：python ex03.py
"""

# 在下面写你的代码：
