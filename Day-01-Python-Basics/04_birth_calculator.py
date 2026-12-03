import datetime

birth_Year = int(input("Enter Your Birth Year: "))
today = datetime.datetime.now()
current_year = today.year
age = current_year - birth_Year
print(" Your age is: ", age)
