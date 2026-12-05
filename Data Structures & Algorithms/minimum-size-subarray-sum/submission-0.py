class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left = 0
        window_sum = 0
        min_length = float('inf')


        for right in range(len(nums)):

            window_sum += nums[right]
            print('window_sum')
            print(window_sum)

            while window_sum >= target:
                min_length = min(min_length, right - left + 1)

                window_sum -= nums[left]
                left += 1
        
        return 0 if min_length == float('inf') else min_length