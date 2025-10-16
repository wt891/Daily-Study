#定义顺序表类
class SequentialList:

    #初始化——__init__()
    def __init__(self):
        self.capacity = 10
        self.size = 0
        self.elements = [0] * self.capacity

    #获取表长度——ssize()
    def ssize(self):
        return self.size
    
    #判断表是否为空——is_empty()
    def is_empty(self):
        return self.size == 0
    
    #扩容——resize()
    def resize(self):
        new_capacity = self.capacity * 2
        new_elements = [0] * new_capacity
        for i in range(self.size):
            new_elements[i] = self.elements[i]
        self.elements = new_elements
        self.capacity = new_capacity
    
    #插入元素——insert()
    def insert(self, index, val):
        if index < 0 or index > self.size:
            raise ValueError('Invalid Index')
        if self.size == self.capacity:
            self.resize()
        for i in range(self.size, index, -1):
            self.elements[i] = self.elements[i - 1]
        self.elements[index] = val
        self.size += 1

    #追加元素——append()
    def append(self, val):
        self.insert(self.size, val)

    #删除指定位置的元素——pop()
    def pop(self, index):
        if index < 0 or index >= self.size:
            raise ValueError('Invalid Index')
        self.elements[index] = 0
        for i in range(index + 1, self.size):
            self.elements[i - 1] = self.elements[i]
        self.size -= 1

    #删除指定内容的元素——remove()
    def remove(self, val):
        for i in range(self.size):
            if self.elements[i] == val:
                self.pop(i)
                break

    #反转顺序表——reverse()
    def reverse(self):
        new_elements = [0] * self.size
        for i in range(self.size):
            new_elements[self.size - i - 1] = self.elements[i]
        self.elements = new_elements

    #（索引）根据位置查找数据——get()
    def get(self, index):
        if index < 0 or index >= self.size:
            raise ValueError('Invalid Index')
        return self.elements[index]
    
    #修改指定位置的元素——set()
    def set(self, index, val):
        if index < 0 or index >= self.size:
            raise ValueError('Invalid Index')
        self.elements[index] = val

    #按值查找元素索引，无则返回-1——find()
    def find(self, val):
        for i in range(self.size):
            if self.elements[i] == val:
                return i
        return -1
    
    #生成简易迭代器（生成器）——__iter__
    def __iter__(self):
        for i in range(self.size):
            yield self.elements[i]

    #重构__str__方法——__str__
    def __str__(self):
        return 'Sequential List: ' + str(self.elements[: self.size])
    
    #清除顺序表——clear
    def clear(self):
        self.size = 0
        self.elements = [0] * self.capacity