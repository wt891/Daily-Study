from My_Stack import *

#__init__
st = Stack()
print(st.head, st.len, sep = ' ')

#push&size&top
for i in range(6):
    st.push(i)
    print(st.top(), st.size(), st.len, sep = ' ')

#pop&empty
while not st.empty():
    print(st.top(), st.pop(), st.size(), st.empty())

#ValueError
try:
    st.pop()
except:
    try:
        st.top()
    except:
        print('ValueError')