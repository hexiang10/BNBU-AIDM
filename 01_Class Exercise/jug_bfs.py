'''
一共三个油桶，
一个可以装10斤油，
一个可以装7斤，
另一个可以装3斤。
问：现在有10斤油，要求用这三个桶分出两个5斤来，如何分？
'''

# 实现代码
from collections import deque
CAP = (10, 7, 3)          # 三个桶的容量
START = (10, 0, 0)        # 初始状态：10 斤油全在 10 斤桶

def bfs():
    goal = lambda s: s[0] == 5 and s[1] == 5   # 目标：(5, 5, 0)
    parent = {START: None}                # 记录父节点兼做访问标记
    q = deque([START])
    while q:
        s = q.popleft()
        if goal(s):
            path = []
            while s is not None:           # 回溯得到路径
                path.append(s)
                s = parent[s]
            return path[::-1]
        for i in range(3):                 # 枚举所有倒油动作：从桶 i 到桶 j
            for j in range(3):
                if i == j or s[i] == 0:
                    continue
                t = list(s)
                amount = min(s[i], CAP[j] - s[j])   # 实际能倒出的油量
                t[i] -= amount
                t[j] += amount
                t = tuple(t)
                if t not in parent:
                    parent[t] = s
                    q.append(t)
    return None

path = bfs()
print("共", len(path) - 1, "步：")
for k, s in enumerate(path):
    print(f"第{k}步: 10斤桶={s[0]}, 7斤桶={s[1]}, 3斤桶={s[2]}")