import spacy
import subprocess
import sys

# Download English model
subprocess.check_call([
    sys.executable, "-m", "spacy", "download", "en_core_web_sm"
])

# Load model
nlp = spacy.load("en_core_web_sm")

text = "The cats were running much faster than the dogs"

# Process the text
doc = nlp(text)

# Extract lemma
lemmatized_words = [token.lemma_ for token in doc]

print("Original text:", text)
print("Lemmatized:", " ".join(lemmatized_words))