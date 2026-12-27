class Solution:
    # @param A : string
    # @return a list of integers
    def flip(self, A):
        L = 0
        R = 0
        curr_sum = 0
        max_sum = 0
        curr_l = 1

        for i, ch in enumerate(A, start=1):
            curr_sum += 1 if ch == '0' else -1

            if curr_sum > max_sum:
                max_sum = curr_sum
                L = curr_l
                R = i

            if curr_sum < 0:
                curr_sum = 0
                curr_l = i + 1

        if L == 0:
            return []
        return [L, R]
