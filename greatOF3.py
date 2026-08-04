a = int(input("enter 1st number"))
b = int(input("enter 2nd number"))
c = int(input("enter 3rd number"))
if(a>b and a>c):
    print(str(a)+"  is greater")
elif(b>c):
    print(str(b)+" is greater")
else:
    print(str(c)+" is greater")