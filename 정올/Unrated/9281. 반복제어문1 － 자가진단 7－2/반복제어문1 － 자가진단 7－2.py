
total = 0 

while True:
    a = int(input())
    if a == 0:
        break
    if a < 0: 
        continue #skip

    total += a # 3, 6 
print(total)