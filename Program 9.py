# Generate the following Series:
"""  1+x1/1!+x2/2!+x3/3!+.........+xn/(n)!    (Exponential Series)  """

Sum = 0
Num = float(input("Enter the Value for 'x' :"))
Lmt = int(input("Enter the Number of Terms in Series :"))

def Fact(DInput):
    Fact = 1
    for No in range(0,DInput):
        Fact *= (No+1)
    return Fact

for i in range(0,Lmt+1):
    Sum += (pow(Num,i))/Fact(i)

print("The Sum of Series is '%f'" %(Sum))
