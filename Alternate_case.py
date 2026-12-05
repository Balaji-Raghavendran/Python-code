text = input("enter a word or sentence:")
words = ""
for i in range(len(text)):            #Direct string value is not used for range therefore len is used
    if i % 2 == 0:                        
        words += text[i].lower()      #converts the even position words to uppercase and stores them
    else:
        words += text[i].upper()
print(words)
    
