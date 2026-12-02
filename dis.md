### **Bigram Model – Line-by-Line Code Discussion**



**Line 1: Import Counter**

```
from collections import Counter
```

- Imports `Counter` from Python's `collections` module.
- It is used to count the frequency of words and bigrams.

**Line 2–7: Training sentences**

```
sentence = [    "I like NLP",    "I like Python",    "I study NLP",    "I study Python",]
```

- Creates a list named `sentence`.
- Stores four training sentences.
- These sentences are used to calculate word and bigram probabilities.

**Line 9–10: Initialize counters**

```
unigram_count = Counter()bigram_count = Counter()
```

- `unigram_count` stores the frequency of individual words.
- `bigram_count` stores the frequency of consecutive two-word pairs.
- Both counters are initially empty.

**Line 12: Loop through sentences**

```
for s in sentence:
```

- Iterates through each sentence in the training list.
- `s` represents the current sentence.

**Line 13: Convert into words**

```
words = s.lower().split()
```

- `lower()` converts all letters into lowercase.
- `split()` divides the sentence into individual words.

Example:

```
"I like NLP"
       ↓
['i', 'like', 'nlp']
```

**Line 14: Count unigram**

```
unigram_count.update(words)
```

- Counts the frequency of each individual word.
- Updates the unigram counter.

**Line 15–16: Generate bigrams**

```
for i in range(len(words) - 1):    bigram_count[(words[i], words[i + 1])] += 1
```

- `len(words)` calculates the total number of words.
- `range(len(words)-1)` iterates through consecutive word positions.
- `words[i]` represents the current word.
- `words[i+1]` represents the next word.
- `+= 1` increases the bigram frequency by one.

Example:

```
Words: ['i', 'like', 'nlp']

Bigrams:
('i', 'like')
('like', 'nlp')
```

**Line 18: Display heading**

```
print("Bigram sentence Probabilities:")
```

\- Prints the heading of the output.

**Line 20–21: Calculate sentence probability**

```
for s in sentence:    words_in_sentence = s.lower().split()
```

- Iterates through every training sentence again.
- Converts each sentence into lowercase words.

**Line 22: Calculate first word probability**

```
prob = unigram_count[words_in_sentence[0]] / sum(unigram_count.values())
```

- `words_in_sentence[0]` gets the first word.
- `unigram_count[...]` gets its frequency.
- `sum(unigram_count.values())` calculates the total word count.
- Divides the first word frequency by the total number of words.

Formula:

\\[ P(w_1)=\frac{Count(w_1)}{Total\ Words} \\]

**Line 24–25: Calculate bigram probability**

```
for i in range(len(words_in_sentence) - 1):    bigram = (words_in_sentence[i], words_in_sentence[i + 1])
```

- Loops through consecutive words.
- Creates a tuple containing two consecutive words.
- Stores the pair in the variable `bigram`.

**Line 26: Calculate conditional probability**

```
bigram_prob = bigram_count[bigram] / unigram_count[words_in_sentence[i]]
```

- Gets the frequency of the current bigram.
- Divides it by the frequency of the first word in that bigram.
- Calculates the conditional probability.

Formula:

\\[ P(w_i|w\_{i-1})= \frac{Count(w\_{i-1},w_i)}{Count(w\_{i-1})} \\]

**Line 27: Multiply probabilities**

```
prob *= bigram_prob
```

- Multiplies the current sentence probability by the bigram probability.
- Repeats for all consecutive word pairs.

**Line 28: Print final result**

```
print(f"Sentence: '{s}' Probability: {prob:.6f}")
```

- Displays the original sentence.
- Displays its calculated probability.
- `.6f` prints the probability up to six decimal places.

