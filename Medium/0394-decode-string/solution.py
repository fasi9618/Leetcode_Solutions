class Solution(object):
    def decodeString(self, s):
        st = [] 
        for i in s:
            if i != ']' :
               st.append(i)
            else:
                sub = ""
                while st[-1] != '[':
                    sub = st.pop() + sub 
                st.pop()
                num = ''
                while st and st[-1].isdigit():
                    num = st.pop() + num 
                st.append(int(num)*sub)
        return "".join(st)
      
