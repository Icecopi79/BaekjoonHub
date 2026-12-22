a, b, c = map(int, input().split())

if a > b and a > c:
    max_val = a
elif b > a and b > c:
    max_val = b
else:
    max_val = c

print('MAX:', max_val)