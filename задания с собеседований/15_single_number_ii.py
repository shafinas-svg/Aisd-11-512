class Solution:
    def singleNumber(self, nums):
        result = 0
        for bit in range(32):
            count = 0
            for num in nums:
                count += (num >> bit) & 1
            if count % 3:
                result |= 1 << bit

        # В 32-битной записи старший бит отвечает за знак.
        if result >= 1 << 31:
            result -= 1 << 32
        return result
