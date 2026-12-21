def array_rotation_detector(arr1: list, arr2: list) -> bool:
    if len(arr1) != len(arr2):
        return False
    if not arr1 and not arr2:
        return True

    n = len(arr1)
    arr3 = arr1 + arr1

    for i in range(n):
        # print("arr3:", arr3[i:n + i])
        if arr2 == arr3[i:n + i]:
            return True
    
    return False
# TESTS
# cmp = [True, True, True, False, False, True]
# out = []
# out.append(array_rotation_detector([],[]))
# out.append(array_rotation_detector([1, 2, 3, 4, 5], [4, 5, 1, 2, 3]))
# out.append(array_rotation_detector([1, 2, 3, 4, 5], [5, 1, 2, 3, 4]))
# out.append(array_rotation_detector([1, 2, 3], [3, 2, 1]))
# out.append(array_rotation_detector([1, 2], [1, 2, 3]))
# out.append(array_rotation_detector([], []))

# if (out == cmp):
#     print("All tests passed sucessfully")
