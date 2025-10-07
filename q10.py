def word_frequency(text):
    words = text.split()
    freq = {}
    for word in words:
        if word in freq:
            freq[word] += 1
        else:
            freq[word] = 1
    return freq
sentence = "Akshay eats apple and akshay eats carrot"   
print(dict(sorted(word_frequency(sentence).items())))  