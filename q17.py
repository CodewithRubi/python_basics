# Q17. Write a program that: - takes a number as input - prints the original 
#number - prints the number doubled as
#a string result - prints the number doubled as a numeric result 

# Taking input
num = input("Enter a number: ")

# Printing original number
print("Original number:", num)

# Doubling as string
print("Doubled (string):", num + num)

# Doubling as numeric
print("Doubled (numeric):", int(num) * 2)