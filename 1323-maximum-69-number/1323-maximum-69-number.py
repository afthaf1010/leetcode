class Solution:
    def maximum69Number (self, num: int) -> int:
        s=""
        b=0
        for i in str(num):
            if i=="6":
                s+="9"
                break
            else:
                s+=i
            b+=1
        for i in range(b+1,len(str(num))):
            s+=str(num)[i]
        return int(s)