
#개수, 합, 평균
a = 0
b = 0
c = 0

while True:
    n = int(input())
    if n == 0:
        break
    if n < 1:
        continue
    if n > 100:
        continue

    a += 1 #개수
    b += n #합

if a > 0:
    c = b // a #평균
print('count =',a)
print('total =',b)
print('avg =',c)



'''
count = 3
total = 200
avg = 66
'''