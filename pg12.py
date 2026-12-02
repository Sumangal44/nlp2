# morphological analysis
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize

stemmer=PorterStemmer()
text="The boys are playing football and the girls are dancing."
words=word_tokenize(text)
print("Original Words:", words)
for word in words:
       stemmed_words=stemmer.stem(word) 
       print(f"{word} -> {stemmed_words}")
