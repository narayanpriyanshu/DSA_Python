def two_sum(nums, target):
    table={}
    for i in range(len(nums)):
        key=nums[i]
        if target-key<key:
            key=target-key
        if key not in table:
            table[key]=[]
        table[key].append(i)
    
        
    #                ✏️  WRITE YOUR CODE HERE ✏️
    # +=========================================================+
    # | Description:                                            |
    # | - Return the indexes of two different numbers in nums   |
    # |   that add up to target, as a list: [i, j].             |
    # | - If more than one pair works, any one is fine.         |
    # | - No pair adds up to target: return [].                 |
    # | - One pass, using a dictionary.                         |
    # |                                                         |
    # | Steps:                                                  |
    # | 1. Replace "pass" with your code.                       |
    # | 2. Keep your code indented under the def line.          |
    # | 3. Run the file and compare your output to              |
    # |    EXPECTED OUTPUT at the bottom of the file.           |
    # +=========================================================+
    pass



print(two_sum([5, 1, 7, 2, 9, 3], 10))
print(two_sum([3, 2, 4], 6))
print(two_sum([3, 3], 6))
print(two_sum([1, 2, 3, 4, 5], 10))
print(two_sum([], 0))



"""
    EXPECTED OUTPUT:
    ----------------
    [1, 4]
    [1, 2]
    [0, 1]
    []
    []

"""
