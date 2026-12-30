class Solution(object):
    def largestInteger(self, num):
        digits = list(str(num))
        even = []
        odd = [] 

        for digit in digits:
            if int(digit) % 2 == 0:
                  even.append(digit)
            else:
                odd.append(digit)

        even.sort(reverse= True)
        odd.sort(reverse=True)

        result = []

        for digit in digits:
                    if int(digit) % 2 == 0:
                        result.append(even.pop(0))
                    else:
                        result.append(odd.pop(0))

        return int("".join(result))


