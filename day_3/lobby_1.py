from typing import List


def total_joltage(banks: List[str]) -> int:
    """
    Compute the total maximum joltage across all battery banks.
    """
    sum_joltage = 0

    for sequence in banks:
        r = 0 # index of the chosen first digit
        l = 1 # index of the current candidate for second digit
        
        # Initialize with the first possible pair
        max_value = int(sequence[r]+sequence[l])
        
        # Scan the sequence with l as the advancing second-digit index
        while l<len(sequence):

            current_value = int(sequence[r]+sequence[l])

            # If the current digit is strictly better than digit[r],
            # AND we still have room to pick a second digit,
            # then promote this position as the new first digit.
            if int(sequence[r])<int(sequence[l]) and l<len(sequence)-1:
                r = l
            else:
                # Otherwise, evaluate the pair (r, l)
                if max_value < current_value:
                    max_value = current_value
            l+=1

        sum_joltage += max_value

    return sum_joltage 

if __name__ == "__main__":
    with open("lobby_input.txt", "r") as f:
        banks = f.read().splitlines()
    sum_joltage = total_joltage(banks)
    print('Total Joltage is', sum_joltage)

