'''
Challenge: IP Validation

Write an algorithm that will identify valid IPv4 addresses in dot-decimal
format. IPs should be considered valid if they consist of four octets, with
values between `0` and `255`, inclusive.

Valid input examples:

`1.2.3.4`
`123.45.67.89`

Invalid input examples:

`1.2.3`
`1.2.3.4.5`
`123.456.78.90`
`123.045.067.089`

Solved: 2026-05-22
'''

def is_valid_IP(strng):
    octects = strng.split('.')

    if len(octects) != 4:
        return False

    for octect in octects:    
        if octect.isdigit() == False:
            return False

        if octect.startswith('0') and len(octect) > 1:
            return False

        if int(octect) not in range(256):
            return False
    
    return True
