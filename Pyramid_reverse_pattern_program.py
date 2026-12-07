num = int(input("enter a value:"))
for i in range(num,0,-1):
    for k in range(num-i):
        print(" ",end="")
    for j in range(2*i-1):
        print("*",end="")
    print()