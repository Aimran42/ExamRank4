def array_rotation_detector(arr1: list, arr2: list) -> bool:
    if not arr1 and not arr2:
        return True
    if len(arr1) != len(arr2):
        return False

    d = arr1 + arr1
    n = len(arr1)
    for i in range(n):
        if d[i: n + i] == arr2:
            return True
    
    return False
