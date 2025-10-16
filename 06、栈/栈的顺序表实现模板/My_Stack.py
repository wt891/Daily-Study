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
            raise ValueError('Stack is empty')
        self.len -= 1
        return self.data.pop()

    #获取顶部元素-top()
    def top(self):
        if self.empty():
            raise ValueError('Stack is empty')
        return self.data[-1]

    #获取栈长-size()
    def size(self):
        return self.len

    #判断栈是否为空-empty()
    def empty(self):
        return self.len == 0