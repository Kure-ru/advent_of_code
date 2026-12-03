"""#...#
   .....
   .....
   .....
   #...#"""

def parse_input(file_path):
    with open(file_path) as file:
        input_lines = file.read().strip().split('\n')
        return [[char for char in line] for line in input_lines]

def main():
    grid = parse_input('./input.txt')
    len_rows = len(grid)
    len_cols = len(grid[0])
    total_squares = 0

    # Iterate over every row as the top edge of a potential square
    for r in range(0, len_rows - 1):
        print('row', r)
        # Find all pairs of '#' in the current row
        for c1 in range(0, len_cols - 1):
            if grid[r][c1] == '#':
                print('LT', r, c1)
                for c2 in range(c1 + 1, len_cols):
                    print(grid[r][c2])
                    if grid[r][c2] == '#':
                        # Calculate the side length of the square (minimum is 2x2)
                        distance = c2 - c1
                        bottom_row = r + distance
                        # Check if the bottom corners stay within grid bounds
                        if bottom_row < len_rows:
                           # Check if the bottom-left and bottom-right corners are also '#'
                            if grid[bottom_row][c1] == "#" and grid[bottom_row][c2] == "#":
                                total_squares = total_squares + 1
                                print(total_squares)
    print("TOTAL", total_squares)


if __name__ == "__main__":
    main()