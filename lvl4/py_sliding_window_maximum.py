def sliding_window_maximum(nums: list[int], k: int) -> list[int]:
    if k <= 0 or k > len(nums):
        return []
    queue, head, result = [], 0, []
    for i, x in enumerate(nums):
        while len(queue) > head and nums[queue[-1]] <= x:
            queue.pop()
        queue.append(i)
        if queue[head] <= i - k:
            head += 1
        if i >= k - 1:
            result.append(nums[queue[head]])
    return result
