# 1. 邻接矩阵 - 无向图
class UndirectedGraphMatrix:
    def __init__(self, vertex_num):
        self.n = vertex_num
        self.graph = [[0] * self.n for _ in range(self.n)]

    def add_edge(self, u, v):
        self.graph[u][v] = 1
        self.graph[v][u] = 1

    def dfs(self, start):
        visited = [False] * self.n
        res = []
        def dfs_func(u):
            visited[u] = True
            res.append(u)
            for v in range(self.n):
                if self.graph[u][v] == 1 and not visited[v]:
                    dfs_func(v)
        dfs_func(start)
        return res

    def bfs(self, start):
        from collections import deque
        visited = [False] * self.n
        q = deque()
        q.append(start)
        visited[start] = True
        res = []
        while q:
            u = q.popleft()
            res.append(u)
            for v in range(self.n):
                if self.graph[u][v] == 1 and not visited[v]:
                    visited[v] = True
                    q.append(v)
        return res

    def print_graph(self):
        print("无向图 邻接矩阵：")
        for row in self.graph:
            print(row)


# 2. 邻接矩阵 - 有向图
class DirectedGraphMatrix:
    def __init__(self, vertex_num):
        self.n = vertex_num
        self.graph = [[0] * self.n for _ in range(self.n)]

    def add_edge(self, u, v):
        self.graph[u][v] = 1

    def dfs(self, start):
        visited = [False] * self.n
        res = []
        def dfs_func(u):
            visited[u] = True
            res.append(u)
            for v in range(self.n):
                if self.graph[u][v] == 1 and not visited[v]:
                    dfs_func(v)
        dfs_func(start)
        return res

    def bfs(self, start):
        from collections import deque
        visited = [False] * self.n
        q = deque()
        q.append(start)
        visited[start] = True
        res = []
        while q:
            u = q.popleft()
            res.append(u)
            for v in range(self.n):
                if self.graph[u][v] == 1 and not visited[v]:
                    visited[v] = True
                    q.append(v)
        return res

    def print_graph(self):
        print("有向图 邻接矩阵：")
        for row in self.graph:
            print(row)


# 3. 邻接表 - 无向图
class UndirectedGraphList:
    def __init__(self, vertex_num):
        self.n = vertex_num
        self.graph = [[] for _ in range(self.n)]

    def add_edge(self, u, v):
        self.graph[u].append(v)
        self.graph[v].append(u)

    def dfs(self, start):
        visited = [False] * self.n
        res = []
        def dfs_func(u):
            visited[u] = True
            res.append(u)
            for v in self.graph[u]:
                if not visited[v]:
                    dfs_func(v)
        dfs_func(start)
        return res

    def bfs(self, start):
        from collections import deque
        visited = [False] * self.n
        q = deque([start])
        visited[start] = True
        res = []
        while q:
            u = q.popleft()
            res.append(u)
            for v in self.graph[u]:
                if not visited[v]:
                    visited[v] = True
                    q.append(v)
        return res

    def print_graph(self):
        print("无向图 邻接表：")
        for i, adj in enumerate(self.graph):
            print(f"{i}: {adj}")


# 4. 邻接表 - 有向图（可以用来测试你课件那道题）
class DirectedGraphList:
    def __init__(self, vertex_num):
        self.n = vertex_num
        self.graph = [[] for _ in range(self.n)]

    def add_edge(self, u, v):
        self.graph[u].append(v)

    def dfs(self, start):
        visited = [False] * self.n
        res = []
        def dfs_func(u):
            visited[u] = True
            res.append(u)
            for v in self.graph[u]:
                if not visited[v]:
                    dfs_func(v)
        dfs_func(start)
        return res

    def bfs(self, start):
        from collections import deque
        visited = [False] * self.n
        q = deque([start])
        visited[start] = True
        res = []
        while q:
            u = q.popleft()
            res.append(u)
            for v in self.graph[u]:
                if not visited[v]:
                    visited[v] = True
                    q.append(v)
        return res

    def print_graph(self):
        print("有向图 邻接表：")
        for i, adj in enumerate(self.graph):
            print(f"{i}: {adj}")


# ========== 测试调用 ==========
if __name__ == "__main__":
    size = 6
    # 测试你课件那道有向邻接表题，顶点改成 0~5 对应原图 1~6
    g_di_list = DirectedGraphList(size)
    # 原：1→无；2→4,1；3→6,2；4→6,5,3；5→1；6→5,2,1
    # 映射：原图编号 -1
    g_di_list.add_edge(1,3)
    g_di_list.add_edge(1,0)
    g_di_list.add_edge(2,5)
    g_di_list.add_edge(2,1)
    g_di_list.add_edge(3,5)
    g_di_list.add_edge(3,4)
    g_di_list.add_edge(3,2)
    g_di_list.add_edge(4,0)
    g_di_list.add_edge(5,4)
    g_di_list.add_edge(5,1)
    g_di_list.add_edge(5,0)

    print("==== 课件例题（起点是原图3，对应下标2） ====")
    print("DFS：", [x+1 for x in g_di_list.dfs(2)])
    print("BFS：", [x+1 for x in g_di_list.bfs(2)])
