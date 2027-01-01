class Solution:
    def defangIPaddr(self, address: str) -> str:
        st = []

        for i in address:
            if i != '.':
                st.append(i)
            else:
                st.append('[')
                st.append(i)
                st.append(']')

        return ''.join(st)
