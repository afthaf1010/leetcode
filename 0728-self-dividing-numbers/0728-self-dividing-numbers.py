class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> list[int]:
        a = []

        for i in range(left, right + 1):
            for j in range(len(str(i))):
                b = int(str(i)[j])

                if b == 0 or i % b != 0:
                    break
            else:
                a.append(i)

        return a