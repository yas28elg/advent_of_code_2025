def highest_digit(length: int, sequence: str)->str:
    """
    Computes the highest sequence of digits of size length 
    """

    start = 0
    result = []

    while len(result) < length:
        # How many digits we still need to pick
        picked = len(result)
        remaining_needed = length - picked

        # Last index we are allowed to choose for the next digit:
        # we must leave enough digits after this index to complete the sequence.
        max_index = len(sequence) - remaining_needed  # = len(sequence) - length + picked

        # Consider the window [start, max_index] inclusive
        window = sequence[start : max_index + 1]
        if not window:
            raise RuntimeError(
                f"Empty window: start={start}, max_index={max_index}, seq={sequence!r}"
            )

        max_digit = max(window)
        max_digit_idx = start + window.index(max_digit)

        result.append(max_digit)
        start = max_digit_idx + 1

    return "".join(result)





if __name__ == "__main__":
    with open("lobby_input.txt", "r") as f:
        banks = f.read().splitlines()
    
    sum_joltage=0
    for sequence in banks:
        sum_joltage += int(highest_digit(12, sequence))

    print('Total Joltage is', sum_joltage)

