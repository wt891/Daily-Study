from My_SequentialList import *

#__init__
my_sl = SequentialList()
print(my_sl)
print(my_sl.size)
print(my_sl.capacity)
print(my_sl.is_empty())
print(my_sl.ssize())

#insert
j = 0
for i in range(0, 16, 2):
    my_sl.insert(j, i)
    j += 1
print(my_sl)
print(my_sl.is_empty())
print(my_sl.size)
print(my_sl.capacity)
print(my_sl.is_empty())
print(my_sl.ssize())

j = 0
for i in range(0, 30, 2):
    my_sl.insert(j, i)
    j += 1
print(my_sl)
print(my_sl.is_empty())
print(my_sl.size)
print(my_sl.capacity)
print(my_sl.is_empty())
print(my_sl.ssize())

#pop
my_sl.pop(2)
print(my_sl)
my_sl.pop(4)
print(my_sl)

#get
for i in range(my_sl.size):
    print(my_sl.get(i), end = ' ')
print('\n')

#set
my_sl.set(0, 1)
my_sl.set(2, 10)
print(my_sl)

#find
print(my_sl.find(2))
print(my_sl.find(100))

#__iter__
for i in my_sl:
    print(i, end = ' ')
print('\n')

#remove
my_sl.remove(1)
my_sl.remove(2)
my_sl.remove(100)
print(my_sl)

#reverse
my_sl.reverse()
print(my_sl)
my_sl.reverse()
print(my_sl)

#append
my_sl = SequentialList()
for i in range(20):
    my_sl.append(i)
print(my_sl)

#clear
my_sl.clear()
print(my_sl)
print(my_sl.capacity)
print(my_sl.size)
print(my_sl.is_empty())

