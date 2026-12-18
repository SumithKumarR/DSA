def remove_duplicates(numbers):

    seen = []
    for numb in numbers:
        if numb not in seen:
            seen.append(numb)
    print(seen)
    
        
def main():
    remove_duplicates([1, 2, 2, 3, 4, 4, 5])
    remove_duplicates([1,1,1,4,4,4,5,6,8,8,8,9])

if __name__ == "__main__":
    main()