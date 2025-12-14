import csv
from typing import List


def invalid_id_check(candidate_id: int)-> bool:
    """
    Check if an id is invalid. IDs are considered invalid if they consist of a sequence of digits repeated at least twice.
    """
    candidate_id_str = str(candidate_id)# number as a list to slice it as sequences
    length = len(candidate_id_str) # the number of digits

    # For all of the divisors of length 
    for i in range(1, length // 2 + 1):
        if length%i != 0:
            continue

        # Check if repetition of sequence is equal to the candidate
        block = candidate_id_str[:i]
        if block * (length // i) == candidate_id_str:
            return True
    return False


def sum_invalid_id(list_id: List[str])-> int:
    """ 
    Sum the invalid Ids. 
    Input: list of id ranges. 
    Output: sum of all the invalid ids.
    """
    sum_id = 0

    for id_range in list_id:
        id_range = id_range.strip()
        if not id_range: 
            continue
        try:
            min_value, max_value = id_range.split("-")
            min_value, max_value = int(min_value), int(max_value)
        except ValueError:
            raise ValueError(f"Invalid range {id_range}")

        for i in range(min_value, max_value+1):
            if invalid_id_check(i):
                sum_id+=i
                
    return sum_id

if __name__ == "__main__": 
    with open("ids_range.csv", "r") as f:
        try:
            list_id = next(csv.reader(f))
        except StopIteration:
            raise RuntimeError("ids_range.csv is empty")
        
    sum_id = sum_invalid_id(list_id)
    print("The sum of invalid id is", sum_id)