word = input("enter a word:")
text = word.lower()
if text == text[::-1]:
    print(word,"is a palindrome")
else:
    print(word,"is not a palindrome")