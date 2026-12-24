def sliding_window_maximum(nums: list[int], k: int) -> list[int]:
    if k <= 0 or k > len(nums):
        return []
    return [max(nums[i:k + i]) for i in range(len(nums) - k + 1)]
