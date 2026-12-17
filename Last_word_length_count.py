sentence = input("enter a sentence:")
word = sentence.split()                 #splits each words separately
if len(word) == 0:                      #if the input has no words length cannot be counted
    print("no words entered")
else:
    last_word_length = len(word[-1])    #it will count the length of last word
    print(f"the last word of sentence {sentence} is: {last_word_length}")
