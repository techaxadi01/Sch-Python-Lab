# Check whether the String is a Palindrome or Not

Str = input("Enter the String :")
Check = True

for i in range(0,len(Str)):
    if Str[i] != Str[-(i+1)]:
        Check = False
        print(Str,"is not a Palindrome")

if Check == True:
    print("'%s' is a Palindrome" %(Str))
