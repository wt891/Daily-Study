class Queue:
    
    #初始化-__init__
    def __init__(self):
        self.head = 0
        self.tail = 0
        self.data = []

    #入队-push
    def push(self, val):
        self.data.append(val)
        self.tail += 1

    #出队-pop
    def pop(self):
        if self.empty():
            return 'Queue is empty'
        val = self.data[self.head]
        self.head += 1
        return val

    #查询队首元素-front
    def front(self):
        if self.empty():
            return 'Queue is empty'
        return self.data[self.head]

    #获取队列长度-size
    def size(self):
        return self.tail - self.head

    #判断队列是否为空-empty
    def empty(self):
        return self.head == self.tail
    
class Stack:

    #初始化-__init__
    def __init__(self):
        self.q1 = Queue()
        self.q2 = Queue()
    
    #入栈-push
    def push(self, val):
        self.q1.push(val)

    #出栈-pop
    def pop(self):
        if self.empty():
            return 'Stack is empty'
        while self.q1.size() > 1:
            self.q2.push(self.q1.pop())
        val = self.q1.pop()
        while not self.q2.empty():
            self.q1.push(self.q2.pop())
        return val

    #获取栈首元素-top
    def top(self):
        if self.empty():
            return 'Stack is empty'
        while self.q1.size() > 1:
            self.q2.push(self.q1.pop())
        val = self.q1.pop()
        self.q2.push(val)
        while not self.q2.empty():
            self.q1.push(self.q2.pop())
        return val

    #栈判空-empty
    def empty(self):
        return self.q1.empty()

    #获取栈长-size
    def size(self):
        return self.q1.size()