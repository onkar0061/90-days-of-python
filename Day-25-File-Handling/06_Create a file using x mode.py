try:
    with open("practice.txt", "x") as file:
        file.write("I am practicing Python")
except FileExistsError:
    print("file already exsit")
    