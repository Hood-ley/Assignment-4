def count (word):
    vowel = "aeiou"
    count = 0
    for character in word:
        if character in vowel:
            count += 1
    return count        
word = " education"

print(f" {count(word)}")