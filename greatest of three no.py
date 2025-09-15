a = int(input("enter your 1st no:"))
b = int(input("enter your 2nd no:"))
c = int(input("enter your 3rd no:"))
if(a>=b and a>=c):
    if(a>b and a>c):
        print("a is greatest")
    elif(a==b or a==c):
        print("two numbers are same")

elif(b>=a and b>=c):
     if(b>c and b>a):
        print("b is greatest")
     elif(b==a or b==c):
        print("two numbers are same")
    
elif (c>=a and c>=b):
     if(c>b and c>a):
        print("c is greatest")
     elif(c==b or c==a):
        print("two numbers are same")
    
else:
    print("all are equal")