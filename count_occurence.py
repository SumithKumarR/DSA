import json

def count_occurence():
    numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
    count = {}
    for numb in numbers:
        count[numb] = count.get(numb, 0) + 1
    print(json.dumps(count, indent=2))

def main():
    count_occurence()

if __name__ == "__main__":
    main()