"""
练习 5-4：JSON 存档与读档

任务：
1. 创建一个字典 game_save，模拟游戏存档：
   {"player": "勇者小明", "level": 12, "items": ["木剑", "皮甲", "回血药"]}
2. 用 json.dump 把它存到 save.json
   （记得 ensure_ascii=False 和 indent=2，存完打开 save.json 欣赏一下）
3. 用 json.load 把它读回来，存到变量 loaded 里
4. 用读回来的数据打印：

    勇者小明 当前 12 级，背包里有 3 件物品：木剑、皮甲、回血药

   提示：物品数量用 len()；
   把列表拼成「木剑、皮甲、回血药」可以用 "、".join(loaded["items"])——
   join 是字符串的方法，意思是「用我把列表里的元素串起来」，新工具，见一次记一次。

运行方法：python ex04.py
"""

# 在下面写你的代码：
