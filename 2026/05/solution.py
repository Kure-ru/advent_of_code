import math


def parse_input(file_path):
    with open(file_path) as file:
        buttons = file.read().split()
        return [button[1:-1] for button in buttons]

def microwave(instr, curr) -> str:
    match instr:
        case "bksp":
            if len(curr) < 2:
                return "0"
            else:
                return curr[:-1]
        case "oct":
            return safeguard(curr, "{0:o}".format(int(curr)))
        case instr if "->" in instr:
            A, B = instr.split("->")
            return safeguard(curr, str(int(curr.replace(A, B))))
        case instr if instr.startswith("/"):
            return str(math.floor(int(curr) / int(instr[1:])))
        case instr if instr.startswith("*"):
            return safeguard(curr, str(int(curr) * int(instr[1:])))
        case _:
            if curr == "0":
                return instr
            else:
                return safeguard(curr, str(curr + (instr)))

def safeguard(curr, new):
    if len(str(new)) > 4:
        return curr
    return new

def main():
    buttons = parse_input('./input.txt')

    seen = set('0')
    current = ["0"]

    while current:
        upcoming = set()

        for number in current:
            for button in buttons:
                result = microwave(button, number)
                if result not in seen:
                    seen.add(result)
                    upcoming.add(result)

        current = upcoming

    total = 0
    for val in seen:
        total = total + int(val)
    print(total)

if __name__ == "__main__":
    main()