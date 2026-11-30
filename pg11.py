#demostrate Term Frequency-Inverse Document Frequency (TF-DF) 
from sklearn.feature_extraction.text import TfidfVectorizer
doc=['i love natural language processing','i love machine learning','Natural language processing is interesting']
tfidf=TfidfVectorizer()
result=tfidf.fit_transform(doc)
words=tfidf.get_feature_names_out()
print('Words:',words)
print('TF-IDF Matrix:\n',result.toarray())
    