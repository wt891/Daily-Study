#定义节点
class Node:
    def __init__(self, x):
        self.val = x
        self.next = None

#定义栈
class Stack:
    #初始化-__init__()
    def __init__(self):
        self.head = None
        self.len = 0

    #入栈-push()
    def push(self, val):
        newNode = Node(val)
        newNode.next = self.head
        self.head = newNode
        self.len += 1
        
    #出栈-pop()
    def pop(self):
        if self.empty():
            raise ValueError('Stack is empty')
        val = self.head.val
        self.head = self.head.next
        self.len -= 1
        return val
    
    #获取顶部元素-top()
    def top(self):
        if self.empty():
            raise ValueError('Stack is empty')
        return self.head.val

    #获取栈长-size()
    def size(self):
        return self.len
    
    #判断栈是否为空-empty()
    def empty(self):
        return self.len == 0