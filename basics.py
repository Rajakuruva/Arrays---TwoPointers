# Reverse Array In-Place
# Time Complexity: O(n)
# Space Complexity: O(1)
def reverse_array_inplace(array):
    if len(array)<2:
        return array
    
    for idx in range(len(array)//2):
        array[idx], array[-(idx+1)] = array[-(idx+1)], array[idx]
    
    return array

print("Case1: With numbers: ",reverse_array_inplace([1, 2, 3, 4]))
print("Case2: With strings: ",reverse_array_inplace(["Raja", "sekhar", "developer", "Tester"]))
print("Case3: With mixed: ",reverse_array_inplace([1, "test", 3, 4, "Why"]))
print("Case4: With mixed data types: ",reverse_array_inplace([True, 1, (1, 2, False), "Test"]))
print("Case5: With empty aray: ",reverse_array_inplace([]))
print("Case6: With one value: ",reverse_array_inplace([1]))

# Check if String is Palindrome
# Time Complexity: O(n)
# Space Complexity: O(1)

def palindrome(str_data):
    if len(str_data)==0:
        return False
    if len(str_data)==1:
        return True
    
    for idx in range(len(str_data)//2):
        if str_data[idx] != str_data[-(idx+1)]:
            return False
    return True

print("Case1: With valid data: ",palindrome("madam"))
print("Case2: With invalid data: ",palindrome("invalid palindrome"))
print("Case3: With empty string: ",palindrome(""))
print("Case4: With with numbers: ",palindrome("12321"))