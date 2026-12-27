class Solution:
    def findSubarray(self, arr):
        max_sum = -1
        current_sum = 0
        start = 0
        end = -1
        temp_start = 0

        for i in range(len(arr)):
            if arr[i] < 0:
                current_sum = 0
                temp_start = i + 1
            else:
                current_sum += arr[i]
                if (current_sum > max_sum) or (current_sum == max_sum and (i - temp_start) > (end - start)):
                    max_sum = current_sum
                    start = temp_start
                    end = i

        if end == -1:
            return [-1]

        return arr[start:end+1]
