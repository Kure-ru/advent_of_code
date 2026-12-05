from itertools import batched, zip_longest

'''
Try block sizes from small to big. For each size, stack the barcode in rows and look down the columns.
The first size where no column has two different letters wins.
'''

def parse_input(file_path):
    with open(file_path) as file:
        input_lines = file.read().strip().replace("\n", "")
        return input_lines

def is_column_fit(column):
    letters_found = set(c for c in column if c is not None and c != "?")
    return len(letters_found) <= 1

def min_instructions(barcode):
    for size in range(1, len(barcode) + 1):
        columns = zip_longest(*batched(barcode, size))

        if all(is_column_fit(column) for column in columns):
            return size

def main():
    instructions = parse_input('./input.txt')
    # PART 1
    # print(sum(min_instructions(barcode) for barcode in instructions))

    # PART 2
    print(min_instructions(instructions))


if __name__ == "__main__":
    main()