def twoSum(self, nums: list[int], target: int) -> list[int]:
        # Maps the value to its index -> {value: index}
        seen = {}
        
        for index, num in enumerate(nums):
            complement = target - num
            
            # Check if the needed number was already visited
            if complement in seen:
                return [seen[complement], index]
            
            # Store the current number and its index
            seen[num] = index
        