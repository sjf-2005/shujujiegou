# 1. 邻接矩阵 - 无向图
class UndirectedGraphMatrix:
    def __init__(self, vertex_num):
        self.n = vertex_num
        # 初始化全0矩阵
        self.graph = [[0] * self.n for _ in range(self.n)]

    def add_edge(self, u, v):
        # 无向：u-v 和 v-u 都赋值
        self.graph[u][v] = 1
        self.graph[v][u] = 1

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
        # 有向：只 u -> v
        self.graph[u][v] = 1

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

    def print_graph(self):
        print("无向图 邻接表：")
        for i, adj in enumerate(self.graph):
            print(f"{i}: {adj}")


# 4. 邻接表 - 有向图
class DirectedGraphList:
    def __init__(self, vertex_num):
        self.n = vertex_num
        self.graph = [[] for _ in range(self.n)]

    def add_edge(self, u, v):
        self.graph[u].append(v)

    def print_graph(self):
        print("有向图 邻接表：")
        for i, adj in enumerate(self.graph):
            print(f"{i}: {adj}")


# ========== 测试调用 ==========
if __name__ == "__main__":
    # 测试：顶点编号 0,1,2,3
    size = 4

    print("==== 测试1：邻接矩阵 无向图 ====")
    g1 = UndirectedGraphMatrix(size)
    g1.add_edge(0, 1)
    g1.add_edge(0, 2)
    g1.add_edge(1, 3)
    g1.print_graph()

    print("\n==== 测试2：邻接矩阵 有向图 ====")
    g2 = DirectedGraphMatrix(size)
    g2.add_edge(0, 1)
    g2.add_edge(1, 2)
    g2.add_edge(2, 3)
    g2.print_graph()

    print("\n==== 测试3：邻接表 无向图 ====")
    g3 = UndirectedGraphList(size)
    g3.add_edge(0, 1)
    g3.add_edge(1, 2)
    g3.add_edge(2, 3)
    g3.print_graph()

    print("\n==== 测试4：邻接表 有向图 ====")
    g4 = DirectedGraphList(size)
    g4.add_edge(0, 2)
    g4.add_edge(2, 1)
    g4.add_edge(1, 3)
    g4.print_graph()
