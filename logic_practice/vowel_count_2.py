name = input("enter a name:")
count = 0
for ch in name:
    if ch == "a" or ch == "e" or ch == "i" or ch == "o" or ch == "u" :
        count += 1
print(count) 