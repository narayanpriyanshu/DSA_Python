def item_in_common(list1, list2):
    #n2 TIME COMPLEXITY WANT BETER
    # for item in list1:
    #     if item in list2: #ITEMS IN LIST >>> O(n)
    #         return True
    # return False

    seen={}
    for item in list1:
        seen[item]=True
    for item in list2:
        if item in seen:
            return seen[item]
    return False
    
    #                ✏️  WRITE YOUR CODE HERE ✏️
    # +=========================================================+
    # | Description:                                            |
    # | - Return True if at least one item is in both lists.    |
    # | - Otherwise (including empty lists), return False.      |
    # | - Use a dictionary, so it runs in O(n) time.            |
    # |                                                         |
    # | Steps:                                                  |
    # | 1. Replace "pass" with your code.                       |
    # | 2. Keep your code indented under the def line.          |
    # | 3. Run the file and compare your output to              |
    # |    EXPECTED OUTPUT at the bottom of the file.           |
    # +=========================================================+
    pass



print(item_in_common([1, 3, 5], [2, 4, 5]))
print(item_in_common([1, 3, 5], [2, 4, 6]))
print(item_in_common([0, 7], [8, 0]))



"""
    EXPECTED OUTPUT:
    ----------------
    True
    False
    True

"""
