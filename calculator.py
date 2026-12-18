
x = float(input(f"What's X? "))
y = float(input(f"What's Y? "))
o = input("Choose a operator between + , - , * , / -----> ").strip()

def add():
    print(x + y)

def subs():
    print(x - y)

def mul():
    print(x * y)

def div():
    if y == 0:
        print("Cannot divide by 0")
    else:   
        print(x / y)



def main():
    if o == "+":
        add()
    elif o == "-":
        subs()
    elif o == "*":
        mul()
    elif o == "/":
        div()
    else:
        print("Invalid operator!!!")
        print(f"Plese choose between + , - , * , /")


if __name__ == "__main__":
    main()
