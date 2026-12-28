class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n, i + v + 1)
                diff[left] += 1
                diff[right] -= 1

        cur = 0
        ans = 0
        i = 0
        while i < n:
            cur += diff[i]
            if cur > 0:
                i += 1
                continue

            # i is uncovered; place an additional bulb as far right as possible
            ans += 1
            bulb_pos = min(n - 1, i + 1)
            cover_end = min(n - 1, bulb_pos + 1)

            # Advance i past cover_end while keeping diff prefix sums accurate
            nxt = i + 1
            while nxt <= cover_end:
                cur += diff[nxt]
                nxt += 1
            i = nxt

        return ans