#定义节点类
class ListNode:

    #初始化
    def __init__(self, val):
        self.val = val
        self.next = None

#定义链表类
class LinkedList:

    #初始化
    def __init__(self):
        self.head = None
        self.len = 0

    #获取链表长度——size方法
    def size(self):
        return self.len

    #在指定位置插入元素——insert方法
    def insert(self, pos, val):
        if pos < 0 or pos > self.len:
            raise ValueError("Invalid Position")
        newNode = ListNode(val)
        if pos == 0:
            newNode.next = self.head
            self.head = newNode
        else:
            prev = self.head
            for _ in range(pos - 1):
                prev = prev.next
            newNode.next = prev.next
            prev.next = newNode
        self.len += 1
                    
    #删除指定位置的元素——delete方法
    def delete(self, pos):
        if pos < 0 or pos >= self.len:
            raise ValueError("Invalid Position")
        if pos == 0:
            self.head = self.head.next
        else:
            prev = self.head
            for _ in range(pos - 1):
                prev = prev.next
            prev.next = prev.next.next
        self.len -= 1

    #修改指定位置的元素——update方法
    def update(self, pos, val):
        if pos < 0 or pos >= self.len:
            raise ValueError("Invalid Position")
        if pos == 0:
            self.head.val = val
        else:
            current = self.head
            for _ in range(pos):
                current = current.next
            current.val = val
            
    #按值查找元素是否存在——search方法
    def search(self, val):
        current = self.head
        while current:
            if current.val == val:
                return current
            current = current.next
        return None

    #按值查找元素的位置——index方法
    def index(self, val):
        index = 0
        current = self.head
        while current:
            if current.val == val:
                return index
            current = current.next
            index += 1
        return -1

    #打印链表——print方法
    def print(self):
        current = self.head
        while current:
            print(current.val, end = '->')
            current = current.next
        print('None')

    #根据索引查找节点——find方法
    def find(self, pos):
        if pos < 0 or pos >= self.len:
            raise ValueError("Invalid Position")
        if pos == 0:
            return self.head
        else:
            current = self.head
            for _ in range(pos):
                current = current.next
            return current
    
    #根据索引查找数据——get方法
    def get(self, pos):
        return self.find(pos).val
    
    #反转链表——reverse方法
    def reverse(self):
        if self.len == 0 or self.len == 1:
            pass
        else:
            prev = self.head
            current = prev.next
            prev.next = None
            while current:
                next_node = current.next
                current.next = prev
                prev = current
                current = next_node
            self.head = prev

    #追加链表——append方法
    def append(self, val):
        self.insert(self.len, val)

    #清空链表——clear方法
    def clear(self):
        self.head = None
        self.len = 0

    #判断链表是否为空——empty方法
    def is_empty(self):
        return self.head == None