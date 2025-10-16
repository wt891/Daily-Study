#定义栈类
class Stack:

    #初始化-__init__()
    def __init__(self):
        self.data = []
        self.len = 0

    #入栈-push()
    def push(self, val):
        self.data.append(val)
        self.len += 1
        
    #出栈-pop()
    def pop(self):
        if self.empty():
            return 'Stack is empty'
        self.len -= 1
        return self.data.pop()

    #获取顶部元素-top()
    def top(self):
        if self.empty():
            return 'Stack is empty'
        return self.data[-1]

    #获取栈长-size()
    def size(self):
        return self.len

    #判断栈是否为空-empty()
    def empty(self):
        return self.len == 0
    
class Queue:

    #初始化-__init__
    def __init__(self):
        self.s1 = Stack()
        self.s2 = Stack()
    
    #入队-push
    def push(self, val):
        self.s1.push(val)

    #出队-pop
    def pop(self):
        if self.empty():
            return 'Queue is empty'
        if self.s2.empty():
            while not self.s1.empty():
                self.s2.push(self.s1.pop())
        return self.s2.pop()

    #获取队首元素-peek
    def peek(self):
        if self.empty():
            return 'Queue is empty'
        if self.s2.empty():
            while not self.s1.empty():
                self.s2.push(self.s1.pop())
        return self.s2.top()

    #队列判空-empty
    def empty(self):
        return self.s1.empty() and self.s2.empty()
    
    #队列长度-size
    def size(self):
        return self.s1.size() + self.s2.size()