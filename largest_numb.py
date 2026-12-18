

def largest_number(numbers):

    print(max(numbers))

def main():
    largest_number([12, 45, 23, 67, 34, 89, 10])

if __name__ == "__main__":
    main()
        
numbers = [12, 45, 23, 67, 34, 89, 10]

largest = numbers[0]
for num in numbers[1:]:
    if num > largest:
        largest = num
print(largest)