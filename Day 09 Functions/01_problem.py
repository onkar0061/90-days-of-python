def find_Largest(a,b,c):
    if a > b and a >c:
        return a
    elif b > a and b > c :
        return b
    else: 
        return c
print(find_Largest(22,55,99))