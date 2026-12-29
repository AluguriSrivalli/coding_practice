class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max_prod = nums[0]
        min_prod = nums[0]
        result = nums[0]

        for num in nums[1:]:
            temp = max_prod

            max_prod = max(num, num * max_prod, num * min_prod)
            min_prod = min(num, num * temp, num * min_prod)

            result = max(result, max_prod)

        return result
