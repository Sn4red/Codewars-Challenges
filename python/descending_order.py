'''
Challenge: Descending Order

Your task is to make a function that can take any non-negative integer as an
argument and return it with its digits in descending order. Essentially,
rearrange the digits to create the highest possible number.

Examples:

Input `42145` Output `54421`
Input `145263` Output `654321`
Input `123456789` Output `987654321`

Performed: 08-07-2025
'''

def descending_order(num):
    digits = sorted(str(num), reverse=True)

    return int(''.join(digits))
