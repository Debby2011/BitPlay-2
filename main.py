def check(x,y):
    if ((x^y)!=0):
        print(f"{x} and {y} are different")
    else:
        print(f"{x} and {y} are same") 
x = int(input("Enter first number: "))
y= int(input("Enter the second number: "))
check(x,y)            