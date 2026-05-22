'''
Challenge: Moving Zeros To The End

Write an algorithm that takes an array and moves all of the zeros to the end,
preserving the order of the other elements.

`move_zeros([1, 0, 1, 2, 0, 1, 3]) # returns [1, 1, 2, 1, 3, 0, 0]`

Solved: 2026-05-22
'''

def move_zeros(lst):
    for number in lst:
        if number == 0:
            lst.remove(0)
            lst.append(0)

    return lst
