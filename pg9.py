
import re

text = """I love #python and #nlp!
Visit https://www.example.com
This is an email: test@example.com
Python is very useful!!@college."""

print("Original text:")
print(text)

# 1. Remove URLs
text = re.sub(r'https?://\S+|www\.\S+', '', text)

# 2. Remove email addresses
text = re.sub(r'\b[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}\b', '', text)

# 3. Remove hashtags and their words
text = re.sub(r'#\w+', '', text)

# 4. Replace special characters with spaces
text = re.sub(r'[^\w\s]', ' ', text)

# 5. Remove extra whitespace
text = re.sub(r'\s+', ' ', text).strip()

print("\nCleaned text:")
print(text)
