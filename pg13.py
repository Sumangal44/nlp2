from nltk.util import ngrams
from nltk.tokenize import word_tokenize

# Input sentence
text = "I love learning natural language processing"

# Tokenize the sentence
words = word_tokenize(text)

# Set the value of n
n = 2

# Generate n-grams
m_grams = list(ngrams(words, n))

# Display the result
print(m_grams)