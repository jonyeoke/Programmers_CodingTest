from functools import cmp_to_key

def cmp(a, b):
    a, b = str(a), str(b)
    if a + b > b + a:
        return -1
    if a + b < b + a:
        return 1
    else: return 0

def solution(numbers):
    answer = ''
    numbers = sorted(numbers, key=cmp_to_key(cmp))
    if numbers[0] == 0:
        return '0'
    return ''.join(str(x) for x in numbers)