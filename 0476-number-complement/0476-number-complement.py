class Solution:
    def findComplement(self, num: int) -> int:
        a=bin(num)[2:]
        s=''
        for i in a:
            if i=="0":
                s+="1"
            else:
                s+="0"
        b=int(s,2)
        return b