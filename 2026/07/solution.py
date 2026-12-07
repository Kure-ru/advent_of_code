COORDINATES = {}
CACHE = {}

def parse_input(file_path):
    with open(file_path) as file:
        return file.read().splitlines()

def parse_instruction(instruction):
    splitted = instruction.split(" ")

    match splitted[2]:
        case "at":
            COORDINATES[splitted[0]] = format_coordinates(splitted[-1])
        case "between":
            COORDINATES[splitted[0]] = (splitted[3], splitted[5])
        case _:
            COORDINATES[splitted[0]] = [format_coordinates(splitted[2]), splitted[-1]]

def format_coordinates(str):
    try:
        comma_idx = str.index(",")
        return (str[:comma_idx]), str[comma_idx + 1:]
    except:
        raise ValueError("No comma")

def resolve(location):
    if location in CACHE:
        return CACHE[location]

    value = COORDINATES[location]

    if isinstance(value, list):
        (dx, dy), ref = value
        rx, ry = resolve(ref)
        result = (rx + int(dx), ry + int(dy))

    elif value[0] in COORDINATES:
        ax, ay = resolve(value[0])
        bx, by = resolve(value[1])
        result = ((ax + bx) // 2, (ay + by) // 2)
    else:
        result = (int(value[0]), int(value[1]))

    CACHE[location] = result
    return result

def main():
    locations = parse_input('./input.txt')
    for location in locations:
        parse_instruction(location)
    print(resolve("WTRPVS"))

if __name__ == "__main__":
    main()
