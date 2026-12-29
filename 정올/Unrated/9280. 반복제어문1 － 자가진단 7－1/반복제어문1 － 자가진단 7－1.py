N = int(input()) #2

for i in range(1,5): #1 2 3 4 
    if i == N: # i == 2 -> 2 == 2
        continue # 2 만 빠짐 
    print(i)

#출력: 1 3 4 