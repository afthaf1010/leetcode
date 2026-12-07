class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        a=[]
        for i in asteroids:
            while a and i<0<a[-1]:
                if -i>a[-1]:
                    a.pop()
                    continue
                elif -i==a[-1]:
                    a.pop()
                break
            else:
                a.append(i)
        return a