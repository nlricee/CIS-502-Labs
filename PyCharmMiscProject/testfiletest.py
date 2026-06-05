def main():
    num = input("Enter a number: ")

    try:
        num = int(num)
    except ValueError:
        print("The input is not a number")

if __name__ == "__main__":
    main()
