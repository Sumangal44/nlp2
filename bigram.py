# demonstration of bigram model
from collections import Counter

# Training sentences
sentence = [
    "I study NLP",
    "I study Python",
    "I like NLP"
]

# Convert text to lowercase and split into words
words = " ".join(sentence).lower().split()

# Count each word
word_count = Counter(words)

# Count consecutive word pairs (bigrams)
bigram_count = Counter()

for i in range(len(words) - 1):
    bigram = (words[i], words[i + 1])
    bigram_count[bigram] += 1

# Calculate Bigram probabilities
bigram_prob = {}

for bigram, count in bigram_count.items():
    first_word = bigram[0]
    bigram_prob[bigram] = count / word_count[first_word]

# Display Bigram probabilities
print("Bigram Probabilities")

for bigram, prob in bigram_prob.items():
    print(f"{bigram[0]} {bigram[1]}: {prob:.4f}")

# Calculate probability of each sentence
print("\nProbability of the Sentences")

for s in sentence:

    words_in_sentence = s.lower().split()

    prob = 1.0

    for i in range(len(words_in_sentence) - 1):
        bigram = (words_in_sentence[i], words_in_sentence[i + 1])
        prob *= bigram_prob.get(bigram, 0)

    print(f"'{s}': {prob:.8f}")
