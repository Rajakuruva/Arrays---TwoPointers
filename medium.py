# Sort Array by Parity
# Time Complexity: O(n)
# Space Complexity: O(1)

def sort_array_parity(nums):
    l, r = 0, len(nums)-1
    while l < r:
        if nums[l] % 2 > nums[r] % 2:
            nums[l], nums[r] = nums[r], nums[l]
        if nums[l] % 2 == 0:
            l += 1
        if nums[r] % 2 == 1:
            r -= 1
    return nums


print("Case1: array with mixed numbers: ", sort_array_parity([3, 1, 2, 4]))
print("Case2: array with only odd numbers: ", sort_array_parity([3, 1, 7, 9, 11, 13]))
print("Case3: array with only even numbers: ", sort_array_parity([2, 4, 8, 6, 2, 12]))
print("Case4: with empty array: ", sort_array_parity([]))
print("Case5: array with only one number: ", sort_array_parity([4]))


# Square of Sorted Array
# Time Complexity: O(n)
# Space Complexity: O(1)
def sorted_squares(nums):
    res = [0]*len(nums)
    l, r = 0, len(nums)-1
    pos = len(nums)-1
    while l <= r:
        if abs(nums[l]) > abs(nums[r]):
            res[pos] = nums[l]**2
            l += 1
        else:
            res[pos] = nums[r]**2
            r -= 1
        pos -= 1
    return res


print("Case1: Square of sorted array: ", sorted_squares([-4,-4, -3,-1,0,3,10]))
print("Case2: Square of sorted array: ", sorted_squares([1, 2, 2, 3, 4]))
print("Case3: Square of sorted array: ", sorted_squares([-4, -3, -2, -1, 0, 1, 2, 3, 4]))
print("Case4: Square of sorted array: ", sorted_squares([2, 2, 2, 2]))
print("Case5: Square of sorted array: ", sorted_squares([3]))
print("Case6: Square of sorted array: ", sorted_squares([]))

# Pair with Target Sum in Sorted Array
# Time Complexity: O(n)
# Space Complexity: O(n)
def pair_sum_equate_target_sum(array, target):
    res = []
    l, r = 0, len(array)-1
    while l < r:
        c_sum = array[l] + array[r]
        if c_sum == target:
            res.append((l, r))
            l += 1
            r -= 1
        elif c_sum < target:
            l += 1
        else:
            r -= 1
    return res


print(pair_sum_equate_target_sum([0, 1, 2, 3, 4, 6], 6))
print(pair_sum_equate_target_sum([0, 1, 2, 3, 4, 6], 16))
print(pair_sum_equate_target_sum([3, 3, 3, 3, 3, 3, 3], 6))
print("Case1: pair sum eqaul to target: ", pair_sum_equate_target_sum([0, 1, 2, 3, 4, 6], 6))
print("Case2: pair sum eqaul to target: ", pair_sum_equate_target_sum([0, 1, 2, 3, 4, 6], 16))
print("Case3: pair sum eqaul to target: ", pair_sum_equate_target_sum([3, 3, 3, 3, 3, 3], 6))
print("Case4: pair sum eqaul to target: ", pair_sum_equate_target_sum([3, 3, 3, 3, 3, 3, 3], 6))
print("Case5: pair sum eqaul to target: ", pair_sum_equate_target_sum([], 6))
print("Case6: pair sum eqaul to target: ", pair_sum_equate_target_sum([6], 6))