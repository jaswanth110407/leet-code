class Solution:
    def minLights(self, lights):
        n = len(lights)
        diff = [0] * (n + 1)

        # Calculate existing bulb coverage
        for i in range(n):
            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(n - 1, i + lights[i])

                diff[left] += 1
                diff[right + 1] -= 1

        # Mark covered positions
        covered = [False] * n
        active = 0

        for i in range(n):
            active += diff[i]
            if active > 0:
                covered[i] = True

        # Add minimum extra bulbs
        count = 0
        i = 0

        while i < n:
            if covered[i]:
                i += 1
            else:
                count += 1
                i += 3

        return count