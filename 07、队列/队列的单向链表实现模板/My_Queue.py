#定义节点
class Node:
    
    def __init__(self, x):
        self.val = x
        self.next = None

class Queue:
    
    #初始化-__init__
    def __init__(self):
        self.head = None
        self.tail = None
        self.len = 0

    #入队-push
    def push(self, val):
        newNode = Node(val)
        if self.empty():
            self.head = newNode
            self.tail = newNode
        else:
            self.tail.next = newNode
            self.tail = self.tail.next
        self.len += 1

    #出队-pop
    def pop(self):
        if self.empty():
            return 'Queue is empty'
        val = self.head.val
        self.head = self.head.next
        if not self.head:
            self.tail = None
        self.len -= 1
        return val

    #查询队首元素-front
    def front(self):
        if self.empty():
            return 'Queue is empty'
        return self.head.val

    #获取队列长度-size
    def size(self):
        return self.len

    #判断队列是否为空-empty
    def empty(self):
        return self.len == 0