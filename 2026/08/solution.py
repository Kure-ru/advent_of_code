# SEED = "abcde"
# START = 100000000000060
# LENGTH = 8

SEED = "vgbkdrqc"
START = 100000000001279
LENGTH = 16

def create_seed(chars, n):
    if len(chars) >= START + LENGTH:
        return chars

    start_pos = n -1
    end_pos = n + (n - 1)
    chunk = chars[start_pos:end_pos]
    chars += chunk[::-1]
    return create_seed(chars, n + 1)

# Find how long is the string after a given step
# Triangular numbers are the sums 1 + 2 + … + n
def length_after(step):
    return len(SEED) + step * (step + 1) // 2

# Find the step whose end comes after position
def find_step(position):
    step = 1
    while length_after(step) <= position:
        step += 1
    return step

# Find the earlier position where step was copied from
def source_of(position):
    step = find_step(position)

    step_start = length_after(step - 1)
    offset = position - step_start

    chunk_start = step - 1
    chunk_end = chunk_start + step - 1

    return chunk_end - offset

def char_at(position):
    if position < len(SEED):
        return SEED[position]
    return char_at(source_of(position))

def main():

    # PART 1
    # chars = create_seed(SEED, 1)
    # print(chars[START - 1 : START - 1 + LENGTH])   # old way

    password = ""
    for position in range(START - 1, START - 1 + LENGTH):
        password += char_at(position)
    print(password)                           # new way

if __name__ == "__main__":
    main()


