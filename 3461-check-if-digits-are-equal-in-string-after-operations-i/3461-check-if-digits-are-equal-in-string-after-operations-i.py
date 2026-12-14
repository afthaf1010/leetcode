class Solution:
    def hasSameDigits(self, s: str) -> bool:
        r=""
        for i in range(len(s)-1):
            r+=str((int(s[i])+int(s[i+1]))%10)
        r1=""
        
        while len(r)>2:
            for i in range(len(r)-1):
                r1+=str((int(r[i])+int(r[i+1]))%10)
            r=r1
            r1=""
        return r[0]==r[1]
            