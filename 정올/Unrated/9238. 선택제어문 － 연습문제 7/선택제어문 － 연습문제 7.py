

'''
true if 조건 else
첫번째가안되면..요기..


if a > b:
    result = a
else:
    result = b
print(result)
#삼항 연산자를 이용
result = a if a > b else b




val1 if cond1 else val2 if cond2 else val3



label = "High" if score >= 90 else "Mid" if score >= 70 else "Low"

if score >= 90:
    label = "High"
elif score >= 70:
    label = "Mid"
else:
    label = "Low"

'''
a = int(input())
b = int(input())
result = a if a > b else b
print(result)