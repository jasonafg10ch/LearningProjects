import re
def calculate(calc):
    a,b,c=calc.split()
    a=float(a)
    c=float(c)
    if (b=='-'):
        print( a-c)
        return
    if (b=='+'):
        print (a+c)
    if (b=='x'):
        print(a*c)
    if (b=='/'):
        print (a/c)

print ("\nWelcome To Calculator")
print ("INSTRUCTIONS:")
print("Use the symbols '+' '-' 'x' '/' ")
print ("Write your calculation in form of A (sym) B \n")
y="Y"
calc=input("Enter your Calculation: ")
while (y=="Y"):
    calculate(calc)
    y=input ("AGAIN (Y/N): ").upper()
    if (y=="Y"):
        calc=input("Enter your Calculation: ")

print ("\nThank you for using calculator")




