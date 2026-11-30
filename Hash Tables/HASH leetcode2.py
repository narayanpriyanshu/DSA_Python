def find_duplicates(nums):
    dup = []
    counter = {}

    for item in nums:
        if item in counter:
            if not counter[item]:     # False means seen once, not yet added to dup
                dup.append(item)
                counter[item] = True  # True means already added to dup
        else:
            counter[item] = False     # First time seeing this item

    return dup
    #                ✏️  WRITE YOUR CODE HERE ✏️
    # +=========================================================+
    # | Description:                                            |
    # | - Return a list of the numbers that appear more than    |
    # |   once in nums.                                         |
    # | - Each duplicate goes in the list once, however many    |
    # |   times it appears.                                     |
    # | - No duplicates (or an empty list): return [].          |
    # | - Use a dictionary to count.                            |
    # |                                                         |
    # | Steps:                                                  |
    # | 1. Replace "pass" with your code.                       |
    # | 2. Keep your code indented under the def line.          |
    # | 3. Run the file and compare your output to              |
    # |    EXPECTED OUTPUT at the bottom of the file.           |
    # +=========================================================+
    pass



print(find_duplicates([4, 3, 2, 7, 8, 2, 3, 1]))
print(find_duplicates([1, 2, 3, 4, 5]))
print(find_duplicates([3, 3, 3, 3, 3]))
print(find_duplicates([-1, 0, 1, 0, -1, -1, 2, 2]))
print(find_duplicates([]))



"""
    EXPECTED OUTPUT:
    ----------------
    [3, 2]
    []
    [3]
    [-1, 0, 2]
    []

"""
