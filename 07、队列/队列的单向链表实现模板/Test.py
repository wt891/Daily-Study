from My_Queue import *

#__init__
q = Queue()
print(q.head)
print(q.tail)
print(q.len)
print(q.empty())
print(q.size())

#push
for i in range(6):
    q.push(i)
print(q.front())
print(q.empty())
print(q.size())

#pop
while not q.empty():
    print(q.size(), q.pop(), q.front(), sep = ' ')
print(q.empty())
print(q.pop())
print(q.head, q.tail, sep = ' ')