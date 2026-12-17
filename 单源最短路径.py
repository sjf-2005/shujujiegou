import math
from collections import deque

# ---------------- Dijkstra 单源最短路径 ----------------
class Dijkstra:
    def __init__(self, n):
        self.n = n
        # 邻接矩阵，inf代表不可达
        self.INF = math.inf
        self.graph = [[self.INF]*n for _ in range(n)]
        for i in range(n):
            self.graph[i][i] = 0

    def add_edge(self, u, v, w):
        # 有向边 u -> v，权重w
        self.graph[u][v] = w

    def dijkstra(self, start):
        dist = [self.INF] * self.n
        visited = [False] * self.n
        dist[start] = 0

        for _ in range(self.n):
            # 找当前距离最小、未访问的点
            min_val = self.INF
            u = -1
            for i in range(self.n):
                if not visited[i] and dist[i] < min_val:
                    min_val = dist[i]
                    u = i
            if u == -1:
                break
            visited[u] = True
            # 松弛更新
            for v in range(self.n):
                if not visited[v] and self.graph[u][v] != self.INF:
                    if dist[v] > dist[u] + self.graph[u][v]:
                        dist[v] = dist[u] + self.graph[u][v]
        return dist


# ---------------- Floyd 多源（可求单源） ----------------
class Floyd:
    def __init__(self, n):
        self.n = n
        self.INF = math.inf
        self.dist = [[self.INF]*n for _ in range(n)]
        for i in range(n):
            self.dist[i][i] = 0

    def add_edge(self, u, v, w):
        self.dist[u][v] = w

    def floyd(self):
        # k 是中间点
        for k in range(self.n):
            for i in range(self.n):
                for j in range(self.n):
                    if self.dist[i][k] + self.dist[k][j] < self.dist[i][j]:
                        self.dist[i][j] = self.dist[i][k] + self.dist[k][j]
        return self.dist


# 测试
if __name__ == "__main__":
    # 顶点 0,1,2,3
    n = 4
    d = Dijkstra(n)
    d.add_edge(0,1,2)
    d.add_edge(0,2,5)
    d.add_edge(1,2,1)
    d.add_edge(1,3,3)
    d.add_edge(2,3,1)
    print("Dijkstra，起点0到各点最短距离：")
    print(d.dijkstra(0))

    f = Floyd(n)
    f.add_edge(0,1,2)
    f.add_edge(0,2,5)
    f.add_edge(1,2,1)
    f.add_edge(1,3,3)
    f.add_edge(2,3,1)
    res = f.floyd()
    print("\nFloyd 全部点对最短路径矩阵：")
    for row in res:
        print(row)
    print("Floyd 起点0到各点：", res[0])
