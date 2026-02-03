def digit_root(num):
    if not isinstance(num, int):
        print('num должен быть целым числом')
        return None
    if num < 1:
        print('num должен быть натуральным числом')
        return None
    if num > 10**7:
        print('num не должен превышать 10^7')
        return None
    while num > 9:
        sum = 0
        while num > 0:
            sum += num % 10
            num //= 10
        num = sum
    return num

print(digit_root(889987))
