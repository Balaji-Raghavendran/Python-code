num = int(input("enter a value:"))
for i in range(num,0,-1):         #i's range changing it to reverse printing of the pyramid pattern.
    for k in range(num-i):
        print(" ",end="")
    for j in range(2*i-1):
        print("*",end="")
    print()