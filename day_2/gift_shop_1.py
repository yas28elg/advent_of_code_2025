import csv
from typing import List


def sum_invalid_id(list_id: List[str])-> int:
    """ 
    Sum the invalid ids. IDs are considered invalid if they consist of a sequence of digits repeated exactly twice.
    Input: list of ids 
    Output: Sum of the invalid ids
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
            number = str(i)
            digits = len(number)
            if digits%2 ==1: # Uneven number
                continue
            if  number[:digits//2] == number[digits//2:]:
                sum_id += i
    return sum_id
            

if __name__ == "__main__": 
    with open("ids_range.csv", "r") as f:
        try:
            list_id = next(csv.reader(f))
        except StopIteration:
            raise RuntimeError("ids_range.csv is empty")

    sum_id = sum_invalid_id(list_id)
    print("The sum of invalid id is", sum_id)
    
