def first_non_repeating_char(string):
    word_map={}
    for char in string:
        if char in word_map:
            word_map[char]=False
            continue
        word_map[char]=True
    for char in word_map:     #Python 3.7+, dictionaries preserve insertion order, so iterating for char in word_map: guarantees you find the first non-repeating character in order of appearance.
        if word_map[char]==True:
            return char
    return None
    #                ✏️  WRITE YOUR CODE HERE ✏️
    # +=========================================================+
    # | Description:                                            |
    # | - Return the first character that appears only once in  |
    # |   string.                                               |
    # | - No such character (or an empty string): return None.  |
    # | - Use a dictionary to count.                            |
    # |                                                         |
    # | Steps:                                                  |
    # | 1. Replace "pass" with your code.                       |
    # | 2. Keep your code indented under the def line.          |
    # | 3. Run the file and compare your output to              |
    # |    EXPECTED OUTPUT at the bottom of the file.           |
    # +=========================================================+
    pass



print(first_non_repeating_char('leetcode'))
print(first_non_repeating_char('loveleetcode'))
print(first_non_repeating_char('hello'))
print(first_non_repeating_char('aabbcc'))



"""
    EXPECTED OUTPUT:
    ----------------
    l
    v
    h
    None

"""
