import math


class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def lcm(x: int, y: int) -> int:
            return math.lcm(x, y)

        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(ab, c)

        def count_ugly(mid: int) -> int:
            return (
                mid // a
                + mid // b
                + mid // c
                - mid // ab
                - mid // bc
                - mid // ac
                + mid // abc
            )

        low, high = 1, 2 * 10**9
        while low < high:
            mid = low + (high - low) // 2
            if count_ugly(mid) >= n:
                high = mid
            else:
                low = mid + 1

        return low