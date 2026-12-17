num = int(input("enter a value:"))
for i in range(1,num+1):
    for j in range(1,num+1):
        if i == 1 or i == num:    #i takes row values, so if i value is 1 or num value it will print the stars in the mentioned rows.
            print("*",end="")
        elif j == 1 or j == num:  #j takes column values, same condition like rows it will print the stars in the mentioned columns
            print("*",end="")
        else:
            print(" ",end="")     #it will leave spaces in the row and the column which is not mentioned
    print()