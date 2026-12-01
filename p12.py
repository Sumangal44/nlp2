# demonstration of bigram model
from collections import Counter

# Training sentences
sentence = [
    "I like NLP",
    "I like Python",
    "I study NLP",
    "I study Python",
]

unigram_count = Counter()
bigram_count = Counter()

for s in sentence:
    words= s.lower().split()
    unigram_count.update(words)
    for i in range(len(words) - 1):
        bigram_count[(words[i], words[i + 1])] += 1

print("Bigram sentence Probabilities:")

for s in sentence:
    words_in_sentence = s.lower().split()
    prob =unigram_count[words_in_sentence[0]] / sum(unigram_count.values())
    
    for i in range(len(words_in_sentence) - 1):
        bigram = (words_in_sentence[i], words_in_sentence[i + 1])
        bigram_prob=bigram_count[bigram] / unigram_count[words_in_sentence[i]]
        prob *= bigram_prob
    print(f"Sentence: '{s}' Probability: {prob:.6f}")
