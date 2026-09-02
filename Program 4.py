# Display the Grade According to the Percentage

Percent = float(input("Enter the Percentage :"))

if Percent > 85:
    print("Grade : 'A'")
elif Percent > 70 and Percent <= 85:
    print("Grade : 'B'")
elif Percent > 60 and Percent <= 70:
    print("Grade : 'C'")
elif Percent > 45 and Percent <= 60:
    print("Grade : 'D'")
else :
    print("Grade : 'E'")
