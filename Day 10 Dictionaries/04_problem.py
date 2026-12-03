text = "banana"
frequency = {}
for texts in text :
    if texts in frequency:
        frequency[texts] = frequency[texts] + 1
    else:
        frequency[texts] = 1
print(frequency)