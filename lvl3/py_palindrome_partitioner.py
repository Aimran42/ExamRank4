def palindrome_partitioner(s: str) -> int:
    cuts = list(range(-1, len(s)))
    for c in range(2 * len(s) - 1):
        l, r = c // 2, (c + 1) // 2
        while l >= 0 and r < len(s) and s[l] == s[r]:
            cuts[r + 1] = min(cuts[r + 1], cuts[l] + 1)
            l, r = l - 1, r + 1
    return max(cuts[-1], 0)
