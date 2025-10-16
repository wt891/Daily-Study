from My_LinkedList import *
#测试

#init
my_l = LinkedList()
print(my_l.head)
print(my_l.len)
print(my_l.size())
my_l.print()

#insert
my_l.insert(0, 1)
my_l.insert(1, 2)
my_l.insert(2, 4)
my_l.insert(3, 8)
my_l.insert(4, 9)
my_l.insert(5, 7)
my_l.insert(6, 10)
my_l.print()
#my_l.insert(-1, 1)
#my_l.insert(my_l.size() + 1, 1)

#size
print(my_l.size())

#delete
my_l.delete(0)
my_l.delete(2)
my_l.print()
#my_l.delete(my_l.len)
#my_l.delete(my_l.len + 1)

#update
my_l.update(0, 1)
my_l.update(3, 2)
my_l.print()
#my_l.update(my_l.len, 0)
#my_l.update(my_l.len + 1)

#search
print(my_l.search(1))
print(my_l.search(4))
print(my_l.search(0))

#index
print(my_l.index(1))
print(my_l.index(4))
print(my_l.index(0))

#print
my_l.print()

#find
print(my_l.find(0))
print(my_l.find(3))
#my_l.find(my_l.len)
#my_l.find(my_l.len + 1)

#get
print(my_l.get(0))
print(my_l.get(3))
#my_l.get(my_l.len)
#my_l.get(my_l.len)

#reverse
my_l.reverse()
my_l.print()
my_l.reverse()
my_l.print()
l1 = LinkedList()
l1.reverse()
l1.print()
l2 = LinkedList()
l2.insert(0, 1)
l2.reverse()
l2.print()

#append
my_l.append(1)
my_l.print()
l1.append(0)
l1.print()

#empty and clear
print(my_l.is_empty())
my_l.clear()
my_l.print()
print(my_l.is_empty())