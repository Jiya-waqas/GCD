number1= int(input("enter largest number:"))
number2= int(input("enter a smallest number:"))

while (number1):
    numberstore= number1
    number1= number2% number1
    number2= numberstore

print("HCF is:", number2)