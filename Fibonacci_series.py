num = int(input("enter fibonacci series number:"))
a = 0
b = 1
if num < 0:
    print("negative numbers cannot calculate fibonacci series")
else:
    for i in range(num):
        print(a,end=" ")
        total = a + b    #total stores the sum of a and b value
        a = b            #b's value will get stored at a vriable
        b = total        #total's value will get stored at b , till the range this process occurs
    print()