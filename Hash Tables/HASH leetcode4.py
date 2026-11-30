def group_anagrams(strings):
    table={}
    for word in strings:
        key=''.join(sorted(word))
        if key not in table:
            table[key]=[]
        table[key].append(word)
    return (list(table.values()))

    
    
    #                ✏️  WRITE YOUR CODE HERE ✏️
    # +=========================================================+
    # | Description:                                            |
    # | - Return a list of lists. Each inner list holds words   |
    # |   that are anagrams of each other (same letters, same   |
    # |   counts).                                              |
    # | - Every word goes in exactly one group.                 |
    # | - Empty list: return [].                                |
    # | - Use a dictionary to group them.                       |
    # |                                                         |
    # | Steps:                                                  |
    # | 1. Replace "pass" with your code.                       |
    # | 2. Keep your code indented under the def line.          |
    # | 3. Run the file and compare your output to              |
    # |    EXPECTED OUTPUT at the bottom of the file.           |
    # +=========================================================+
    pass



print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
print(group_anagrams(["abc", "cba", "bac", "foo", "bar"]))
print(group_anagrams(["listen", "silent", "triangle", "integral", "garden", "ranged"]))
print(group_anagrams(["aab", "abb", "ad", "bc"]))



"""
    EXPECTED OUTPUT:
    ----------------
    [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
    [['abc', 'cba', 'bac'], ['foo'], ['bar']]
    [['listen', 'silent'], ['triangle', 'integral'], ['garden', 'ranged']]
    [['aab'], ['abb'], ['ad'], ['bc']]

"""
