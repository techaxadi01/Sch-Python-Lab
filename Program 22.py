# Create a Tuple

Lmt = int(input("Enter the Number of Terms :"))
Tup = tuple()

for i in range(0,Lmt):
    Ele = input("Enter the Element :")
    Tup += (Ele,)

print("The Created Tuple is '%s'" %(Tup,))
