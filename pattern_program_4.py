n = int(input("enter a number to form pyramid:"))
for i in range(1,n+1):          
    for k in range(n-i):        # every time the row gets subtracted for the space ex : 5-1= 4 spaces
        print(" ",end="")       #prints the space
    for j in range(2*i-1):      #here it prints how many stars should appear in each row ex : i = 1 therefore 
                                #2*1-1 = 2-1 = 1 for each iteration it prints stars accordingly to this rule         
        print("*",end="")
    print()
    