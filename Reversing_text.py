words = input("enter a sentence:")
text = words.split()               #splits each word in the sentence
sentence = text[::-1]
joined_sentence = " ".join(sentence)  #joins the each texts in one piece of sentence
print(joined_sentence)