#!/usr/bin/env python3

def main():
    name = input("Enter your name: ").strip()
    age = input("Enter your age: ").strip()

    # If age is numeric, show it as an integer; otherwise print what the user entered.
    try:
        age_val = int(age)
    except ValueError:
        print(f"Hello, {name}! You are {age} years old.")
    else:
        print(f"Hello, {name}! You are {age_val} years old.")

if __name__ == "__main__":
    main()
