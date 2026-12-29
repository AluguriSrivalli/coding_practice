class Solution:
    def maximumSum(self, arr: List[int]) -> int:
        no_delete = arr[0]
        one_delete = float('-inf')
        result = arr[0]

        for num in arr[1:]:
            one_delete = max(one_delete + num, no_delete)
            no_delete = max(num, no_delete + num)

            result = max(result, no_delete, one_delete)

        return result
