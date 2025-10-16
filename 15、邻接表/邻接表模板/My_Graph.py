#弧头结点类-VertexNode
class VertexNode:
    def __init__(self, vertex):
        self.vertex = vertex
        self.edges = []


#边结点类-EdgeNode
class EdgeNode:
    def __init__(self, vertex, weight):
        self.vertex = vertex
        self.weight = weight


#图类-Graph
class Graph:
    pass

    #初始化-__init__
    def __init__(self, n = 10):
        self.n = n
        self.nodes = [VertexNode(i) for i in range(self.n)]

    #加边-addEdge
    def addEdge(self, u, v, w):
        self.nodes[u].edges.append(EdgeNode(v, w))

    #打印-print
    def printGraph(self):
        for i in range(self.n):
            print('vertex', self.nodes[i].vertex, end = ': ')
            for edge in self.nodes[i].edges:
                print(edge.vertex, '(', edge.weight, ')', sep = '', end = ' ')
            print('')

if __name__ == '__main__':
    def Test():
        graph = Graph(5)

        graph.addEdge(0, 0, 1)
        graph.addEdge(0, 2, 3)
        graph.addEdge(0, 3, 2)
        graph.addEdge(1, 0, 2)
        graph.addEdge(1, 2, 1)
        graph.addEdge(2, 3, 2)
        graph.addEdge(3, 1, 1)
        graph.addEdge(3, 4, 3)
        graph.addEdge(4, 0, 1)

        graph.printGraph()

Test()