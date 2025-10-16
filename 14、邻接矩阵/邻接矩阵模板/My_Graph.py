class Graph:
    pass

    #初始化-init
    def __init__(self, n = 10, inf = 0):
        self.n = n
        self.edges = []
        for i in range(self.n):
            temp = []
            for j in range(self.n):
                temp.append(inf)
            self.edges.append(temp)


    #加边-addEdge
    def addEdge(self, u, v, weight):
        #在节点u和v之间插入一条权重为weight的边
        self.edges[u][v] = weight

    #打印-print
    def printGraph(self):
        for i in range(self.n):
            for j in range(self.n):
                print(self.edges[i][j], end = ' ')
            print('')

if __name__ == '__main__':

    def Test():
        graph = Graph(5)

        graph.addEdge(0, 1, 2)
        graph.addEdge(0, 2, 1)
        graph.addEdge(0, 4, 3)
        graph.addEdge(1, 2, 1)
        graph.addEdge(1, 3, 2)
        graph.addEdge(2, 0, 1)
        graph.addEdge(3, 1, 1)
        graph.addEdge(4, 2, 2)

        graph.printGraph()

    Test()