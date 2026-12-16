### Morphological Analysis Using NLTK 


**Line 2:**
```python
from nltk.stem import PorterStemmer
```
Imports the PorterStemmer class from the NLTK library. It is used to convert words into their stem forms.

**Line 3:**
```python
from nltk.tokenize import word_tokenize
```
Imports the word_tokenize function, which divides a sentence into individual words and punctuation marks.

**Line 4:**
```python
stemmer = PorterStemmer()
```
Creates an object of the PorterStemmer class to perform stemming.

**Line 5:**
```python
text = "The boys are playing football and the girls are dancing."
```
Stores the input sentence in a string variable named `text`.

**Line 6:**
```python
words = word_tokenize(text)
```
Tokenizes the sentence into individual words and punctuation marks.

**Line 7:**
```python
print("Original Words:", words)
```
Displays the original tokenized words.

**Line 8:**
```python
for word in words:
```
Uses a for loop to process each word individually.

**Line 9:**
```python
stemmed_words = stemmer.stem(word)
```
Applies the Porter Stemmer algorithm to remove common suffixes and obtain the stem of each word.

**Line 10:**
```python
print(f"{word} -> {stemmed_words}")
```
Displays each original word along with its corresponding stemmed form using an f-string.

