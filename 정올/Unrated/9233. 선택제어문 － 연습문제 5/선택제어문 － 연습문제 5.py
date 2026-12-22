a = int(input())
b = int(input())
if a >= 3 and b >= 3:
    print('High')
elif a >= 3:
    print('Mid')
elif b >= 3:
    print('Mid')
elif a < 3 and b < 3:
    print('Low')