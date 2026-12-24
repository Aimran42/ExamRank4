def bubble_sort(lst):
    n = len(lst)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lst[j] > lst[j + 1]:
                lst[j], lst[j + 1] = lst[j + 1], lst[j]

    return lst

def merge_sorted_lists(lists: list[list[int]]) -> list[int]:
    all_lists = []
    for l in lists:
        all_lists += l

    return bubble_sort(all_lists)
