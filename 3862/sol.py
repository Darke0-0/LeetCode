class Solution:
    def smallestBalancedIndex(self, nums: list[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)
        limit = total_sum + 1

        suffix_product = [1] * (n + 1)

        for i in range(n - 1, -1, -1):
            prod = suffix_product[i + 1] * nums[i]
            if prod > limit:
                prod = limit
            suffix_product[i] = prod

        left_sum = 0
        for i in range(n):
            if left_sum == suffix_product[i + 1]:
                return i
            left_sum += nums[i]

        return -1