def count_Vowels(text):
    count = 0 
    text = text.lower()
    for i in text:
        if i in "aeiou" :
            count = count + 1
    return count
print(count_Vowels("Onkar"))
print(count_Vowels("Arpita"))