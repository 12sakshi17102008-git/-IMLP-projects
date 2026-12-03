text = input("Enter a paragraph: ")

# Remove extra spaces
text = " ".join(text.split())

# Count word frequency
freq = {}

for word in text.split():
    word = word.lower()
    freq[word] = freq.get(word, 0) + 1

# Sort by frequency in descending order
sorted_words = sorted(freq.items(), key=lambda x: x[1], reverse=True)

print("Top 3 most frequent words:")

for word, count in sorted_words[:3]:
    print(word, ":", count)
