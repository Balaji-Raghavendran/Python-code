num = int(input("enter your number for factorial:"))
fact = 1
if num >= 0:                     
    for i in range(1,num+1):                       #by adding + 1 it takes exactly the range value
        fact = fact * i        # i = 1 therefore 1 = 1 * 1 second iteration : 2 so, 1 = 1 * 2, now fact = 2
                               #till the range value it goes on with this condition.
    print("Factorial of",num,"is:",fact)
else:
    print("Invalid number")