# Generate Fibonacci Series

a,b = 0,1
i = 1
n = int(input("Enter the Limit :"))

print(str(a)+','+str(b)+',', end = '')

while b <= n:
    b += a
    a = b - a
    
    if b+a > n:
        print(str(b)+'.')
        break
    else :
        print(str(b)+',',end = '')
