from collections import Counter

# Training sentences
sentence = [
    "I study NLP",
    "I study Python",
    "I like NLP"
]

# Convert all text to lowercase and split into words
words = " ".join(sentence).lower().split()
    
# Count the frequency of each word
word_count = Counter(words)

# Total number of words
total_words = len(words)

# Calculate the probability of each word
word_prob = {word: count / total_words for word, count in word_count.items()}

# Display the unigram probabilities
print("Unigram Probabilities:")
for word, prob in word_prob.items():
    print(f"{word}: {prob:.4f}")

# Calculate the probability of each sentence
print("\nProbability of the Sentences:")
for s in sentence:
    words_in_sentence = s.lower().split()
    prob = 1.0

    for word in words_in_sentence:
        prob *= word_prob[word]

    print(f"'{s}': {prob:.8f}")
