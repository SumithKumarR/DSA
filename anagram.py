def is_anagram(s, t):
    if len(s) != len(t):
        return print(f"{s} is NOT A ANAGRAM of {t}")

    count1 = {}
    count2 = {}

    for char in s:
        count1[char] = count1.get(char, 0)+1

    for char in t:
        count2[char] = count2.get(char, 0)+1

    if count1 == count2:
        print(f"{s} is a ANAGRAM of {t}")
    else:
        print(f"{s} is NOT A ANAGRAM of {t}")



def main():
    is_anagram("silent", "listen")
    is_anagram("rat", "tar")
    is_anagram("car", "cars")

if __name__ == "__main__":
    main()