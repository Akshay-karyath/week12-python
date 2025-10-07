def is_palindrome(s):
    s = s.lower()
    if s ==s[::-1]:
        return True
    else:
        return False
word = "Malayalam"
print("is",word,"a palindrome?",is_palindrome(word))    