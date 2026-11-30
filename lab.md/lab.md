### TF-IDF (Term Frequency – Inverse Document Frequency) 


```
from sklearn.feature_extraction.text import TfidfVectorizer
```

- Imports `TfidfVectorizer` from Scikit-learn.
- Used to calculate TF-IDF values of words.


```
doc = [    'i love natural language processing',    'i love machine learning',    'Natural language processing is interesting']
```

- Stores three text documents.
- Each sentence is treated as one document.


```
tfidf = TfidfVectorizer()
```

- Creates a TF-IDF object.
- Converts text into numerical features.
- By default, converts text to lowercase and ignores single-character words like `i`.


```
result = tfidf.fit_transform(doc)
```

- `fit()` learns the vocabulary and IDF values.
- `transform()` converts documents into TF-IDF vectors.
- Returns a sparse matrix.


```
words = tfidf.get_feature_names_out()
```

- Returns all unique words (features).
- Words are arranged alphabetically.


```
print('Words:', words)
```

\- Prints all unique vocabulary words.


```
print('TF-IDF Matrix:\n', result.toarray())
```

- Converts the sparse matrix into a normal NumPy array.
- Displays TF-IDF scores for each word in each document.

