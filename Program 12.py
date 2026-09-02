# Count Different Types of Characters

Str = input("Enter the String :")
N = U = L = A = D = S = O = 0

for Ch in Str:
    if Ch.isalnum():
        N += 1
    if Ch.isupper():
        U += 1
    if Ch.islower():
        L += 1
    if Ch.isalpha():
        A += 1
    if Ch.isdigit():
        D += 1
    if Ch.isspace():
        S += 1
    O = len(Str)-(U+L+A+D+S)

print("No. of Alphabets and Digits is :  '%d'" %(N))
print("No. of Upper Case Alphabets is :  '%d'" %(U))
print("No. of Lower Case Alphabets is :  '%d'" %(L))
print("No. of Digits is :  '%d'" %(D))
print("No. of Spaces is :  '%d'" %(S))
print("No. of Other Characters is :  '%d'" %(O))
