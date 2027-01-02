class Solution:
    def kConcatenationMaxSum(self, arr: list[int], k: int) -> int:

        MOD = 10**9 + 7

        total_sum = sum(arr)

        curr_sum = 0
        max_sum = 0

        for i in range(min(k, 2)):
            for num in arr:
                curr_sum = max(num, curr_sum + num)
                max_sum = max(max_sum, curr_sum)

        if k > 2 and total_sum > 0:
            max_sum += (k - 2) * total_sum

        return max_sum % MOD
