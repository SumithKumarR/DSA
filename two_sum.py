
def two_sum(numbers, target):
    seen = {}
    
    for i, numb in enumerate(numbers):
        needed = target - numb
        if needed in seen:
            return (seen[needed],i)
        seen[numb] = i



def two_sum(numbers, target):
    n = len(numbers)
    for i in range(n):
        for j in range(i+1, n):
            if numbers[i] + numbers[j] == target:
                print(f"{numbers[i]}(at {i} index) + {numbers[j]}(at {j} index) = {target}")
                return [i, j]

        


def main():
     print(two_sum([2, 11, 15, 7], 9))
     

if __name__ == "__main__":
    main()


