def count_vowels(text):
    vowels = "aeiouAEIOU"
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count
string = "Akshay Kannur"
print("Total vowels:",count_vowels(string))        