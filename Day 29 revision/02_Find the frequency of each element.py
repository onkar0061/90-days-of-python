numbers = [10, 20, 10, 30, 20, 10, 40]
frequency = {}
for num in numbers: # Visits each number
    if num in frequency: # Checks whether the number exists
        frequency[num] += 1# Increases its count
    else:
        frequency[num] = 1 # Adds a new number
        
for key, value in frequency.items(): # Gets dictionary keys and values
    print(f"{key} appears {value} times")