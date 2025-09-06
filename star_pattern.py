# star_patterns.py

def pyramid(rows):
    for i in range(rows):
        print(" " * (rows - i - 1) + "* " * (i + 1))


def inverted_pyramid(rows):
    for i in range(rows, 0, -1):
        print(" " * (rows - i) + "* " * i)


def square(rows):
    for _ in range(rows):
        print("* " * rows)


def right_triangle(rows):
    for i in range(1, rows + 1):
        print("* " * i)


def main():
    print("Star Pattern Generator")
    print("======================")
    print("Choose a pattern:")
    print("1. Pyramid")
    print("2. Inverted Pyramid")
    print("3. Square")
    print("4. Right-angled Triangle")

    choice = input("Enter your choice (1-4): ")
    rows = int(input("Enter the number of rows: "))

    print("\nGenerated Pattern:\n")

    if choice == '1':
        pyramid(rows)
    elif choice == '2':
        inverted_pyramid(rows)
    elif choice == '3':
        square(rows)
    elif choice == '4':
        right_triangle(rows)
    else:
        print("Invalid choice!")


if __name__ == "__main__":
    main()
