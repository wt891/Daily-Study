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