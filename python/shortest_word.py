'''
Challenge: Shortest Word

Simple, given a string of words, return the length of the shortest word(s).

String will never be empty and you do not need to account for different
data types.

Performed: 08-07-2025
'''

def find_short(s):
    len_words = [len(word) for word in s.split()]
    len_words.sort()

    return len_words[0]
