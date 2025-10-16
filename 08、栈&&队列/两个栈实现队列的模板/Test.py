from My_Stack2Queue import *

#__init__
q = Queue()
print(q.s1, q.s2, sep = ' ')
print(q.empty())
print(q.size())
print(q.peek())

#push
for i in range(6):
    q.push(i)
print(q.peek())
print(q.empty())
print(q.size())

#pop
while not q.empty():
    print(q.size(), q.pop(), q.peek(), sep = ' ')
print(q.empty())
print(q.pop())
print(q.s1, q.s2, sep = ' ')