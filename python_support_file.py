
# Python Basics Assignment Support File

# Question 4
name = input("Enter your name: ")
print("Hello,", name)

# Question 5
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")

# Question 6
for i in range(1, 11):
    print(i)

# Question 7
numbers = [10, 25, 45, 12, 30]
print("Maximum number is:", max(numbers))

# Question 8
numbers = [1, 2, 2, 3, 4, 4, 5]
unique_numbers = list(set(numbers))
print(unique_numbers)

# Question 9
def square(num):
    return num * num

print(square(5))

# Question 10
numbers = [2, 3, 4, 2, 5, 2]
count = numbers.count(2)
print("2 appears", count, "times")
