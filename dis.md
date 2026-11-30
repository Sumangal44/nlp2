# **Python NLP Lab: Find Synonyms and Antonyms Using WordNet**

**Program Name:** Find Synonyms and Antonyms of a Word Using WordNet


## **2. Line-by-Line Code Discussion**

### **Step 1: Import libraries**

```
import nltkfrom nltk.corpus import wordnet
```

- `nltk`: Natural Language Toolkit library.
- `wordnet`: A lexical database of English words.
- WordNet provides synonyms, antonyms, meanings and relationships between words.

### **Step 2: Download WordNet**

```
nltk.download('wordnet')
```

Downloads the WordNet dataset required to find synonyms and antonyms.

### **Step 3: Input word**

```
word = "active"
```

Stores the word whose synonyms and antonyms we want to find.

### **Step 4: Create empty sets**

```
synonyms = set()antonyms = set()
```

- `synonyms`: Stores similar words.
- `antonyms`: Stores opposite words.
- `set()` automatically removes duplicate words.

### **Step 5: Find synsets**

```
for syn in wordnet.synsets(word):
```

- `wordnet.synsets(word)` returns all possible meanings of the given word.
- Each meaning is called a **Synset (Synonym Set)**.

### **Step 6: Find lemmas**

```
for lemma in syn.lemmas():
```

- `lemmas()` returns the words associated with a synset.
- Each lemma represents a word form in WordNet.

### **Step 7: Find synonyms**

```
synonyms.add(lemma.name())
```

Adds each lemma name to the synonyms set.

### **Step 8: Find antonyms**

```
if lemma.antonyms():    for antonym in lemma.antonyms():        antonyms.add(antonym.name())
```

- `lemma.antonyms()` checks whether an opposite word exists.
- `antonym.name()` returns the antonym.
- `add()` stores the antonym in the set.

### **Step 9: Display output**

```
print("Word:", word)
```

Displays the input word.

```
for syn in sorted(synonyms):    print(syn)
```

Displays synonyms in alphabetical order.

```
for ant in sorted(antonyms):    print(ant)
```

Displays antonyms in alphabetical order.



# **Python NLP Lab: Unigram Language Model**

**Program Name:** Calculate Unigram Probability and Sentence Probability Using NLP


## **2. Line-by-Line Code Discussion**

### **Step 1: Import Counter**

```
from collections import Counter
```

- `collections` is a built-in Python module.
- `Counter` counts how many times each word appears.
- It creates a dictionary-like object containing word frequencies.

### **Step 2: Training sentences**

```
sentence = [    "I study NLP",    "I study Python",    "I like NLP"]
```

Stores three training sentences.

These sentences are used to calculate the probability of each word.

### **Step 3: Convert text into lowercase and split**

```
words = " ".join(sentence).lower().split()
```

This line performs three operations:

1. `" ".join(sentence)` – combines all sentences into one string.
2. `.lower()` – converts all characters into lowercase.
3. `.split()` – separates the string into individual words.

Result:

```
['i', 'study', 'nlp', 'i', 'study', 'python', 'i', 'like', 'nlp']
```

### **Step 4: Count each word**

```
word_count = Counter(words)
```

Counts the frequency of every word.

**Word frequency table:**

| Word      | Frequency |
| --------- | --------- |
| i         | 3         |
| study     | 2         |
| nlp       | 2         |
| python    | 1         |
| like      | 1         |
| **Total** | **9**     |

### **Step 5: Calculate total words**

```
total_words = len(words)
```

- `len()` counts the total number of words.
- Total words = $9$.

### **Step 6: Create empty dictionary**

```
unigram_prob = {}
```

Creates an empty dictionary to store unigram probabilities.

### **Step 7: Calculate unigram probability**

```
for word, count in word_count.items():    unigram_prob[word] = count / total_words
```

- `.items()` returns each word and its frequency.
- `count` represents word frequency.
- `total_words` represents the total number of words.

**Formula:**

\[ P(w) = \frac{\text{Frequency of word}}{\text{Total words}} \]

Example:

\[ P(i) = \frac{3}{9} = 0.3333 \]

\[ P(\text{study}) = \frac{2}{9} = 0.2222 \]

### **Step 8: Display unigram probabilities**

```
print("Unigram Probability")for word, prob in unigram_prob.items():    print(f"{word}: {prob:.4f}")
```

- Displays each word and its probability.
- `{prob:.4f}` displays the probability up to 4 decimal places.

### **Step 9: Calculate sentence probability**

```
for s in sentence:
```

Loops through each training sentence.

```
words_in_sentence = s.lower().split()
```

Converts the current sentence into lowercase and separates it into words.

```
prob = 1.0
```

Initializes sentence probability with 1.0 because multiplication by 1 does not change the result.

```
for word in words_in_sentence:    prob *= unigram_prob[word]
```

Multiplies the probabilities of all words in the sentence.

**Formula:**

\[ P(S) = P(w_1) \times P(w_2) \times P(w_3) \]

For example, "I study NLP":

\[ P(S) = \frac{3}{9} \times \frac{2}{9} \times \frac{2}{9} \]

\[ P(S) = 0.3333 \times 0.2222 \times 0.2222 \]

\[ \boxed{P(S) = 0.01646091} \]

### **Step 10: Print sentence probability**

```
print(f"'{s}': {prob:.8f}")
```

Displays the original sentence and its probability up to 8 decimal places.

## **3. Expected Output**

Output

```
Unigram Probability
i: 0.3333
study: 0.2222
nlp: 0.2222
python: 0.1111
like: 0.1111

Probability of the Sentences
'I study NLP': 0.01646091
'I study Python': 0.00823045
'I like NLP': 0.00823045
```

## **4. Mathematical Calculation**

| Word   | Frequency | Probability  |
| ------ | --------- | ------------ |
| i      | 3         | $\frac{3}{9} = 0.3333$ |
| study  | 2         | $\frac{2}{9} = 0.2222$ |
| nlp    | 2         | $\frac{2}{9} = 0.2222$ |
| python | 1         | $\frac{1}{9} = 0.1111$ |
| like   | 1         | $\frac{1}{9} = 0.1111$ |

**Sentence probability calculations:**

| Sentence       | Calculation     | Probability |
| -------------- | --------------- | ----------- |
| I study NLP    | $\frac{3}{9} \times \frac{2}{9} \times \frac{2}{9}$ | $0.01646091$ |
| I study Python | $\frac{3}{9} \times \frac{2}{9} \times \frac{1}{9}$ | $0.00823045$ |
| I like NLP     | $\frac{3}{9} \times \frac{1}{9} \times \frac{2}{9}$ | $0.00823045$ |
