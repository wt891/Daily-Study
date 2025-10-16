from My_Queue2Stack import *

#__init__
st = Stack()
print(st.q1, st.q2, sep = ' ')
print(st.empty(), st.size(), st.top())

#push&size&top
for i in range(6):
    st.push(i)
    print(st.top(), st.size(), sep = ' ')
print(st.empty())

#pop&empty
while not st.empty():
    print(st.top(), st.pop(), st.size())
print(st.q1, st.q2, sep = ' ')
print(st.empty(), st.size(), st.top())