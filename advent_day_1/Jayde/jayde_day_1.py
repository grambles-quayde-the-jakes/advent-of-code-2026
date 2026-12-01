from pathlib import Path
from collections import Counter

NUMBER_LIST_FILENAME = "items.txt"

def main():
    numbers = {}
    items_file = Path(__file__).resolve().parent / NUMBER_LIST_FILENAME
    with open(items_file, "r", encoding="utf-8") as file:
        for number in file:
            number = int(number)
            numbers[number] = numbers.get(number, 0) + 1

    top_three = [key for key, value in Counter(numbers).most_common(3)]

    print(f"Top: {top_three[0]}")
    print(f"Second: {top_three[1]}")
    print(f"Third: {top_three[2]}")

    product = top_three[0] * top_three[1] * top_three[2]
    print(f"Big Number: {product}")

    bottom_three = [key for key, value in Counter(numbers).most_common()[:-3-1:-1]]

    print(f"Bottom: {bottom_three[0]}")
    print(f"Penultimate: {bottom_three[1]}")
    print(f"Third from bottom: {bottom_three[2]}")

    bottom_product = bottom_three[0] * bottom_three[1] * bottom_three[2]
    print(f"Little number: {bottom_product}")

if __name__ == "__main__":
    main()